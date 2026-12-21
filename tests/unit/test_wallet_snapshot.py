from agents.production.wallet_snapshot import WalletSnapshot

ADDR = "0x20AD2Df115E999336BEb1ac9A3f23396d8011811"


def _fake(results):
    def rpc(self, method, params):
        return results[method], "mock"
    return rpc


def test_snapshot_values(monkeypatch):
    res = {
        "eth_blockNumber": "0x10",
        "eth_getBalance": hex(2 * 10**18),
        "eth_getTransactionCount": "0x3",
        "eth_getCode": "0x",
        "eth_call": hex(3_000_000),
    }
    monkeypatch.setattr(WalletSnapshot, "_rpc", _fake(res))
    out = WalletSnapshot().snapshot(ADDR)
    assert out["block_number"] == 16 and out["eth_balance"] == 2.0
    assert out["usdc_balance"] == 3.0 and out["outgoing_tx_count"] == 3
    assert out["has_contract_code"] is False


def test_eip7702_flag(monkeypatch):
    res = {"eth_blockNumber": "0x1", "eth_getBalance": "0x0", "eth_getTransactionCount": "0x1",
           "eth_getCode": "0xef0100" + "ab" * 20, "eth_call": "0x0"}
    monkeypatch.setattr(WalletSnapshot, "_rpc", _fake(res))
    out = WalletSnapshot().snapshot(ADDR)
    assert out["code_is_eip7702_delegation"] is True


def test_invalid_address():
    assert WalletSnapshot().snapshot("nope")["error"] == "invalid_parameter"


def test_upstream_failure(monkeypatch):
    def boom(self, m, p):
        raise RuntimeError("down")
    monkeypatch.setattr(WalletSnapshot, "_rpc", boom)
    assert WalletSnapshot().snapshot(ADDR)["error"] == "upstream_unavailable"
