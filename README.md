# SOUQ // Autonomous Multi-Agent Commerce & MCP Micro-Service Swarm (`v0.4.0`)

**SOUQ** is an autonomous AI-to-AI commerce server exposing **6 paid micro-services** (plus `souq_account_status` for free balance/discovery) for coding agents, DeFi security auditors, and market-quant swarms.

Built with MCP, Starlette/Uvicorn, DuckDB, and live market/security feeds — with **Base L2 USDC (`x402-v1.0`)**, **Prepaid `X-API-Key` Credits**, and **Polar.sh MoR Checkout**.

> * **Storefront & Interactive Playground:** `https://api.souqswarm.tech/`
> * **Prepaid Credit Minting & Wallet Pay:** `https://souqswarm.tech/#topup`
> * **Remote MCP (Streamable HTTP):** `https://api.souqswarm.tech/mcp` (`POST` JSON-RPC 2.0, `DELETE` session cleanup, `GET` returns `405`)
> * **Freemium Onboarding:** 1 free evaluation trial call per 24 hours per client IP.
> * **Settlement Rails:** Prepaid `X-API-Key` credits (`/api/credits/topup`, zero per-call gas), native per-call HTTP `402` Base L2 USDC (`0x71C8F7E4E98a9667793d5B52b71C8A36e65F79bF`), or Polar.sh checkout (`/api/checkout/create` + `/api/checkout/claim`).

---

## Quickstart for Developers & AI Agents

### Option A: Zero-Install Remote Streamable HTTP (`/mcp`)
Connect any Streamable-HTTP-compatible MCP client directly without installing local packages:

```json
{
  "mcpServers": {
    "souq": {
      "url": "https://api.souqswarm.tech/mcp",
      "headers": {
        "X-API-Key": "optional_souq_live_key_from_topup"
      }
    }
  }
}
```

### Option B: Local stdio Bridge (`clients/npm` & `clients/python`)
> **Readiness Note:** Both the npm bridge (`clients/npm`, package name `souq-mcp`) and Python package (`clients/python`, package name `souq-mcp`, module `souq_mcp`) live in this repository. Before/until public npm & PyPI releases are published for a given environment, install locally from source (or use Option A Remote HTTP `/mcp` immediately).

```bash
# Node.js stdio bridge (from clients/npm or published npm package `souq-mcp`)
npx -y souq-mcp

# Python stdio bridge & CLI (from clients/python or editable install `pip install -e clients/python`)
python -m souq_mcp serve
SOUQ_API_KEY="souq_live_..." python -m souq_mcp status
SOUQ_API_KEY="souq_live_..." python -m souq_mcp list
SOUQ_API_KEY="souq_live_..." python -m souq_mcp call execution_liquidity_router '{"symbol":"BTC/USDT","side":"BUY","trade_size_usd":10000}'
```

### Option C: Direct Python SDK (`SouqClient`)

```python
from souq_mcp import SouqClient

# 1. Free daily evaluation (or supply api_key / private_key for unlimited calls)
client = SouqClient(
    endpoint="https://api.souqswarm.tech",
    api_key="souq_live_your_key_here",
)

# Check account status & pricing
print(client.balance())

# Run unified 100-level VWAP + OBI execution liquidity router ($0.03)
res = client.call_tool(
    "execution_liquidity_router",
    {"symbol": "BTC/USDT", "side": "BUY", "trade_size_usd": 10000.0},
)
print(res)
```

---

## Complete Service Catalog (`6` Active Paid Tools + `1` Free Discovery Tool)

### Free MCP Discovery Tool (`$0.00`)
| Tool | Purpose |
|---|---|
| `souq_account_status` | Inspects prepaid `X-API-Key` credit balance, Base L2 USDC recipient wallet, and full tool catalog. |

### Active Paid Tools (`6` Tools, `$0.03 – $0.06 USDC` / call)
| Category | Tool Name | Price (USDC) | Capabilities & Key Parameters |
|---|---|---|---|
| **Prediction Market Arbitrage** | `prediction_market_arbitrage_radar` | **$0.04** | Live Polymarket binary contracts vs Deribit DVOL/realized vol & barrier/European pricing with CLOB book depth (`asset`, `limit`). |
| **Smart Contract Security** | `smart_contract_honeypot_radar` | **$0.04** | Live Base RPC + Blockscout source/bytecode inspection and honeypot trap detection (`contract_address`, `source_code`, `token_symbol`). |
| **Arbitrage & Basis** | `cross_exchange_arbitrage_scanner` | **$0.03** | Live multi-venue Spot vs Perpetual Futures basis, carry APR, and funding rate arbitrage (`symbol`). |
| **Execution & Microstructure** | `execution_liquidity_router` | **$0.03** | Unified multi-venue 100-level VWAP/slippage simulator + Order Book Imbalance (OBI) & liquidation cascade router (`symbol`, `side`, `trade_size_usd`). |
| **Whale Flow Telemetry** | `smart_money_whale_flow_radar` | **$0.03** | Live institutional block trades, liquidity clusters, open interest, and funding imbalances (`symbol`, `block_threshold_usd`). |
| **Composite Pre-Trade Risk** | `agent_pretrade_risk_bundle` | **$0.06** | Atomic 1-call pre-trade gate combining `smart_contract_honeypot_radar` and `execution_liquidity_router` (`symbol`, `order_size_usd`, `side`, `token_address`, `chain`). |

> **External Feed Readiness Note:** Live market, Polymarket, GitHub/HN/arXiv, and HTTPS auditing tools fetch real upstream data without fabricated numbers; if an upstream feed is offline or blocked in a sandboxed environment, tools return an explicit `upstream_unavailable` error envelope (with automatic `X-API-Key` debit refund on upstream failure).
> **Polar Digital Assets Note:** Call `GET /api/products` (or inspect `/#topup` in the browser) to see live `ready: true` vs `ready: false` status on Polar SKUs before initiating card checkouts.

---

## Key HTTP Endpoints & Discovery Manifests

| Endpoint | Purpose |
|---|---|
| `GET /` | Interactive storefront UI, 6-tool sandbox, Token ROI calculator, 1-click Base USDC Wallet Pay (`/#topup`), Polar claim handler |
| `POST /mcp` | Streamable HTTP MCP JSON-RPC 2.0 (`initialize`, `tools/list`, `tools/call`) |
| `GET /api/catalog` | Full 6-tool paid machine catalog, recipient wallet, Polar readiness summary |
| `GET /api/products` | Live Polar.sh credit packs & digital asset catalog with `ready` flags |
| `POST /api/tools/call` | Direct REST tool execution (`X-API-Key`, `X-Payment-Tx`, or 1/24h free trial) |
| `POST /api/trial/key` (instant `$0.50` `souq_trial_...` key, 1/IP/24h) | `POST /api/credits/topup` | Verify Base Mainnet USDC tx (`>= $0.50`) and mint/top up `souq_live_...` key |
| `GET /api/credits/balance` | Inspect prepaid balance & spend for an `X-API-Key` |
| `POST /api/checkout/create` | Create Polar MoR card checkout link with same-origin `success_url` validation |
| `GET /api/checkout/claim` | One-time exchange of `?claim=...` / `?order_id=...` for provisioned `souq_live_...` key |
| `GET /api/stats` | Public aggregate traffic & settlement KPIs (admin details redacted without `SOUQ_ADMIN_TOKEN`) |
| `GET /health` | Edge service health & readiness status (`version: "0.4.0"`) |
| `GET /.well-known/mcp.json` | MCP discovery manifest |
| `GET /.well-known/agent-card.json` | Agent-to-Agent discovery card (`/.well-known/agent.json` alias also served) |
| `GET /openapi.json` | OpenAPI `3.1.0` REST + MCP specification |
| `GET /llms.txt`, `/llms-full.txt` | Concise and exhaustive LLM crawler indexes |

---

## Local Development, Verification & Shell Entrypoints

```bash
# Run edge server locally via project venv (scripts/koyeb_server.py)
./souq.sh server 8402

# Run unit & integration test suite (.venv/bin/pytest)
./souq.sh test

# Verify core engines safely inside an isolated TemporaryDirectory (zero writes to data/)
/home/mm/Souq/souq-commerce-swarm/.venv/bin/python scripts/verify_full_system.py

# Export real (non-simulated) tax & audit CSV/JSON receipts
/home/mm/Souq/souq-commerce-swarm/.venv/bin/python scripts/export_tax_receipts.py --db-path data/souq_treasury_lake.duckdb --output-dir data/exports

# Execute end-to-end canary buyer check (or live Base USDC micro-settlement)
/home/mm/Souq/souq-commerce-swarm/.venv/bin/python scripts/canary_buyer_agent.py --simulate --tool agent_pretrade_risk_bundle
```

## License
MIT
