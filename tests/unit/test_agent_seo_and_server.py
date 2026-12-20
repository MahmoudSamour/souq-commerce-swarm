import os
import sys
import json
import hmac
import time
import base64
import hashlib
import importlib
import pytest
from starlette.testclient import TestClient


@pytest.fixture(scope="module")
def server_module(tmp_path_factory):
    """
    Imports/reloads scripts.koyeb_server wired to an isolated temporary DuckDB & receipts dir
    so test runs never pollute data/souq_treasury_lake.duckdb or data/receipts/.
    """
    tmp_dir = tmp_path_factory.mktemp("koyeb_server_isolated")
    db_file = str(tmp_dir / "test_souq.duckdb")
    receipts_dir = str(tmp_dir / "receipts")

    env_overrides = {
        "SOUQ_DUCKDB_PATH": db_file,
        "SOUQ_RECEIPTS_DIR": receipts_dir,
        "SOUQ_ALLOW_TEST_SIMULATION": "true",
        "SOUQ_ENABLE_FREE_TRIAL": "true",
    }
    prev_env = {k: os.environ.get(k) for k in env_overrides}
    os.environ.update(env_overrides)

    try:
        if "scripts.koyeb_server" in sys.modules:
            mod = importlib.reload(sys.modules["scripts.koyeb_server"])
        else:
            import scripts.koyeb_server as mod
        yield mod
    finally:
        for k, v in prev_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


@pytest.fixture(scope="module")
def client(server_module):
    return TestClient(server_module.app)


def test_homepage_serves_html(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "SOUQ" in response.text
    assert "Token Savings Calculator" in response.text
    assert "Mint Prepaid X-API-Key" in response.text


def test_agent_seo_llms_txt(client):
    response = client.get("/llms.txt")
    assert response.status_code == 200
    assert "SOUQ Autonomous Commerce Swarm" in response.text
    assert "x402-v1.0" in response.text


def test_agent_seo_robots_txt(client):
    response = client.get("/robots.txt")
    assert response.status_code == 200
    assert "User-agent: GPTBot" in response.text
    assert "User-agent: ClaudeBot" in response.text


def test_agent_seo_sitemap_xml(client):
    response = client.get("/sitemap.xml")
    assert response.status_code == 200
    assert "urlset" in response.text


def test_indexnow_key_route(client):
    response = client.get("/souq-agent-commerce-index-key-2026.txt")
    assert response.status_code == 200
    assert response.text.strip() == "souq-agent-commerce-index-key-2026"


def test_agent_seo_llms_full_txt(client):
    response = client.get("/llms-full.txt")
    assert response.status_code == 200
    assert "SOUQ Autonomous Commerce Swarm" in response.text


def test_agent_seo_openapi_json(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200
    data = response.json()
    assert data["openapi"] == "3.1.0"
    assert "/api/tools/call" in data["paths"]
    assert "/api/credits/topup" in data["paths"]
    assert "/mcp" in data["paths"]


def test_agent_seo_agent_card_json(client):
    response = client.get("/.well-known/agent-card.json")
    assert response.status_code == 200
    data = response.json()
    assert "skills" in data
    assert len(data["skills"]) == 6

    agent_json = client.get("/.well-known/agent.json")
    assert agent_json.status_code == 200
    assert len(agent_json.json()["skills"]) == 6


def test_well_known_mcp_discovery(client):
    response = client.get("/.well-known/mcp.json")
    assert response.status_code == 200
    data = response.json()
    assert "tools" in data
    assert data["settlement"]["currency"] == "USDC"
    assert "streamable" in data["transport"]


def test_health_probe(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_security_headers_and_protection(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers.get("X-Frame-Options") == "DENY"
    assert response.headers.get("X-Content-Type-Options") == "nosniff"
    assert response.headers.get("Referrer-Policy") == "strict-origin-when-cross-origin"

    large_payload_headers = {"Content-Length": "2097152"}
    oversized_res = client.post("/api/tools/call", headers=large_payload_headers)
    assert oversized_res.status_code == 413
    assert "Payload Too Large" in oversized_res.json()["error"]


def test_unknown_tool_returns_404_before_trial(client):
    res = client.post(
        "/api/tools/call",
        headers={"CF-Connecting-IP": "198.51.100.99"},
        json={"tool": "nonexistent_tool_xyz"},
    )
    assert res.status_code == 404
    assert res.json()["error"] == "Unknown tool"


def test_free_trial_and_cf_ip_isolation(client, monkeypatch):
    monkeypatch.setenv("SOUQ_FREE_TRIAL_DAILY_LIMIT", "1")
    # First call for caller IP A receives 1 free trial
    payload = {"tool": "smart_contract_honeypot_radar", "source_code": "contract Safe { uint256 x; }", "token_symbol": "SAFE"}
    ip_a = {"CF-Connecting-IP": "198.51.100.10"}
    res = client.post("/api/tools/call", headers=ip_a, json=payload)
    assert res.status_code == 200
    assert res.json()["status"] == "success"
    assert res.headers.get("X-Souq-Billing") == "FREE_TRIAL_EVALUATION"
    # Unsourced ROI/token-savings claims were removed (no measured basis).
    assert res.headers.get("X-Souq-Tokens-Saved") is None
    assert res.headers.get("X-Souq-Net-ROI") is None

    # Second consecutive call for IP A without payment hits HTTP 402
    res2 = client.post("/api/tools/call", headers=ip_a, json=payload)
    assert res2.status_code == 402
    assert res2.json()["error"] == "Payment Required"
    assert res2.headers.get("X-Souq-Price-USDC") == "0.01"
    assert res2.headers.get("X-Souq-Billing") == "HTTP_402_CHALLENGE"

    # Separate caller IP B behind same Koyeb proxy gets its own free trial
    ip_b = {"CF-Connecting-IP": "198.51.100.11"}
    res_b = client.post("/api/tools/call", headers=ip_b, json=payload)
    assert res_b.status_code == 200
    assert res_b.headers.get("X-Souq-Billing") == "FREE_TRIAL_EVALUATION"


def test_prepaid_api_key_topup_debit_and_replay_guard(client):
    tx_hash = "0x_simulated_topup_tx_9001"
    topup_resp = client.post(
        "/api/credits/topup",
        json={"tx_hash": tx_hash, "simulated_amount_usd": 5.0, "label": "ci-agent"},
    )
    assert topup_resp.status_code == 200
    topup_data = topup_resp.json()
    assert topup_data["status"] == "CREDITED"
    assert topup_data["balance_usd"] == 5.0
    api_key = topup_data["api_key"]
    assert api_key.startswith("souq_live_")

    # Replay topup blocked
    replay_topup = client.post("/api/credits/topup", json={"tx_hash": tx_hash})
    assert replay_topup.status_code in (400, 409)

    # Check balance endpoint
    bal_resp = client.get("/api/credits/balance", headers={"X-API-Key": api_key})
    assert bal_resp.status_code == 200
    assert bal_resp.json()["balance_usd"] == 5.0

    # Paid call using prepaid X-API-Key from already-exhausted IP
    res = client.post(
        "/api/tools/call",
        headers={"CF-Connecting-IP": "198.51.100.10", "X-API-Key": api_key},
        json={"tool": "smart_contract_honeypot_radar", "source_code": "contract Safe { uint256 x; }", "token_symbol": "SAFE"},
    )
    assert res.status_code == 200
    assert res.json()["status"] == "success"
    assert res.headers.get("X-Souq-Billing") == "PAID_PREPAID_CREDIT"
    assert float(res.headers.get("X-Souq-Credit-Remaining-USD")) == 4.99

    # Submitting the topup tx hash directly on /api/tools/call must fail anti-replay
    cross_replay = client.post(
        "/api/tools/call",
        headers={"X-Payment-Tx": tx_hash},
        json={"tool": "smart_contract_honeypot_radar", "text": "hello"},
    )
    assert cross_replay.status_code == 400


def test_remote_streamable_http_mcp_endpoint(client):
    init_resp = client.post("/mcp", json={"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert init_resp.status_code == 200
    assert init_resp.json()["result"]["serverInfo"]["name"] == "souq-mcp"

    list_resp = client.post("/mcp", json={"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    assert list_resp.status_code == 200
    assert len(list_resp.json()["result"]["tools"]) == 8
    assert any(t["name"] == "souq_request_capability" for t in list_resp.json()["result"]["tools"])

    status_resp = client.post(
        "/mcp",
        json={"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "souq_account_status", "arguments": {}}},
    )
    assert status_resp.status_code == 200
    status_text = status_resp.json()["result"]["content"][0]["text"]
    assert "0x71C8F7E4E98a9667793d5B52b71C8A36e65F79bF" in status_text


def test_polar_webhook_signature_and_credit_minting(client, server_module):
    secret = "test_polar_webhook_secret_2026"
    old_secret = server_module.polar_adapter.webhook_secret
    server_module.polar_adapter.webhook_secret = secret

    def _sign_headers(raw_bytes: bytes, msg_id: str, ts_val: str) -> dict:
        signed_bytes = f"{msg_id}.{ts_val}.{raw_bytes.decode('utf-8')}".encode("utf-8")
        sig = base64.b64encode(
            hmac.new(secret.encode("utf-8"), signed_bytes, hashlib.sha256).digest()
        ).decode("utf-8")
        return {
            "webhook-id": msg_id,
            "webhook-timestamp": ts_val,
            "webhook-signature": f"v1,{sig}",
        }

    try:
        claim_token = "claim_tok_hardened_9991"
        base_data = {
            "id": "ord_test_9991",
            "total_amount": 500,
            "customer": {"email": "buyer@example.com"},
            "metadata": {"sku": "api_credit_pack_5", "souq_claim_token": claim_token},
        }
        wh_id = "msg_123"
        now_ts = int(time.time())
        wh_ts = str(now_ts)

        # Invalid signature rejected
        paid_payload = {"type": "order.created", "data": {**base_data, "paid": True, "status": "paid"}}
        raw_paid = json.dumps(paid_payload).encode("utf-8")
        bad = client.post(
            "/webhooks/polar",
            content=raw_paid,
            headers={"webhook-id": wh_id, "webhook-timestamp": wh_ts, "webhook-signature": "v1,invalid"},
        )
        assert bad.status_code == 401

        # Expired timestamp (> 300s) rejected
        expired_ts = str(now_ts - 400)
        expired = client.post(
            "/webhooks/polar",
            content=raw_paid,
            headers=_sign_headers(raw_paid, "msg_expired", expired_ts),
        )
        assert expired.status_code in (401, 403)

        # Explicit unpaid order.created (paid=False) rejected cleanly
        unpaid_explicit = json.dumps(
            {"type": "order.created", "data": {**base_data, "id": "ord_unpaid_1", "paid": False}}
        ).encode("utf-8")
        unpaid_resp = client.post(
            "/webhooks/polar",
            content=unpaid_explicit,
            headers=_sign_headers(unpaid_explicit, "msg_unpaid_1", wh_ts),
        )
        assert unpaid_resp.status_code == 200
        assert unpaid_resp.json()["status"] == "REJECTED"
        assert unpaid_resp.json()["reason"] == "order_not_paid"

        # Unconfirmed order.created without paid=True or paid status rejected cleanly
        unconfirmed_raw = json.dumps(
            {"type": "order.created", "data": {**base_data, "id": "ord_unconfirmed_2"}}
        ).encode("utf-8")
        unconfirmed_resp = client.post(
            "/webhooks/polar",
            content=unconfirmed_raw,
            headers=_sign_headers(unconfirmed_raw, "msg_unconfirmed_2", wh_ts),
        )
        assert unconfirmed_resp.status_code == 200
        assert unconfirmed_resp.json()["status"] == "REJECTED"
        assert unconfirmed_resp.json()["reason"] == "order_payment_unconfirmed"

        # Paid order.created mints credits without leaking plaintext API key in webhook response
        ok = client.post(
            "/webhooks/polar",
            content=raw_paid,
            headers=_sign_headers(raw_paid, wh_id, wh_ts),
        )
        assert ok.status_code == 200
        body = ok.json()
        assert body["status"] == "PROCESSED"
        assert body["action"] == "PREPAID_API_KEY_ISSUED"
        assert body["credit_provisioning"]["claim_ready"] is True
        assert body["credit_provisioning"]["credits_added_usd"] == 5.0
        assert "api_key" not in body["credit_provisioning"]

        # One-time checkout claim exchanges sealed key with no-store caching
        claim_resp = client.get(f"/api/checkout/claim?claim={claim_token}")
        assert claim_resp.status_code == 200
        assert "no-store" in claim_resp.headers.get("Cache-Control", "").lower()
        claim_data = claim_resp.json()
        claimed_key = claim_data["api_key"]
        assert claimed_key.startswith("souq_live_")
        assert claimed_key not in ok.text
        assert claim_data["credits_added_usd"] == 5.0

        # Claimed X-API-Key executes a paid tool call
        tool_resp = client.post(
            "/api/tools/call",
            headers={"X-API-Key": claimed_key, "CF-Connecting-IP": "198.51.100.10"},
            json={"tool": "smart_contract_honeypot_radar", "source_code": "contract Safe { uint256 x; }", "token_symbol": "SAFE"},
        )
        assert tool_resp.status_code == 200
        assert tool_resp.headers.get("X-Souq-Billing") == "PAID_PREPAID_CREDIT"
        assert float(tool_resp.headers.get("X-Souq-Credit-Remaining-USD")) == 4.99

        # Second claim attempt returns 410 Gone
        second_claim = client.get(f"/api/checkout/claim?claim={claim_token}")
        assert second_claim.status_code == 410

        # Webhook JSON must not expose plaintext "souq_live_" key material either
        assert "souq_live_" not in ok.text
    finally:
        server_module.polar_adapter.webhook_secret = old_secret


def test_openapi_mcp_and_client_schema_consistency(client, server_module, monkeypatch):
    from pathlib import Path

    clients_py = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../clients/python"))
    monkeypatch.syspath_prepend(clients_py)

    disk_openapi = json.loads((Path(__file__).resolve().parents[2] / "web" / "openapi.json").read_text(encoding="utf-8"))
    live_openapi = client.get("/openapi.json").json()
    disk_props = disk_openapi["paths"]["/api/tools/call"]["post"]["requestBody"]["content"]["application/json"]["schema"]["properties"]
    live_props = live_openapi["paths"]["/api/tools/call"]["post"]["requestBody"]["content"]["application/json"]["schema"]["properties"]
    assert set(disk_props["tool"]["enum"]) == set(live_props["tool"]["enum"])

    server_schemas = {t["name"]: t for t in server_module.MCP_TOOLS_SCHEMA}
    paid_server_tools = {name for name in server_schemas if name not in ("souq_account_status", "souq_request_capability")}
    assert paid_server_tools == set(server_module.TOOL_ECONOMICS.keys())
    assert set(disk_props["tool"]["enum"]) == paid_server_tools

    from souq_mcp.mcp_server import TOOLS_METADATA

    client_schemas = {t["name"]: t for t in TOOLS_METADATA}
    assert set(client_schemas.keys()) == set(server_schemas.keys())


def test_trial_key_endpoint_and_rate_limit(client):
    res1 = client.post("/api/trial/key", headers={"X-Forwarded-For": "198.51.100.42"})
    assert res1.status_code == 200, res1.text
    d1 = res1.json()
    assert d1["status"] == "success"
    assert d1["api_key"].startswith("souq_trial_")
    assert d1["balance_usd"] == 0.5
    assert d1["rechargeable"] is True

    res2 = client.post("/api/trial/key", headers={"X-Forwarded-For": "198.51.100.42"})
    assert res2.status_code == 429


def test_cors_allows_souqswarm_frontend_origin(client):
    res = client.options(
        "/api/catalog",
        headers={
            "Origin": "https://souqswarm.tech",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert res.status_code == 200
    assert res.headers.get("access-control-allow-origin") == "https://souqswarm.tech"


def test_api_stats_endpoint_and_traffic_telemetry(client):
    headers = {"User-Agent": "Claude-Agent/1.0 (Anthropic)", "CF-Connecting-IP": "198.51.100.77"}
    res_agent = client.get("/health", headers=headers)
    assert res_agent.status_code == 200

    res = client.get("/api/stats")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "online"
    assert "sales_summary" in data
    assert "traffic_telemetry" in data
    assert data["traffic_telemetry"]["total_requests"] >= 1
    assert "AI_AGENT" in data["traffic_telemetry"]["client_categories"]
