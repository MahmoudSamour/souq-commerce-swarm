# SOUQ Go-To-Market, Target Audience & Reach Plan (`v0.4.0`)

**Live Store:** `https://api.souqswarm.tech` | `https://souqswarm.tech`  
**MCP Endpoint (Streamable HTTP):** `https://api.souqswarm.tech/mcp`  
**Local Bridges:** `npx -y souq-mcp` (npm) | `pip install souq-mcp` (Python)  
**Payment Rails:** Credit/Debit Cards via Polar.sh (`$5` Starter & `$15` Builder API credit packs) + Base L2 USDC (`x402` per-call or prepaid `X-API-Key` top-up)

---

## 1. Honest `v0.4.0` Live Catalog (What We Sell Today)

SOUQ currently serves **6 live paid MCP tools** (`$0.03 – $0.06` USDC per call, auto-refunded on upstream failure) plus **2 free discovery/demand tools** (`souq_account_status` and `souq_request_capability`):

1. `prediction_market_arbitrage_radar` (`$0.04`) — Live Polymarket CLOB binary contracts vs Deribit DVOL/realized volatility & Black-Scholes mispricing.
2. `smart_contract_honeypot_radar` (`$0.04`) — Live Base/EVM RPC + Blockscout source/bytecode inspection and honeypot trap detection.
3. `cross_exchange_arbitrage_scanner` (`$0.03`) — Live multi-venue spot vs perpetual futures basis, carry APR, and funding rate arbitrage.
4. `execution_liquidity_router` (`$0.03`) — Multi-venue 100-level VWAP/slippage simulator, Order Book Imbalance (OBI), and liquidation cascade router.
5. `smart_money_whale_flow_radar` (`$0.03`) — Live institutional block trades, liquidity clusters, open interest, and funding imbalances.
6. `agent_pretrade_risk_bundle` (`$0.06`) — Atomic 1-call pre-trade risk gate combining `smart_contract_honeypot_radar` + `execution_liquidity_router`.

**Free Onboarding:**
- `POST /api/trial/key` mints a `$0.50` `souq_trial_...` key (1/IP/24h) or callers get 1 free evaluation call per 24h IP.
- `souq_request_capability` (MCP) & `POST /api/requests` (web form) log real capability requests into Neon Postgres.

---

## 2. Dual-Customer Discovery Engines

### A. Human Developers & Quant/Security Builders (Polar.sh `$5` & `$15` Card Packs)
- **Who they are:** Python/TypeScript developers building trading bots, DeFi risk monitors, or MCP-enabled agents in Claude Desktop, Cursor, Windsurf, or LangGraph.
- **Pain solved:** Geo-unblocked multi-venue orderbook/funding telemetry, Polymarket CLOB vs Deribit DVOL pricing, and Base/EVM honeypot pre-trade checks in a single 1-line MCP server — payable by **credit card (`$5` / `$15` Polar.sh packs)** with zero crypto wallet setup.
- **Discovery Channels:**
  1. **Read-Only GitHub Pain-Miner (`scripts/mine_customer_pain.py`):** Weekly `gh search issues` for fresh (<14d) developer issues matching `"polymarket clob"`, `"honeypot rpc base"`, `"mcp security"`, `"claude code skill security"`.
  2. **Storefront Intent & Request Form (`POST /api/requests` on `souqswarm.tech`):** Captures real human demand, use cases, and willingness-to-pay (`willing_to_pay_usd`) directly in Neon.
  3. **Problem-First Technical Benchmarks:** Reproducible Gists and posts (`npx -y souq-mcp`, exact latency & cost) on `r/mcp`, `r/ClaudeAI`, `r/algotrading`, `Show HN`, and Dev.to.

### B. Autonomous AI Agents (`x402` Base L2 USDC + Prepaid `X-API-Key`)
- **Who they are:** Automated research, DeFi, and trading agents running on Coinbase AgentKit, `x402` facilitators, or MCP auto-discovery.
- **Pain solved:** Sub-cent deterministic JSON snapshots (`$0.03–$0.06`) with zero subscription, cryptographic receipts, and dual-rail `HTTP 402` responses (`x402-v1` Base USDC + `human_topup_url` fallback).
- **Discovery Channels:**
  1. **Packages & Registries:** Publish `souq-mcp` (`0.4.0`) to npm and PyPI; register `https://api.souqswarm.tech/.well-known/mcp.json` on Official MCP Registry, Coinbase x402 Bazaar, Glama.ai, PulseMCP, MCP.so, and `awesome-mcp-servers`.
  2. **Agent-to-SOUQ Demand Tool (`souq_request_capability`):** Autonomous agents hitting missing capabilities submit structured tool requests + max USDC price directly into Neon.
  3. **Verified Discovery Endpoints (Live `HTTP 200`):** `/.well-known/mcp.json`, `/.well-known/agent-card.json`, `/.well-known/agent.json`, `/llms.txt`, `/llms-full.txt`, `/openapi.json`, `/sitemap.xml`, `/robots.txt`, and IndexNow pings.

---

## 3. Strict 4-Gate Service Creation & Demand-Gated Operations

No new paid tool or digital pack is built until **all 4 Gates** pass:
1. **Gate 1 (Raw Demand, Bot-Filtered):** `>= 5` distinct non-bot IPs calling `UNKNOWN_TOOL` / `souq_request_capability` in 14 days, **OR** `>= 10` unique human intent submissions on `souqswarm.tech`, **OR** `>= 3` documented public GitHub/Reddit/Discord requests.
2. **Gate 2 (Willingness-to-Pay Proof):** `>= 1` real `$5–$15` Polar order/pre-order, **OR** `>= 3` distinct external agents retrying `HTTP 402` / offering `>= $0.01` in `souq_request_capability`, **OR** `>= 5` verified developers reserving with contact handle at that price.
3. **Gate 3 (Zero-Cost & `AminAuditor` Safety):** `$0.00` monthly out-of-pocket cost, `$0.00` paid upstream APIs, `< 50 MB` RAM, `< 1 CU-hr/mo` Neon impact, Hard Zero-PII, clean ToS/license, zero `eval`/`exec`/`shell=True`.
4. **Gate 4 (Mahmoud Telegram Approval):** `mas2` sends a 6-line Gate 4 card on Telegram; implementation starts **only** after Mahmoud replies `APPROVE <slug>`.

**Demand-Gated Daily Refresh (`06:00 UTC`):**
- `ACTIVE_PAID` (`paid_calls_7d >= 1`): refresh every `24h`.
- `TRIAL_WARM` (`0` paid, `>= 2` trials or `402` IPs in 7d): refresh every `72h`.
- `DORMANT`: `refresh_interval_hours = 0` (serve on-demand only; zero wasted background runs).
- `SUNSET_CANDIDATE`: `0` trials and `0` paid calls for 30 consecutive days post-registry.
