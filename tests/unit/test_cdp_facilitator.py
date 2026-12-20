"""x402 v2 + CDP facilitator: module and server-flow tests. All facilitator calls are mocked (no network, no keys)."""
import base64
import importlib
import json
import os
import sys

import pytest
from starlette.testclient import TestClient

from agents.treasury import cdp_facilitator as cf

WALLET = "0x20AD2Df115E999336BEb1ac9A3f23396d8011811"


def _b64(obj):
    return base64.b64encode(json.dumps(obj).encode()).decode()


def test_to_atomic_exact_and_rounding():
    assert cf.to_atomic(0.04) == "40000"
    assert cf.to_atomic(0.000001) == "1"
    assert cf.to_atomic(0.005) == "5000"


def test_build_payment_required_shape():
    pr = cf.build_payment_required(resource_url="https://x/api/tools/call", description="d",
                                   price_usdc=0.04, pay_to=WALLET, tool_name="t")
    assert pr["x402Version"] == 2
    acc = pr["accepts"][0]
    assert (acc["scheme"], acc["network"], acc["amount"], acc["payTo"]) == ("exact", "eip155:8453", "40000", WALLET)
    assert acc["asset"] == cf.USDC_BASE and acc["extra"]["version"] == "2"
    assert "bazaar" in pr["extensions"] and pr["extensions"]["bazaar"]["info"]["input"]["method"] == "POST"


def test_decode_payment_header_only_accepts_v2():
    assert cf.decode_payment_header(_b64({"x402Version": 2, "a": 1})) == {"x402Version": 2, "a": 1}
    assert cf.decode_payment_header(_b64({"x402Version": 1})) is None
    assert cf.decode_payment_header("not-base64!!") is None
    assert cf.decode_payment_header(None) is None


def test_v2_disabled_without_flag_or_keys(monkeypatch):
    monkeypatch.delenv("SOUQ_CDP_V2", raising=False)
    monkeypatch.delenv("CDP_API_KEY_ID", raising=False)
    assert cf.v2_enabled() is False
    monkeypatch.setenv("SOUQ_CDP_V2", "true")
    assert cf.v2_enabled() is False  # flag alone is not enough
    monkeypatch.setenv("CDP_API_KEY_ID", "id"); monkeypatch.setenv("CDP_API_KEY_SECRET", "s")
    assert cf.v2_enabled() is True


def test_verify_and_settle_fail_closed_without_keys(monkeypatch):
    monkeypatch.delenv("CDP_API_KEY_ID", raising=False)
    assert cf.verify_payment({}, {})["reason"] == "cdp_not_configured"
    assert cf.settle_payment({}, {})["ok"] is False


@pytest.fixture(scope="module")
def server(tmp_path_factory):
    d = tmp_path_factory.mktemp("v2srv")
    env = {"SOUQ_DUCKDB_PATH": str(d / "t.duckdb"), "SOUQ_RECEIPTS_DIR": str(d / "r"),
           "SOUQ_ENABLE_FREE_TRIAL": "false", "BASE_RECIPIENT_WALLET_ADDRESS": WALLET,
           "SOUQ_CDP_V2": "true", "CDP_API_KEY_ID": "test-id", "CDP_API_KEY_SECRET": "test-secret"}
    prev = {k: os.environ.get(k) for k in env}
    os.environ.update(env)
    try:
        mod = importlib.reload(sys.modules["scripts.koyeb_server"]) if "scripts.koyeb_server" in sys.modules \
            else importlib.import_module("scripts.koyeb_server")
        yield mod
    finally:
        for k, v in prev.items():
            os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)


PAYLOAD = {"tool": "smart_contract_honeypot_radar", "source_code": "contract Safe { uint256 x; }", "token_symbol": "SAFE"}


def _signed(amount="10000", pay_to=WALLET, nonce="0xabc123"):
    return _b64({"x402Version": 2,
                 "accepted": {"scheme": "exact", "network": "eip155:8453", "amount": amount, "payTo": pay_to},
                 "payload": {"authorization": {"nonce": nonce}, "signature": "0xsig"}})


def test_challenge_emits_v2_header(server):
    c = TestClient(server.app)
    r = c.post("/api/tools/call", json=PAYLOAD, headers={"CF-Connecting-IP": "203.0.113.5"})
    assert r.status_code == 402
    hdr = json.loads(base64.b64decode(r.headers["payment-required"]))
    assert hdr["x402Version"] == 2 and hdr["accepts"][0]["network"] == "eip155:8453"
    assert hdr["accepts"][0]["payTo"].lower() == WALLET.lower()


def test_v2_payment_happy_path_settles_and_records(server, monkeypatch):
    calls = []
    monkeypatch.setattr(cf, "verify_payment", lambda p, r: calls.append("verify") or {"ok": True, "payer": "0xPayer"})
    monkeypatch.setattr(cf, "settle_payment", lambda p, r: calls.append("settle") or {"ok": True, "tx_hash": "0x" + "a" * 64, "payer": "0xPayer"})
    c = TestClient(server.app)
    r = c.post("/api/tools/call", json=PAYLOAD, headers={"CF-Connecting-IP": "203.0.113.6", "PAYMENT-SIGNATURE": _signed(nonce="0xn1")})
    assert r.status_code == 200, r.text
    assert r.headers["x-souq-billing"] == "PAID_X402_V2_CDP"
    assert calls == ["verify", "settle"]
    assert r.json()["settlement_receipt"]["payment_protocol"] == "x402_v2_cdp"


def test_v2_replay_of_same_authorization_rejected(server, monkeypatch):
    monkeypatch.setattr(cf, "verify_payment", lambda p, r: {"ok": True, "payer": "0xPayer"})
    monkeypatch.setattr(cf, "settle_payment", lambda p, r: {"ok": True, "tx_hash": "0x" + "b" * 64, "payer": "0xPayer"})
    c = TestClient(server.app)
    h = {"CF-Connecting-IP": "203.0.113.7", "PAYMENT-SIGNATURE": _signed(nonce="0xreplay")}
    assert c.post("/api/tools/call", json=PAYLOAD, headers=h).status_code == 200
    assert c.post("/api/tools/call", json=PAYLOAD, headers=h).status_code == 400


def test_v2_wrong_amount_or_payto_rejected_without_calling_facilitator(server, monkeypatch):
    monkeypatch.setattr(cf, "verify_payment", lambda p, r: pytest.fail("facilitator must not be called"))
    c = TestClient(server.app)
    for bad in (_signed(amount="1"), _signed(pay_to="0x" + "1" * 40)):
        r = c.post("/api/tools/call", json=PAYLOAD, headers={"CF-Connecting-IP": "203.0.113.8", "PAYMENT-SIGNATURE": bad})
        assert r.status_code == 402


def test_v2_verify_failure_does_not_run_tool_or_settle(server, monkeypatch):
    monkeypatch.setattr(cf, "verify_payment", lambda p, r: {"ok": False, "reason": "invalid_signature"})
    monkeypatch.setattr(cf, "settle_payment", lambda p, r: pytest.fail("must not settle"))
    c = TestClient(server.app)
    r = c.post("/api/tools/call", json=PAYLOAD, headers={"CF-Connecting-IP": "203.0.113.9", "PAYMENT-SIGNATURE": _signed(nonce="0xbad")})
    assert r.status_code == 400


def test_verify_400_with_verdict_is_reported_as_invalid_not_transport_error(monkeypatch):
    monkeypatch.setenv("CDP_API_KEY_ID", "i"); monkeypatch.setenv("CDP_API_KEY_SECRET", "s")
    monkeypatch.setattr(cf, "_auth_headers", lambda kind: {})

    class R:
        status_code = 400
        content = b"x"
        def json(self): return {"isValid": False, "invalidReason": "invalid_exact_evm_payload_signature"}

    monkeypatch.setattr(cf.requests, "post", lambda *a, **k: R())
    assert cf.verify_payment({}, {}) == {"ok": False, "reason": "invalid_exact_evm_payload_signature"}
