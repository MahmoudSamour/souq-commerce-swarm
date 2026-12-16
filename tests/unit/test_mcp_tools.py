import pytest
from agents.production.mcp_tool_builder import (
    ExecutionLiquidityRouter,
    CrossExchangeArbitrageScanner,
    SmartMoneyWhaleRadar,
    PredictionMarketArbitrageRadar,
    AgentPretradeRiskBundle,
)


def test_execution_liquidity_router_validation():
    router = ExecutionLiquidityRouter()
    bad_sym = router.route_execution("INVALID SYMBOL!!")
    assert bad_sym["status"] == "error"
    assert bad_sym["error"] == "invalid_symbol"

    bad_side = router.route_execution("BTC/USDT", side="HOLD", trade_size_usd=500.0)
    assert bad_side["status"] == "error"
    assert bad_side["error"] == "invalid_side"

    bad_sz = router.route_execution("BTC/USDT", side="BUY", trade_size_usd=-10.0)
    assert bad_sz["status"] == "error"
    assert bad_sz["error"] == "invalid_trade_size"


def test_prediction_market_dip_barrier_classification():
    radar = PredictionMarketArbitrageRadar()
    is_barrier, is_below = radar._classify_contract(
        question="Will Bitcoin dip to $45,000?",
        event_title="Bitcoin Price Targets",
        group_item="$45,000",
        spot=44975.0,
        strike=45000.0,
    )
    assert is_barrier is True
    assert is_below is True

    prob = radar.calculate_spot_implied_probability(
        spot_price=44975.0,
        strike_price=45000.0,
        days_to_expiry=14.0,
        annualized_volatility=0.55,
        is_barrier=is_barrier,
        is_below=is_below,
    )
    assert prob == 0.99


def test_prediction_market_clob_enrichment_and_offline_feed():
    class _MockFeed:
        def fetch_spot_price(self, symbol):
            return 60000.0, "mock_spot"

        def fetch_realized_volatility(self, symbol, lookback_days=30):
            return 0.55

        def fetch_polymarket_events(self, limit=100):
            return [{
                "title": "Bitcoin Price",
                "slug": "btc-price",
                "endDate": "2099-01-01T00:00:00Z",
                "markets": [{
                    "question": "Will Bitcoin dip to $50,000?",
                    "slug": "btc-dip-50k",
                    "outcomes": ["Yes", "No"],
                    "outcomePrices": ["0.35", "0.65"],
                    "volume24hr": 120000,
                    "clobTokenIds": '["123456", "654321"]',
                }],
            }]

        def fetch_polymarket_clob_book(self, token_id):
            assert token_id == "123456"
            return {
                "token_id": token_id,
                "best_bid": 0.34,
                "best_ask": 0.36,
                "midpoint": 0.35,
                "spread_bps": 571.43,
                "top10_bid_liquidity_usd": 5000.0,
                "top10_ask_liquidity_usd": 4500.0,
            }

    radar = PredictionMarketArbitrageRadar(feed=_MockFeed())
    res = radar.scan_prediction_arbitrage(asset="BTC", limit=5)
    assert res["status"] == "success"
    assert res["opportunities_analyzed"] == 1
    mkt = res["market_discrepancies"][0]
    assert mkt["contract_type"] == "one_touch_barrier"
    assert mkt["direction"] == "BELOW_STRIKE"
    assert mkt["clob_orderbook"]["midpoint"] == 0.35


def test_execution_liquidity_router_with_mock_feed():
    class _MockFeed:
        def fetch_spot_order_book(self, symbol, limit=100):
            bids = [(50000.0, 2.0), (49990.0, 5.0)]
            asks = [(50010.0, 1.0), (50020.0, 5.0)]
            return bids, asks, "mock_venue"

    router = ExecutionLiquidityRouter(feed=_MockFeed())
    res = router.route_execution("BTC/USDT", side="BUY", trade_size_usd=100000.0)
    assert res["status"] == "success"
    assert res["data_source"] == "live:mock_venue"
    assert "microstructure" in res
    assert "execution_simulation" in res
    assert res["execution_simulation"]["fully_filled"] is True
    assert res["execution_simulation"]["expected_vwap"] > 50010.0


def test_agent_pretrade_risk_bundle_with_mocks():
    class _MockRouter:
        def route_execution(self, symbol="BTC/USDT", side="BUY", trade_size_usd=10000.0):
            return {
                "status": "success",
                "microstructure": {"liquidation_cascade_risk_score": 0.1},
                "execution_simulation": {"slippage_bps": 1.2, "execution_safety_grade": "OPTIMAL_LIQUIDITY"},
            }

    class _MockHoneypot:
        def audit_contract_code(self, source_code="", token_symbol="TKN", contract_address=None):
            return {
                "status": "success",
                "verdict": "SAFE",
                "is_honeypot": False,
                "critical_count": 0,
                "total_issues": 0,
            }

    bundle = AgentPretradeRiskBundle(execution_router=_MockRouter(), honeypot_radar=_MockHoneypot())
    res = bundle.evaluate_pretrade_risk(
        symbol="BTC/USDT",
        order_size_usd=10000.0,
        side="BUY",
        token_address="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
        chain="base",
    )
    assert res["status"] == "success"
    assert res["pretrade_verdict"] == "PROCEED"
    assert res["contract_risk"]["is_honeypot"] is False
    assert res["execution_liquidity"]["execution_simulation"]["slippage_bps"] == 1.2
