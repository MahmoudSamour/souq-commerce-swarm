import pytest
from agents.discovery.market_researcher import MarketResearchAgent, AgentDemandSignal, MarketResearchDirective
from agents.core.conductor import RaisConductor
from agents.analytics.negotiation_tracker import NegotiationTracker
from agents.analytics.traffic_telemetry import TrafficTelemetryEngine


def test_market_research_empty_db_is_unvalidated(tmp_path):
    db_file = str(tmp_path / "mr_empty.duckdb")
    researcher = MarketResearchAgent()
    trends = researcher.scan_agent_economy_trends(db_path=db_file)
    assert len(trends) == 6
    for t in trends:
        assert t["search_volume_score"] == 0.0
        assert t["empirical_calls"] == 0
        assert t["settled_count"] == 0
        assert t["demand_state"] == "UNVALIDATED"


def test_market_research_trends_scale_with_real_telemetry(tmp_path):
    db_file = str(tmp_path / "mr_live.duckdb")
    neg = NegotiationTracker(db_path=db_file)
    neg.log_negotiation(
        client_agent_id="agent-test-1",
        client_user_agent="pytest-agent/1.0",
        tool_requested="prediction_market_arbitrage_radar",
        initial_quote_usd=0.04,
        settled_price_usd=None,
        payment_protocol="x402_http",
        outcome="CHALLENGED_402",
        latency_ms=15,
    )
    neg.log_negotiation(
        client_agent_id="agent-test-1",
        client_user_agent="pytest-agent/1.0",
        tool_requested="prediction_market_arbitrage_radar",
        initial_quote_usd=0.04,
        settled_price_usd=0.04,
        payment_protocol="x402_http",
        outcome="SETTLED",
        latency_ms=25,
    )
    tel = TrafficTelemetryEngine(db_path=db_file)
    tel.record_request(
        endpoint="/api/tools/call",
        method="POST",
        status_code=200,
        client_ip="127.0.0.1",
        user_agent="pytest-agent/1.0",
        duration_ms=12,
        tool_name="smart_contract_honeypot_radar",
        billing_status="FREE_TIER",
    )

    researcher = MarketResearchAgent()
    trends = {t["target_tool"]: t for t in researcher.scan_agent_economy_trends(db_path=db_file)}

    pm = trends["prediction_market_arbitrage_radar"]
    assert pm["demand_state"] == "VALIDATED"
    assert pm["settled_count"] == 1
    assert pm["empirical_calls"] >= 2
    assert pm["search_volume_score"] > 0.0

    hc = trends["smart_contract_honeypot_radar"]
    assert hc["demand_state"] == "VALIDATED"
    assert hc["empirical_calls"] >= 1
    assert hc["search_volume_score"] > 0.0

    # Untouched tool remains UNVALIDATED
    whale = trends["smart_money_whale_flow_radar"]
    assert whale["demand_state"] == "UNVALIDATED"
    assert whale["search_volume_score"] == 0.0


def test_market_research_empirical_funnel_health(tmp_path):
    db_file = str(tmp_path / "mr_funnel.duckdb")
    researcher = MarketResearchAgent()
    moat = researcher.analyze_competitive_moat(db_path=db_file)
    assert moat["total_402_challenges"] == 0
    assert moat["total_settled"] == 0
    assert moat["conversion_rate_pct"] == 0.0


def test_market_research_review_and_directive(tmp_path):
    db_file = str(tmp_path / "mr_review.duckdb")
    researcher = MarketResearchAgent()
    sample_catalog = [
        {"concept_id": "PREDICTION_MARKET_ARBITRAGE", "title": "Polymarket Arbitrage", "suggested_price": 0.04},
        {"concept_id": "SMART_CONTRACT_HONEYPOT_RADAR", "title": "Honeypot Radar", "suggested_price": 0.04},
        {"concept_id": "CROSS_EXCHANGE_ARBITRAGE", "title": "Cross Exchange Arb", "suggested_price": 0.03},
    ]
    review_res = researcher.review_catalog_and_decide(sample_catalog, db_path=db_file)
    assert review_res["status"] == "REVIEW_COMPLETE"
    assert review_res["total_items_reviewed"] == 3
    directive = review_res["market_directive"]
    assert "prioritized_tools" in directive
    assert len(directive["aeo_target_keywords"]) > 0
    assert "strategic_verdict" in directive
    for item in review_res["reviewed_catalog"]:
        assert item["demand_state"] == "UNVALIDATED"
        assert item["market_demand_score"] == 0.0


def test_conductor_integrates_market_researcher(tmp_path):
    conductor = RaisConductor(db_path=str(tmp_path / "conductor_mr.duckdb"))
    report = conductor.run_daily_cycle()
    assert report["status"] == "LIVE_ZERO_REVENUE"
    assert report["verified_revenue_usd"] == 0.0
    assert len(report["active_catalog"]) == 6
    assert "market_research" in report
    mr = report["market_research"]
    assert mr["status"] == "REVIEW_COMPLETE"
    assert "market_directive" in mr
    pt = mr["market_directive"]["prioritized_tools"]
    assert len(pt) == len(set(pt)) == 6
