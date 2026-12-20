"""x402 v2 helpers backed by the Coinbase CDP Facilitator (Base mainnet, USDC, `exact` scheme).

Scope of this module (cycle 1):
  * build_payment_required(): standard x402 v2 PAYMENT-REQUIRED payload with the Bazaar
    discovery extension, so settled endpoints can be indexed and found by agents.
  * verify_payment() / settle_payment(): thin REST calls to the CDP Facilitator.

Secrets: CDP_API_KEY_ID / CDP_API_KEY_SECRET are read from the environment only and are
never logged or returned. Every function fails closed (ok=False with a short reason).
Nothing here spends funds: the buyer's signed authorization is settled by the facilitator.
"""
from __future__ import annotations

import base64
import json
import logging
import os
from typing import Any, Dict, Optional

import requests

logger = logging.getLogger("souq.cdp_facilitator")

FACILITATOR_BASE = "https://api.cdp.coinbase.com"
ROUTE = "/platform/v2/x402"
NETWORK_BASE = "eip155:8453"
USDC_BASE = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
USDC_DECIMALS = 6
HTTP_TIMEOUT = 30


def cdp_configured() -> bool:
    return bool(os.getenv("CDP_API_KEY_ID") and os.getenv("CDP_API_KEY_SECRET"))


def v2_enabled() -> bool:
    """v2 is opt-in so production behaviour is unchanged until explicitly switched on."""
    return os.getenv("SOUQ_CDP_V2", "false").strip().lower() == "true" and cdp_configured()


def to_atomic(price_usdc: float) -> str:
    """USDC price -> atomic units string (6 decimals), rounded to the nearest unit."""
    return str(int(round(float(price_usdc) * 10**USDC_DECIMALS)))


def build_payment_required(
    *, resource_url: str, description: str, price_usdc: float, pay_to: str,
    tool_name: str, max_timeout_seconds: int = 180,
) -> Dict[str, Any]:
    """x402 v2 PaymentRequired object (what a standard client expects in PAYMENT-REQUIRED)."""
    return {
        "x402Version": 2,
        "error": "Payment required",
        "resource": {"url": resource_url, "description": description, "mimeType": "application/json"},
        "accepts": [{
            "scheme": "exact",
            "network": NETWORK_BASE,
            "amount": to_atomic(price_usdc),
            "asset": USDC_BASE,
            "payTo": pay_to,
            "maxTimeoutSeconds": max_timeout_seconds,
            "extra": {"name": "USD Coin", "version": "2"},
        }],
        "extensions": {
            "bazaar": {
                "info": {
                    "input": {"type": "http", "method": "POST",
                              "bodyType": "json", "body": {"tool": tool_name, "arguments": {}}},
                    "output": {"type": "json", "example": {"status": "ok"}},
                },
                "schema": {
                    "$schema": "https://json-schema.org/draft/2020-12/schema",
                    "type": "object",
                    "properties": {
                        "input": {"type": "object", "properties": {
                            "type": {"const": "http"}, "method": {"enum": ["POST"]}, "bodyType": {"enum": ["json"]},
                            "body": {"type": "object"}}, "required": ["type", "method", "bodyType", "body"]},
                        "output": {"type": "object"},
                    },
                    "required": ["input"],
                },
            }
        },
    }


def encode_header(payload: Dict[str, Any]) -> str:
    return base64.b64encode(json.dumps(payload, separators=(",", ":")).encode("utf-8")).decode("ascii")


def decode_payment_header(raw: Optional[str]) -> Optional[Dict[str, Any]]:
    """Decode a v2 PAYMENT-SIGNATURE header. Returns None unless it is a v2 payload."""
    if not raw or not isinstance(raw, str):
        return None
    try:
        obj = json.loads(base64.b64decode(raw.strip(), validate=True).decode("utf-8"))
    except Exception:
        return None
    return obj if isinstance(obj, dict) and obj.get("x402Version") == 2 else None


def _auth_headers(kind: str) -> Dict[str, str]:
    from cdp.x402.x402 import create_cdp_auth_headers  # imported lazily: heavy dependency

    headers = create_cdp_auth_headers(os.environ["CDP_API_KEY_ID"], os.environ["CDP_API_KEY_SECRET"])()
    return {**headers[kind], "Content-Type": "application/json"}


def _post(kind: str, payment_payload: Dict[str, Any], requirements: Dict[str, Any]) -> Dict[str, Any]:
    if not cdp_configured():
        return {"ok": False, "reason": "cdp_not_configured"}
    body = {"x402Version": 2, "paymentPayload": payment_payload, "paymentRequirements": requirements}
    try:
        r = requests.post(f"{FACILITATOR_BASE}{ROUTE}/{kind}", json=body,
                          headers=_auth_headers(kind), timeout=HTTP_TIMEOUT)
        data = r.json() if r.content else {}
    except Exception as exc:  # network, auth-header, JSON
        logger.warning("CDP %s call failed: %s", kind, type(exc).__name__)
        return {"ok": False, "reason": f"{kind}_request_failed"}
    # The facilitator answers 400 with a structured verdict for an invalid payment (isValid=false):
    # treat that as a normal "not valid" result with its reason, not as a transport failure.
    if r.status_code == 400 and isinstance(data, dict) and data.get("isValid") is False:
        return {"ok": True, "data": data}
    if r.status_code != 200:
        logger.warning("CDP %s returned HTTP %s", kind, r.status_code)
        return {"ok": False, "reason": f"{kind}_http_{r.status_code}", "detail": data}
    return {"ok": True, "data": data}


def verify_payment(payment_payload: Dict[str, Any], requirements: Dict[str, Any]) -> Dict[str, Any]:
    res = _post("verify", payment_payload, requirements)
    if not res["ok"]:
        return res
    d = res["data"]
    if d.get("isValid") is True:
        return {"ok": True, "payer": d.get("payer")}
    return {"ok": False, "reason": d.get("invalidReason") or "invalid_payment"}


def settle_payment(payment_payload: Dict[str, Any], requirements: Dict[str, Any]) -> Dict[str, Any]:
    res = _post("settle", payment_payload, requirements)
    if not res["ok"]:
        return res
    d = res["data"]
    if d.get("success") is True and d.get("transaction"):
        return {"ok": True, "tx_hash": d["transaction"], "payer": d.get("payer"), "network": d.get("network")}
    return {"ok": False, "reason": d.get("errorReason") or "settle_failed"}
