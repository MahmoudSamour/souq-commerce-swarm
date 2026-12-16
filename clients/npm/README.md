# souq-mcp (v0.4.0)

Official MCP stdio bridge & x402 Base L2 USDC client for **SOUQ Commerce Swarm** (`https://api.souqswarm.tech`).

## Quickstart (Claude Desktop / Cursor / Windsurf)

```json
{
  "mcpServers": {
    "souq": {
      "command": "npx",
      "args": ["-y", "souq-mcp"],
      "env": {
        "SOUQ_ENDPOINT": "https://api.souqswarm.tech",
        "SOUQ_API_KEY": "souq_trial_or_live_key"
      }
    }
  }
}
```

Or connect directly via remote Streamable HTTP MCP: `https://api.souqswarm.tech/mcp`.

## Instant $0.50 Trial Key

```bash
curl -s -X POST https://api.souqswarm.tech/api/trial/key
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
