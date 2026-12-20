import importlib
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import pytest
from starlette.testclient import TestClient

from agents.analytics.negotiation_tracker import NegotiationTracker
from agents.analytics.traffic_telemetry import TrafficTelemetryEngine
from agents.discovery.demand_ledger import DemandLedger
from agents.treasury.db_backend import db_transaction


@pytest.fixture(scope="module")
def isolated_server(tmp_path_factory):
    tmp_dir = tmp_path_factory.mktemp("demand_ledger_server")
    db_file = str(tmp_dir / "test_demand_server.duckdb")
    receipts_dir = str(tmp_dir / "receipts")

    env_overrides = {
        "SOUQ_DUCKDB_PATH": db_file,
        "SOUQ_RECEIPTS_DIR": receipts_dir,
        "SOUQ_ALLOW_TEST_SIMULATION": "true",
        "SOUQ_ENABLE_FREE_TRIAL": "false",
    }
    prev_env = {k: os.environ.get(k) for k in env_overrides}
    os.environ.update(env_overrides)
    try:
        if "scripts.koyeb_server" in sys.modules:
            mod = importlib.reload(sys.modules["scripts.koyeb_server"])
        else:
            import scripts.koyeb_server as mod
        yield mod, TestClient(mod.app), db_file
    finally:
        for k, v in prev_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def test_demand_ledger_rate_limit_and_sanitization(tmp_path):
    db_file = str(tmp_path / "demand_rate.duckdb")
    ledger = DemandLedger(db_path=db_file)
    now = datetime(2026, 12, 16, 12, 0, tzinfo=timezone.utc)

    for idx in range(5):
        res = ledger.record_demand_signal(
            source_channel="MCP_REQUEST_TOOL",
            buyer_segment="AI_AGENT",
            requested_slug=f"slug_{idx}_" + ("x" * 80),
            client_ip_hash="ip_hash_alpha",
            use_case_summary="<b>Need</b> live\n\tfeed " + ("a" * 320),
            arg_keys=["symbol", "bad key!", "limit"],
            willing_to_pay_usd=5000.0 if idx == 0 else -5.0,
            now_utc=now + timedelta(minutes=idx),
        )
        assert res["accepted"] is True
        assert len(res["requested_slug"]) <= 64
        if idx == 0:
            assert res["willing_to_pay_usd"] == 1000.0
        else:
            assert res["willing_to_pay_usd"] == 0.0

    # 6th submission within 24h from same client_ip_hash must be rate-limited
    blocked = ledger.record_demand_signal(
        source_channel="MCP_REQUEST_TOOL",
        buyer_segment="AI_AGENT",
        requested_slug="sixth_slug",
        client_ip_hash="ip_hash_alpha",
        now_utc=now + timedelta(hours=1),
    )
    assert blocked["accepted"] is False
    assert blocked["status"] == "rate_limited"
    assert blocked["reason"] == "rate_limit_exceeded"

    # Different IP hash is allowed, and HTML/control chars were stripped
    other = ledger.record_demand_signal(
        source_channel="WEB_INTENT_FORM",
        buyer_segment="HUMAN",
        requested_slug="other_ip_slug",
        client_ip_hash="ip_hash_beta",
        use_case_summary="<script>alert(1)</script>Need alert",
        now_utc=now + timedelta(hours=1),
    )
    assert other["accepted"] is True

    with db_transaction(db_file, read_only=True) as con:
        row = con.execute(
            "SELECT use_case_summary FROM customer_demand_signals WHERE signal_id = ?",
            (other["signal_id"],),
        ).fetchone()
        assert row is not None
        assert "<script>" not in row[0]
        assert "Need alert" in row[0]


def test_recompute_refresh_queue_lifecycle_states(tmp_path):
    db_file = str(tmp_path / "refresh_queue.duckdb")
    tel = TrafficTelemetryEngine(db_path=db_file)
    neg = NegotiationTracker(db_path=db_file)
    ledger = DemandLedger(db_path=db_file)
    now = datetime.now(timezone.utc)

    # 1) Baseline empty DB -> DORMANT with refresh_interval_hours == 0
    empty_res = ledger.recompute_refresh_queue(now_utc=now)
    for slug, info in empty_res["services"].items():
        assert info["lifecycle_state"] == "DORMANT"
        assert info["refresh_interval_hours"] == 0

    # 2) 2 free trials in 7d -> TRIAL_WARM (72h)
    tel.record_request(
        "POST", "/api/tools/call", 200, "198.51.100.1", "Claude-Code/1.0",
        tool_name="smart_contract_honeypot_radar", billing_status="FREE_TRIAL_EVALUATION",
    )
    tel.record_request(
        "POST", "/api/tools/call", 200, "198.51.100.2", "Claude-Code/1.0",
        tool_name="smart_contract_honeypot_radar", billing_status="FREE_TRIAL_EVALUATION",
    )

    # 3) 1 paid call -> ACTIVE_PAID (24h)
    neg.log_negotiation(
        client_agent_id="buyer-agent",
        client_user_agent="buyer-agent/1.0",
        tool_requested="prediction_market_arbitrage_radar",
        initial_quote_usd=0.04,
        settled_price_usd=0.04,
        payment_protocol="x402_eip3009",
        outcome="SETTLED",
        latency_ms=12,
    )

    # 4) Old telemetry > 30d with 0 trials and 0 paid calls -> SUNSET_CANDIDATE (0h)
    with db_transaction(db_file, read_only=False) as con:
        con.execute(
            """
            INSERT INTO http_traffic_telemetry (
                request_id, timestamp_utc, method, endpoint, status_code,
                client_ip_hash, user_agent, client_category, tool_name,
                billing_status, duration_ms, is_scanner_noise
            ) VALUES (?, ?, 'POST', '/api/tools/call', 402, 'old_ip', 'agent', 'AI_AGENT', ?, 'HTTP_402_CHALLENGE', 5, FALSE)
            """,
            ("REQ-OLD-001", now - timedelta(days=35), "execution_liquidity_router"),
        )

    res = ledger.recompute_refresh_queue(now_utc=now)
    assert res["services"]["prediction_market_arbitrage_radar"]["lifecycle_state"] == "ACTIVE_PAID"
    assert res["services"]["prediction_market_arbitrage_radar"]["refresh_interval_hours"] == 24

    assert res["services"]["smart_contract_honeypot_radar"]["lifecycle_state"] == "TRIAL_WARM"
    assert res["services"]["smart_contract_honeypot_radar"]["refresh_interval_hours"] == 72

    assert res["services"]["execution_liquidity_router"]["lifecycle_state"] == "SUNSET_CANDIDATE"
    assert res["services"]["execution_liquidity_router"]["refresh_interval_hours"] == 0

    assert res["services"]["cross_exchange_arbitrage_scanner"]["lifecycle_state"] == "DORMANT"
    assert res["services"]["cross_exchange_arbitrage_scanner"]["refresh_interval_hours"] == 0


def test_api_requests_honeypot_and_submission(isolated_server):
    mod, client, db_file = isolated_server

    # Bot trap: non-empty website_honeypot returns 200 ok WITHOUT writing to DB
    trap_res = client.post(
        "/api/requests",
        headers={"X-Forwarded-For": "203.0.113.77"},
        json={
            "requested_slug": "spam_bot_tool",
            "buyer_segment": "HUMAN",
            "use_case": "Buy cheap spam",
            "willing_to_pay_usd": 99.0,
            "website_honeypot": "https://spam-bot.example",
        },
    )
    assert trap_res.status_code == 200
    assert trap_res.json() == {"status": "ok"}

    with db_transaction(db_file, read_only=True) as con:
        cnt = con.execute(
            "SELECT COUNT(*) FROM customer_demand_signals WHERE requested_slug = 'spam_bot_tool'"
        ).fetchone()[0]
        assert int(cnt) == 0

    # Real human request writes to DB
    ok_res = client.post(
        "/api/requests",
        headers={"X-Forwarded-For": "203.0.113.78"},
        json={
            "requested_slug": "solana_mev_shield",
            "buyer_segment": "HUMAN",
            "use_case": "Protect swap routes from sandwiching",
            "willing_to_pay_usd": 10.0,
            "contact_optional": "dev@example.com",
            "website_honeypot": "",
        },
    )
    assert ok_res.status_code == 200, ok_res.text
    body = ok_res.json()
    assert body["status"] == "ok"
    assert body["accepted"] is True
    assert body["requested_slug"] == "solana_mev_shield"


def test_mcp_and_rest_souq_request_capability_free_discovery(isolated_server):
    _, client, _ = isolated_server

    # 1. Appears in POST /mcp tools/list
    list_res = client.post(
        "/mcp",
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}},
    )
    assert list_res.status_code == 200
    tool_names = [t["name"] for t in list_res.json()["result"]["tools"]]
    assert "souq_request_capability" in tool_names

    # 2. Executes at $0.00 via POST /mcp without API key
    mcp_call = client.post(
        "/mcp",
        headers={"X-Forwarded-For": "203.0.113.90"},
        json={
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "souq_request_capability",
                "arguments": {
                    "capability_needed": "base_dex_rug_check",
                    "use_case": "Check LP lock status before swap",
                    "input_keys_hint": ["pool_address", "chain"],
                    "max_willing_to_pay_usd": 0.05,
                },
            },
        },
    )
    assert mcp_call.status_code == 200
    assert mcp_call.headers.get("X-Souq-Billing") == "FREE_DISCOVERY"
    mcp_payload = json.loads(mcp_call.json()["result"]["content"][0]["text"])
    assert mcp_payload["accepted"] is True
    assert mcp_payload["cost_usd"] == 0.0
    assert mcp_payload["signal_tier"] == 2

    # 3. Executes at $0.00 via POST /api/tools/call without API key
    rest_call = client.post(
        "/api/tools/call",
        headers={"X-Forwarded-For": "203.0.113.91"},
        json={
            "tool": "souq_request_capability",
            "arguments": {
                "capability_needed": "kalshi_odds_bridge",
                "use_case": "Compare Kalshi vs Polymarket",
                "max_willing_to_pay_usd": 0.02,
            },
        },
    )
    assert rest_call.status_code == 200
    assert rest_call.headers.get("X-Souq-Billing") == "FREE_DISCOVERY"
    rest_data = rest_call.json()
    assert rest_data["accepted"] is True
    assert rest_data["cost_usd"] == 0.0


def test_http_402_payload_includes_human_topup_url(isolated_server):
    mod, client, _ = isolated_server

    # 402 from unauthenticated x402 challenge
    res = client.post(
        "/api/tools/call",
        headers={"X-Forwarded-For": "203.0.113.105"},
        json={"tool": "prediction_market_arbitrage_radar", "asset": "BTC"},
    )
    assert res.status_code == 402
    data = res.json()
    assert "human_topup_url" in data
    assert data["human_topup_url"].endswith("/#topup?tool=prediction_market_arbitrage_radar")

    # 402 from exhausted prepaid API key
    ok_key, key_info = mod.api_key_ledger.issue_or_topup_key(
        "ref_low_bal_402", 0.005, owner_label="low_bal"
    )
    assert ok_key is True
    res_key = client.post(
        "/api/tools/call",
        headers={"X-API-Key": key_info["api_key"]},
        json={"tool": "smart_contract_honeypot_radar", "contract_address": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"},
    )
    assert res_key.status_code == 402
    data_key = res_key.json()
    assert "human_topup_url" in data_key
    assert data_key["human_topup_url"].endswith("/#topup?tool=smart_contract_honeypot_radar")


def test_daily_demand_digest_dry_run_empty_duckdb(tmp_path):
    import json
    import subprocess
    import sys
    from datetime import datetime, timezone

    db_path = tmp_path / "empty_digest.duckdb"
    out_dir = tmp_path / "reports"
    proc = subprocess.run(
        [
            sys.executable,
            "scripts/run_daily_demand_digest.py",
            "--dry-run",
            "--db-path",
            str(db_path),
            "--output-dir",
            str(out_dir),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "SOUQ Daily Demand & Revenue Digest" in proc.stdout

    today_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    report_file = out_dir / f"digest_{today_utc}.json"
    assert report_file.is_file()

    payload = json.loads(report_file.read_text(encoding="utf-8"))
    assert payload["backend"] == "duckdb"
    assert payload["revenue"]["total_24h"] == 0.0
    assert payload["revenue"]["total_7d"] == 0.0
    assert payload["revenue"]["total_all_time"] == 0.0
    assert payload["gate4_approval_requests"] == []
