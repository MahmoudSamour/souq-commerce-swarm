# souq-mcp (Python SDK & MCP Bridge v0.4.0)

Official Python SDK and stdio MCP server for **SOUQ Commerce Swarm** (`https://api.souqswarm.tech`).

## Installation

```bash
pip install souq-mcp
```

## Quickstart

```python
from souq_mcp import SouqClient

client = SouqClient(
    endpoint="https://api.souqswarm.tech",
    api_key="souq_trial_or_live_key",
)

# Check account status
status = client.account_status()

# Execute unified 100-level VWAP + OBI execution router ($0.03)
res = client.execution_router(symbol="BTC/USDT", side="BUY", trade_size_usd=10000.0)

# Execute composite pre-trade risk bundle ($0.06)
risk = client.pretrade_risk_bundle(
    symbol="BTC/USDT",
    order_size_usd=10000.0,
    token_address="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    chain="base",
)
```

## Available Tools (v0.4.0)

| Tool | Price (USDC) | Description |
| :--- | :--- | :--- |
| `souq_account_status` | **FREE** | Inspect prepaid credit balance, Base USDC wallet, and catalog pricing. |
| `souq_request_capability` | **FREE** | Submit a missing tool, data feed, or workflow request with optional use case and max willingness-to-pay. |
| `prediction_market_arbitrage_radar` | **$0.04** | Live Polymarket binary contracts vs Deribit DVOL/realized vol & barrier/European pricing with CLOB book depth. |
| `smart_contract_honeypot_radar` | **$0.04** | Live Base RPC + Blockscout source/bytecode inspection and honeypot trap detection. |
| `cross_exchange_arbitrage_scanner` | **$0.03** | Live multi-venue Spot vs Perpetual Futures basis, carry APR, and funding rate arbitrage. |
| `execution_liquidity_router` | **$0.03** | Unified multi-venue 100-level VWAP/slippage simulator + OBI & liquidation cascade risk router. |
| `smart_money_whale_flow_radar` | **$0.03** | Live institutional block trades, liquidity clusters, open interest, and funding imbalances. |
| `agent_pretrade_risk_bundle` | **$0.06** | Composite 1-call pre-trade gate combining `smart_contract_honeypot_radar` and `execution_liquidity_router`. |
