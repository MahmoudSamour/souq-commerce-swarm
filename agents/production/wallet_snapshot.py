"""wallet_snapshot: live Base-mainnet wallet facts from public JSON-RPC.

Returns only values read from chain at call time: ETH balance, USDC balance,
nonce (outgoing tx count) and whether the address has contract code.
No scoring, no estimates. Source and block number are included for audit.
"""
from __future__ import annotations

import re
import time
from typing import Any, Dict, List

import requests

BASE_RPCS: List[str] = ["https://base-rpc.publicnode.com", "https://mainnet.base.org"]
USDC_BASE = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
_ADDR = re.compile(r"^0x[0-9a-fA-F]{40}$")


class WalletSnapshot:
    def __init__(self, rpcs: List[str] | None = None, timeout: float = 6.0):
        self.rpcs = rpcs or BASE_RPCS
        self.timeout = timeout

    def _rpc(self, method: str, params: list) -> Any:
        last = "no_rpc"
        for url in self.rpcs:
            try:
                r = requests.post(
                    url,
                    json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                    timeout=self.timeout,
                )
                j = r.json()
                if "result" in j:
                    return j["result"], url
                last = str(j.get("error"))[:120]
            except Exception as exc:  # noqa: BLE001
                last = type(exc).__name__
        raise RuntimeError(last)

    def snapshot(self, address: str) -> Dict[str, Any]:
        if not isinstance(address, str) or not _ADDR.match(address.strip()):
            return {"error": "invalid_parameter", "message": "'address' must be a 0x-prefixed 20-byte hex address."}
        a = address.strip()
        try:
            block, src = self._rpc("eth_blockNumber", [])
            eth, _ = self._rpc("eth_getBalance", [a, "latest"])
            nonce, _ = self._rpc("eth_getTransactionCount", [a, "latest"])
            code, _ = self._rpc("eth_getCode", [a, "latest"])
            data = "0x70a08231" + a[2:].lower().rjust(64, "0")
            usdc, _ = self._rpc("eth_call", [{"to": USDC_BASE, "data": data}, "latest"])
        except Exception as exc:  # noqa: BLE001
            return {"error": "upstream_unavailable", "message": f"Base RPC failed: {exc}"}
        return {
            "address": a,
            "chain": "base-mainnet",
            "chain_id": 8453,
            "block_number": int(block, 16),
            "eth_balance_wei": str(int(eth, 16)),
            "eth_balance": int(eth, 16) / 1e18,
            "usdc_balance_atomic": str(int(usdc, 16)),
            "usdc_balance": int(usdc, 16) / 1e6,
            "usdc_contract": USDC_BASE,
            "outgoing_tx_count": int(nonce, 16),
            # EIP-7702 delegated EOAs have code starting 0xef0100: report as EOA-with-delegation.
            "has_contract_code": code not in ("0x", "0x0"),
            "code_is_eip7702_delegation": code.lower().startswith("0xef0100"),
            "source": src,
            "retrieved_at": int(time.time()),
        }
