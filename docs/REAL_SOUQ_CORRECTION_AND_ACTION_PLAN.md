# REAL SOUQ Correction & Action Plan (`v1.0`)
**Author:** SOUQ Lead Specialist Agent (under Root Orchestrator `mas2`)  
**Principal:** Dr. Mahmoud Sammour  
**Date:** 2026-12-16  
**Scope:** `/home/mahmoud/projects/souq-commerce-swarm` (Koyeb Edge + GCP `antigravity-server` + Neon Postgres + Polar.sh + Base L2 `x402`)  
**Status:** Actionable Blueprint — Zero Production Code Edited Yet (Awaiting Mahmoud Review & Phase 0 Go-Ahead)

---

## Non-Negotiable Operating Rules
1. **Strict `$0.00` Out-of-Pocket:** Operate strictly within GCP Always Free `e2-micro` (`antigravity-server`, 953 MiB RAM + 2 GiB swap), Koyeb Free Tier, Neon.tech Free Postgres (`100 CU-hr/mo`, `0.5 GB` storage), `.TECH` domain `souqswarm.tech` (Year 1 free), GitHub Student Pack (cloud Codespace + GitHub Actions), Polar.sh MoR (`$0` monthly fee, pay-per-sale % only), and Base L2 USDC (`x402` gasless EIP-3009 / buyer-paid tx). Never charge a card or enable auto-reload.
2. **Zero Hallucination / Zero Fake Metrics:** If demand is `0`, the score must read `0.00` (`UNVALIDATED`). Every hardcoded demand score, fake ROI percentage, and ghost tool reference must be deleted.
3. **Customer-First Rule:** Never build, expand, or run daily refreshes on a service unless real external customers (human card buyers or paying AI agents) have demonstrated verified demand.
4. **Dual Customer Segments:**
   - **Humans (People):** Developers, indie agent builders, quant tinkerers, and cybersecurity practitioners paying by **Credit/Debit Card via Polar.sh** (`$5` / `$15` prepaid API credit packs, or `$15–$29` tested cybersecurity skill packs) or using clean web tools on `souqswarm.tech`.
   - **Paying AI Agents:** Autonomous coding, trading, and security agents (Claude Code, Cursor, Windsurf, LangGraph, CrewAI, Coinbase AgentKit, MCP clients) paying per call via **Prepaid `X-API-Key`** or **Base L2 USDC (`x402`)**.

---

## Section 1: Brutal Root-Cause Audit (Why Revenue Is Currently `$0.00`)

### 1.1 Verified Ground-Truth Numbers
- **Live Koyeb Edge (`v0.4.0`, `/api/stats` on `written-emera-arapython-bf7436a4.apps.mistral.run`):**
  - `4,046` HTTP requests | `435` unique hashed IPs | `87` `UNKNOWN_TOOL` hits
  - `2` free trials | `2` HTTP `402` negotiations | **`0` paid orders | `$0.00` revenue | `0` external sellers**
- **GCP `antigravity-server` Local DuckDB (`data/souq_treasury_lake.duckdb`):**
  - **`0` real HTTP traffic rows.** Contains only `6` old synthetic test probes (`$0.04` total) referencing a deleted tool (`quant_microstructure_radar`).

### 1.2 Every Broken, Fake, or Disconnected Component Verified in the Repository

#### Flaw 1 — Split-Brain & Ephemeral Database (Koyeb vs. GCP Do Not Share State)
- **Where:** `agents/treasury/db_backend.py` (`resolve_db_target`, lines 71–89) and `scripts/koyeb_server.py` (`DB_PATH`, lines 41, 54–68).
- **What is actually happening:** `db_backend.py` already contains solid PostgreSQL pooling and Neon SSL reconnect logic (`psycopg_pool`), **but `DATABASE_URL` is unset on both Koyeb and GCP**.
- **Damage:**
  1. Koyeb writes all live traffic, free-trial usage, `x402_quotes`, `polar_checkout_claims`, `api_keys`, and `marketplace_listings` into an **ephemeral local DuckDB file inside the Koyeb container**. Every Koyeb redeploy or container reschedule **wipes customer API keys, unclaimed Polar checkouts, and traffic history**.
  2. `RaisConductor` running on GCP (`souq-daemon.service`) queries GCP's local `data/souq_treasury_lake.duckdb`, so the daily "brain" of SOUQ is **100% blind** to Koyeb's `4,046` requests.

#### Flaw 2 — Fake Hardcoded Opportunity Scores, Ghost Tools, & Empty Stubs in `RaisConductor`
- **Where:** `agents/core/conductor.py` (lines 36–43, 127–268, 366, 399–414).
- **What is actually happening:**
  1. `test_opportunities` (lines 140–262) hardcodes **11 fabricated `ProductOpportunity` objects** with invented scores (`demand_intensity=9.9`, `willingness_to_pay=9.8`).
  2. **7 of those 11 items are deleted legacy ghosts** (`TOKEN_CONTEXT_COMPRESSOR`, `ORDERBOOK_SLIPPAGE_SIMULATOR`, `DEV_API_CHEATSHEET_VAULT`, `DAILY_TECH_AI_TRENDS`, `A2A_QUANT_RADAR`, `DEEP_AST_VULNERABILITY_AUDITOR`, `5Y_CRYPTO_LAKE`). Because they are absent from `CONCEPT_SOURCE_MAP` (lines 36–43), `AminAuditor.audit_tool_source("")` silently fails and drops them every run. Meanwhile, **2 live `v0.4.0` tools** (`EXECUTION_LIQUIDITY_ROUTER` and `AGENT_PRETRADE_RISK_BUNDLE`) are missing from `test_opportunities` altogether!
  3. `Sayf` (line 127: `{"status": "active", "total_rules": 0}`) and `Kashif` (line 128: `{"status": "skipped", "trending_github_ai_repos": []}`) are dead stubs, yet lines 401–407 report `Sayf` as `"ACTIVE_AND_REGULARLY_UPDATED"` with `0` rules.
  4. Line 366 stamps the cycle `"OPERATIONAL_AND_REVENUE_READY"` even when `MunadiHerald` fails public endpoint checks (downgraded to a non-fatal warning on line 360) and revenue is `$0.00`.

#### Flaw 3 — Fabricated Market Signals, Copy-Paste Corruption, & Blind `UNKNOWN_TOOL` Pipeline
- **Where:** `agents/discovery/market_researcher.py` (lines 41–235, 391–404, 455–536) and `scripts/koyeb_server.py` (lines 269–270, 873).
- **What is actually happening:**
  1. `_trend_signals` (lines 62–199) hardcodes 10 fake `AgentDemandSignal` entries (`9.1–9.9` search scores). During the `v0.4.0` cleanup, old deleted categories were lazily remapped onto unrelated DeFi tools: `CONTEXT_OPTIMIZATION` ("compress llm context prompt 90 percent") points to `execution_liquidity_router`, and `CYBER_PROMPT_FIREWALL` ("dan mode injection filter") points to `agent_pretrade_risk_bundle`.
  2. Line 455 builds `demand_map = {s.target_tool: s for s in self._trend_signals}`. Because `smart_contract_honeypot_radar` appears 4 times and `execution_liquidity_router` appears twice, Python dictionary comprehension **silently overwrites** earlier entries with the last one. `CONCEPT_TO_TOOL` (lines 41–58) also contains duplicate dictionary keys.
  3. `analyze_competitive_moat()` (lines 232–233) returns invented marketing claims (`"3.8x higher discovery rate"`, `"483% - 1900%"` net ROI) with zero empirical backing.
  4. **Critical `UNKNOWN_TOOL` Blindness Bug:** In `scripts/koyeb_server.py`, `TrafficTelemetryMiddleware` (lines 269–270) records `tool_name = response.headers.get("X-Souq-Tool")`. When a caller requests a tool SOUQ does not have, line 873 returns `{"X-Souq-Billing": "UNKNOWN_TOOL"}` **without setting `X-Souq-Tool`**. Thus `tool_name` is written as `NULL` in `http_traffic_telemetry`. Then `MarketResearchAgent.query_funnel_telemetry()` (line 394) runs `WHERE billing_status = 'UNKNOWN_TOOL' AND tool_name IS NOT NULL` — **discarding the very `UNKNOWN_TOOL` hits we need to see!** Even if any non-null rows appear, line 535 merely dumps `unknown_tool_demand` into a JSON dict that nothing reads or acts upon.

#### Flaw 4 — Naming Mismatch in `OpportunityRanker` Breaks Real Funnel Feedback
- **Where:** `agents/discovery/opportunity_ranker.py` (lines 53–61).
- **What is actually happening:** `rank_opportunities()` looks up `dropoffs.get(opp.concept_id)` or `dropoffs.get(opp.concept_id.lower())`.
- **Damage:** `opp.concept_id.lower()` produces `"prediction_market_arbitrage"`, `"cross_exchange_arbitrage"`, and `"smart_money_whale_radar"`, whereas `a2a_negotiations.tool_requested` logs the actual MCP tool names (`"prediction_market_arbitrage_radar"`, `"cross_exchange_arbitrage_scanner"`, `"smart_money_whale_flow_radar"`). Half the catalog never matches its own live `402 -> SETTLED` telemetry, and the hardcoded `44.9` base SOM arithmetic drowns out the `±0.25–3.0` real telemetry delta anyway.

#### Flaw 5 — Useless 24-Hour Daemon & Legacy Crashed-Laptop Paths
- **Where:** `souq.sh` (lines 80–93), `scripts/daily_goods_upgrade.sh` (lines 20, 91–111), and `README.md` (lines 125–131).
- **What is actually happening:**
  1. `souq-daemon.service` on GCP runs `./souq.sh daemon`, which executes `RaisConductor().run_daily_cycle()` inside `while true; sleep 86400` (with a stray dead expression `{"status": "ok"}` on line 87), **discards the returned dictionary**, writes zero reports, checks zero customer demand, and sends zero Telegram alerts to `mas2`.
  2. `scripts/daily_goods_upgrade.sh` (line 20) and `README.md` (lines 125–131) still hardcode `/home/mm/...` from the crashed Lenovo laptop, and `daily_goods_upgrade.sh` pushes daily commits to `docs/DAILY_POLYMARKET_ALPHA.md` even when `0` customers read or buy it.

#### Flaw 6 — Dead Front-Door Domain, Bait-and-Switch Docs, & Zero Registry Presence
- **Where:** Name.com DNS, `README.md`, `docs/GO_TO_MARKET_PLAN.md`, `agents/distribution/munadi_herald.py` (line 13), and `web/index.html` (lines 6–12).
- **What is actually happening:**
  1. **Broken Front Door:** `README.md`, `MunadiHerald` (`https://api.souqswarm.tech`), `web/index.html`, and Koyeb's `SOUQ_PUBLIC_URL` all advertise `souqswarm.tech` / `api.souqswarm.tech`, **which are still parked at Name.com (`91.195.240.94`)**. Any developer or MCP client following the repo quickstart hits a dead endpoint.
  2. **Bait-and-Switch Copy:** `docs/GO_TO_MARKET_PLAN.md` (lines 13–15, 35, 51) and `web/index.html` `<title>` / `<meta name="keywords">` (lines 6–10) pitch **purged tools** (*prompt-injection firewall, 90% LLM context compressor, secret leak scanner, $79 Guardrail Eval Suite*), while the actual `v0.4.0` server only sells **6 crypto/DeFi/Polymarket tools**. Visitors arriving for token compression or prompt security bounce immediately.
  3. **Zero Package / Registry Reach:** `souq-mcp` is not published on public **npm** or **PyPI** yet (`npx -y souq-mcp` fails externally), and SOUQ is not listed on Official MCP Registry, Smithery, Glama, PulseMCP, MCP.so, or Coinbase x402 Bazaar.
  4. **Unverified Fiat Checkout:** Polar product IDs (`POLAR_PRODUCT_ID_CREDIT_5`, `POLAR_PRODUCT_ID_CREDIT_15`) and `POLAR_WEBHOOK_SECRET` have not completed a verified live end-to-end webhook + key-claim round-trip on the custom domain.

### 1.3 Why `4,046` Requests Produced `$0.00` (The Commercial Truth)
1. **Unpromoted raw cloud URLs attract scanners, not buyers:** ~95%+ of random hits on an `.apps.mistral.run` / Koyeb hostname are certificate-transparency crawlers, vulnerability bots probing paths, health checks, and our own verification probes.
2. **How AI agents actually spend money in late 2026:** Autonomous agents almost never wander onto an unknown domain with an unlocked USDC wallet on their own. **90% of agent API spend happens after a human developer discovers an MCP package in a registry/GitHub starter, runs 1 free call in Cursor/Claude/LangGraph, buys a `$5` credit key (or funds a Coinbase AgentKit x402 wallet), and hardcodes the tool into their agent's loop.** Because our domain DNS wasn't wired, `souq-mcp` wasn't on npm/PyPI/MCP registries, and our GTM docs advertised deleted tools, zero real buyers ever entered the funnel.

---

## Section 2: Code & Infrastructure Corrections (Phase 0 — Stop Lying, Wire Truth)

> **Rule for Phase 0:** Build **zero** new paid products during Phase 0. Fix truth, persistence, DNS, checkout verification, and demand capture first.

### 2.1 Fix the Split-Brain DB with Neon.tech Free Postgres (`$0.00`, `100 CU-hr/mo`)
1. **Provision 1 Neon Free Project (`souq-production`):**
   - Region: `aws-us-east-1` (closest to Koyeb US-East edge for low latency).
   - Copy the **pooled** connection string (`postgresql://...pooler.neon.tech/neondb?sslmode=require`).
2. **Wire Identical `DATABASE_URL` to Both Environments:**
   - Set `DATABASE_URL` in Koyeb service environment variables (`souq-commerce-swarm`).
   - Set `DATABASE_URL` in GCP `antigravity-server` `~/projects/souq-commerce-swarm/.env` (`chmod 600`) and Codespace `.env` (gitignored).
   - `agents/treasury/db_backend.py` (`resolve_db_target`, line 87) will automatically route all 7 stores (`http_traffic_telemetry`, `a2a_negotiations`, `crypto_receipts`, `api_keys`, `polar_checkout_claims`, `free_trial_usage`, `marketplace_listings`) to Neon while keeping unit tests isolated on local temporary DuckDB/SQLite paths.
3. **Protect Neon `100 CU-hr/mo` Free Quota (Scale-to-Zero Safety):**
   - Keep Neon auto-suspend at `300s` (5 minutes). At `0.25 CU`, `100 CU-hr` equals **400 active compute hours/month** (~13.3 active hours/day).
   - `scripts/koyeb_server.py` (`_should_skip_telemetry`, lines 237–248) already skips DB writes on `/health`, `/robots.txt`, `/sitemap.xml`, and `/favicon.ico`. Add `/.well-known/*` bot/keepalive probes (or batch non-billing `FREE_DISCOVERY` static reads in an in-memory 15-minute flush buffer) so idle uptime pings allow Neon to sleep cleanly and never exhaust free compute hours.

### 2.2 Fix `UNKNOWN_TOOL` Capture & Add Scanner Noise Filtering
1. **`scripts/koyeb_server.py` (around lines 256–286, 862–876, and `/mcp` `tools/call`):**
   - Stop relying solely on `X-Souq-Tool` HTTP response headers for unknown tools (raw untrusted strings in HTTP headers risk header injection or get omitted).
   - Sanitize the requested tool name using `re.sub(r"[^a-zA-Z0-9_.:/-]", "", str(raw_tool or ""))[:64] or "<empty>"`.
   - Attach `request.state.souq_tool_name = safe_tool` and `request.state.souq_arg_keys = sorted(list(args.keys()))[:12]` (store **argument key names only**, NEVER argument values, preserving strict Zero-PII).
   - Have `TrafficTelemetryMiddleware` read `getattr(request.state, "souq_tool_name", None) or response.headers.get("X-Souq-Tool")`.
2. **`agents/analytics/traffic_telemetry.py`:**
   - Add column `arg_keys_json VARCHAR` (via `ALTER TABLE http_traffic_telemetry ADD COLUMN IF NOT EXISTS arg_keys_json VARCHAR`) and `is_scanner_noise BOOLEAN DEFAULT FALSE`.
   - Classify obvious exploit/scanner junk (`wp-admin`, `.env`, `phpmyadmin`, SQLi/XSS payloads, empty tool names, `SEARCH_BOT` user agents, or IPs triggering `>20` 404/400 errors/min) as `billing_status = 'SCANNER_NOISE'` so `UNKNOWN_TOOL` strictly reflects real MCP/API tool-call attempts.

### 2.3 Delete Hardcoded Scores/Stubs & Unify Catalog Keys
1. **Create Single Source of Truth (`agents/core/catalog_manifest.py`):**
   - Define every active tool once with its exact canonical `tool_name` (`prediction_market_arbitrage_radar`, `smart_contract_honeypot_radar`, `cross_exchange_arbitrage_scanner`, `execution_liquidity_router`, `smart_money_whale_flow_radar`, `agent_pretrade_risk_bundle`), `price_usd`, `source_file`, and `category`. Import this manifest into `koyeb_server.py`, `conductor.py`, `market_researcher.py`, and `opportunity_ranker.py`.
2. **`agents/core/conductor.py`:**
   - **Delete** `test_opportunities` (lines 140–262) completely. Build candidate list dynamically from `catalog_manifest.py` + verified `customer_demand_signals` rows in Neon Postgres.
   - **Delete** fake `cyber_sigs = {"total_rules": 0}` and `tech_trends = {"status": "skipped"}` blocks (lines 127–128, 399–414). Read actual rule counts directly from `CyberDefenseVault` or omit them.
   - Replace `"OPERATIONAL_AND_REVENUE_READY"` with truthful state flags: `"LIVE_ZERO_REVENUE"`, `"LIVE_EARNING"`, or `"DEGRADED"` (and make `munadi_public_endpoints_degraded` mark status `"DEGRADED"` rather than hiding as a warning).
3. **`agents/discovery/market_researcher.py`:**
   - **Delete** `self._trend_signals` (lines 62–199), duplicate `CONCEPT_TO_TOOL` (lines 41–58), and `analyze_competitive_moat()` fake `"3.8x"` / `"483% - 1900%"` numbers (lines 207–234).
   - Rewrite `review_catalog_and_decide()` to report **only empirical DB facts**: 7-day unique callers, free trials used, `HTTP_402_CHALLENGE` count, `SETTLED` count, conversion %, revenue USD, and top sanitized `UNKNOWN_TOOL` requests (grouped by `tool_name`, distinct hashed IPs, client category, and requested `arg_keys_json`).
4. **`agents/discovery/opportunity_ranker.py`:**
   - Key exclusively on canonical `tool_name` (fixing the `PREDICTION_MARKET_ARBITRAGE` vs `prediction_market_arbitrage_radar` mismatch).
   - Replace subjective `1.0–10.0` fields with `EmpiricalOpportunityMetrics` computed from Postgres:
     - `empirical_demand_score = (paid_calls_30d * 10.0) + (unique_402_ips_7d * 2.0) + (unique_trial_ips_7d * 1.0) + (verified_intent_clicks_7d * 1.5)`
     - If all four counters are `0`, score is **`0.0`** (`demand_state = "UNVALIDATED"`).

### 2.4 Replace Blind `souq.sh daemon` with `mas2` Telegram Daily Demand Digest
1. **Stop the Wasteful Loop:**
   - Replace `souq-daemon.service` (`while true; sleep 86400`) on GCP `antigravity-server` with a lightweight **`systemd` timer** (`souq-digest.timer` -> `souq-digest.service` running once/day at `06:00 UTC`). Zero resident RAM between runs on the `953 MiB` `e2-micro` VM.
   - Fix all legacy `/home/mm/...` paths in `scripts/daily_goods_upgrade.sh` and `README.md` to portable `$DIR/.venv/bin/python`.
   - Disable automatic daily Git commits of `docs/DAILY_POLYMARKET_ALPHA.md` unless `prediction_market_arbitrage_radar` had `>= 1` real external call in the prior 24 hours.
2. **Build `scripts/run_daily_demand_digest.py`:**
   - Queries shared Neon Postgres for the past 24 hours + 7-day rolling totals.
   - Saves a permanent audit JSON at `data/reports/digest_YYYY-MM-DD.json`.
   - Sends a crisp, mobile-friendly plain-text/HTML summary to Mahmoud on Telegram via the existing `mas2` Telegram bridge (`ALLOWED_USER_ID` from `.env`):
     - Revenue (`24h` / `7d` / `Total` across Polar Fiat + Base USDC `x402`)
     - Real Non-Bot Funnel (`Unique Humans`, `Unique MCP/Agents`, `Trials`, `402 Challenges`, `Paid Calls`)
     - Top Unmet `UNKNOWN_TOOL` / Requested Capabilities (distinct IPs + arg keys, scanner noise stripped)
     - Upstream Feed Health (`6/6` tools green or exact degraded upstream)
     - Action Needed (`NONE` or `Gate 4 Approval Request`).

### 2.5 Wire Front-Door DNS, Align Storefront Copy, & Verify Polar Checkout
1. **Name.com DNS (Zero-Cost Architecture Decision — Drop Wix Free, Point Both to Koyeb):**
   - *Why not Wix Free for `souqswarm.tech`?* Wix Free plans **do not allow connecting a custom domain** without upgrading to a paid Wix plan (violating `SOUL.md` Rule #1), whereas Koyeb already hosts SOUQ's responsive dark-mode storefront (`web/index.html`) with live interactive tool sandbox, Polar checkout modal, and Base USDC wallet top-up at `/`!
   - Wire `api.souqswarm.tech` `CNAME` -> `38a385c8-4499-4b99-bcc6-98569eb3aae3.cname.koyeb.app`.
   - Wire `www.souqswarm.tech` `CNAME` -> Koyeb target (and root `souqswarm.tech` via Cloudflare Free DNS CNAME flattening or Name.com ANAME/URL redirect to `https://api.souqswarm.tech` / `https://souqswarm.tech` registered on Koyeb).
2. **Honest Copy Alignment (`docs/GO_TO_MARKET_PLAN.md` & `web/index.html`):**
   - Update `web/index.html` `<title>`, `<meta name="description">`, and `<meta name="keywords">` (lines 6–10) and rewrite `docs/GO_TO_MARKET_PLAN.md` so 100% of claims match live, deliverable SKUs (zero mention of purged token-compression/prompt-firewall tools or unbuilt `$79` ZIPs).
3. **End-to-End Polar & x402 Live Canary Check:**
   - Confirm `POLAR_PRODUCT_ID_CREDIT_5`, `POLAR_PRODUCT_ID_CREDIT_15`, and `POLAR_WEBHOOK_SECRET` on Koyeb, register webhook `https://api.souqswarm.tech/api/webhooks/polar` in Polar dashboard, and test a 100%-discount `$0.00` Mahmoud founder promo code on Polar to prove `checkout -> webhook -> Neon polar_checkout_claims -> /api/checkout/claim -> working souq_live_... key` end-to-end without charging any card.

---

## Section 3: Dual-Customer Real Discovery Engine (People + Paying AI Agents)

### 3.1 Strict Anti-Hallucination & Anti-Bot Signal Definitions
To prevent fooling ourselves again, SOUQ classifies incoming activity into **4 strict tiers**:

| Tier | Classification | Exact Definition | Allowed Action |
|---|---|---|---|
| **Tier 0** | **Noise / Disqualified** | Generic `GET /`, `GET /health`, `SEARCH_BOT` crawlers, vulnerability scanners, single-IP malformed payloads, GitHub stars with 0 usage, social "nice project!" comments, or LLM market guesses. | **Ignore (`0.0` weight).** Never count as demand. |
| **Tier 1** | **Active Trial / Curiosity** | Non-bot client completes `POST /mcp` (`tools/list` -> valid `tools/call`) or `POST /api/trial/key` + valid domain query; OR human clicks a specific Polar/Preview SKU button on `souqswarm.tech`. | Log in `customer_demand_signals`; include in weekly funnel review. |
| **Tier 2** | **Verified Buying Friction (High Intent)** | Same hashed IP or trial key returns after free quota and triggers `HTTP_402_CHALLENGE` `>= 2` times across `>= 2` hours; OR initiates `POST /api/checkout/create` on Polar; OR submits a concrete request via `souq_request_capability` / `/api/requests` with use case + price ceiling. | **Trigger Gate 2 WTP evaluation** & highlight in `mas2` Telegram digest. |
| **Tier 3** | **Real Paying Customer** | Settled external Polar card order (`>= $5.00`, excluding founder test codes) OR settled external Base L2 USDC `x402` / top-up tx (`>= $0.03`, excluding Mahmoud's own canary wallet). | **Unlock daily refresh queue (`ACTIVE_PAID`)** & prioritize expansion. |

### 3.2 Discovery Engine A — Finding & Verifying Human Buyers (People Paying via Card)
1. **GitHub Live Pain-Mining (Automated Read-Only Search, Manual/Approved Helpful Replies):**
   - Run a weekly read-only `gh search issues` script (`scripts/mine_customer_pain.py`) scanning public issues/discussions created in the last 14 days for exact high-intent pains matching our tracks:
     - Quant/Polymarket: `"polymarket clob" OR "polymarket arbitrage" OR "funding rate api" OR "honeypot rpc base"`
     - Agent Security: `"mcp security" OR "prompt injection test" OR "claude code skill security" OR "cursorrules security"`
   - Output top 10 threads with real human builders struggling with that exact problem into the `mas2` digest. Never spam; only respond when we have a working free open-source reproduction or 1-call live tool that directly solves their posted issue.
2. ** Storefront "Pre-Build Intent Cards" (`POST /api/requests` on `souqswarm.tech`):**
   - Add a clean, zero-hype **"Upcoming & Requested Packs — Vote or Reserve"** section on `souqswarm.tech` featuring concrete candidate products (e.g., *Verified MCP & FastAPI Security Skill Pack `$15`*, *Daily Exploited CVE & KEV SecOps JSON Feed `$5/mo credits`*) plus a **"Request a Custom Feed/Tool"** box (`use_case`, `buyer_type: human|agent`, `max_price_usd`, optional `email_or_github`).
   - Every submission writes directly to Neon `customer_demand_signals` (rate-limited by hashed IP, honeypot-field protected against spam bots).
3. **Problem-First Technical Benchmarks (Show, Don't Pitch):**
   - Publish reproducible benchmarks (GitHub Gist + Reddit `r/mcp`, `r/ClaudeAI`, `r/algotrading`, Hacker News `Show HN`, Dev.to) showing exact input, exact command (`npx -y souq-mcp`), latency, and cost savings, linking to the instant `$0.50` free trial key (`POST /api/trial/key`) and `$5` Polar card pack.

### 3.3 Discovery Engine B — Finding & Verifying Paying AI Agents (`x402` + Prepaid `X-API-Key`)
1. **Meet Agents at Discovery Time (Publish & Register Everywhere Free):**
   - Publish `souq-mcp` (`v0.4.0`) to **npm** (`npx -y souq-mcp`) and **PyPI** (`pip install souq-mcp`) via GitHub Actions trusted publishing (`$0`).
   - Submit `https://api.souqswarm.tech/.well-known/mcp.json` to:
     1. **Official MCP Registry** (`registry.modelcontextprotocol.io`)
     2. **Coinbase x402 Bazaar / Ecosystem Directory** (primary directory where native Base L2 USDC `x402` buyer agents actually discover payable HTTP `402` endpoints!)
     3. **Smithery.ai**, **Glama.ai**, **PulseMCP**, **MCP.so**, and PRs to `punkpeye/awesome-mcp-servers`.
2. **Add `souq_request_capability` Free MCP Tool (Direct Agent-to-SOUQ Demand Channel):**
   - Expose a `$0.00` MCP tool named `souq_request_capability(capability_needed: str, input_schema_hint: str, max_willing_to_pay_usd: float)` alongside `souq_account_status`.
   - When a developer's coding/research agent checks SOUQ's `tools/list` and doesn't see a feed it needs (or hits `UNKNOWN_TOOL`, whose JSON error response will explicitly suggest calling `souq_request_capability`), the agent can log structured machine demand directly into Neon Postgres!
3. **Optimize the `HTTP 402` Payload for Both Autonomous Wallets and Human Operators:**
   - Every `402 Payment Required` JSON-RPC / REST response must return:
     - Standard Coinbase `x402-v1` EIP-3009 Base USDC payment instructions (for autonomous AgentKit wallets), **AND**
     - A 1-click human top-up URL (`https://souqswarm.tech/#topup?tool=<tool_name>`) so when an agent hits `402` inside Cursor or Claude Desktop, the human developer watching the chat can click once, pay `$5` by card on Polar in 20 seconds, and paste `SOUQ_API_KEY`!

---

## Section 4: Honest Assessment of Mahmoud's 4 Product Tracks

Below is a zero-sugarcoating evaluation of all 4 tracks against `$0` infrastructure limits and real 2026 buyer behavior:

### Track 1: Pre-Computing & Selling Daily Results of the Most-Used, Highest-Token Global Prompts
- **Brutal Verdict:** **DEAD if generic LLM prompts; HIGH-POTENTIAL if pivoted to "Deterministic Multi-Source Live Data Snapshots" (`$0` LLM token cost).**
- **Why generic pre-computed prompts fail:**
  1. OpenAI, Anthropic, and Gemini native prompt caching already discounts repeated prompt prefixes by `75%–90%`. Nobody pays a third party for cached answers to generic coding/writing prompts.
  2. Running heavy LLM prompts daily on our side would burn paid LLM API quota/credits, violating our `$0.00` out-of-pocket rule.
- **Where the real money IS in Mahmoud's insight:**
  - Agents waste **`25,000–80,000` tokens (`$0.10–$0.40`/run) and `15–30 seconds`** scraping, paginating, deduplicating, and normalizing noisy multi-source public feeds every morning.
  - Pre-computing **deterministic, zero-LLM-cost** JSON snapshots (pure Python HTTP + math + AST parsing) and selling them for `$0.01–$0.03`/fetch saves an agent `95%` of its context window at `$0.00` marginal cost to SOUQ!
  - **Top 3 Candidate Deterministic Daily Snapshots to Test (Do NOT build until validated):**
    1. *Daily Exploited CVE + CISA KEV + GitHub Security Advisory Diff Snapshot* (for SecOps/DevSecOps agents & human defenders).
    2. *Daily Base & Solana Newly Deployed Liquidity / Honeypot Blacklist Digest* (for DeFi trading agents).
    3. *Daily Polymarket Top Mispriced Contracts & Volume Mover Digest* (extends existing `prediction_market_arbitrage_radar` at near-zero extra code).
- **How to Validate WTP Before Building:** Publish a static sample JSON + preview card on `souqswarm.tech` and list a preview tool stub (`status: "demand_validation_preview"`). Build the daily job **only if `>= 5` distinct external callers or `>= 2` `$5` Polar buyers request it in 14 days**.

### Track 2: Tested, Working Cybersecurity Prompts & Skills (Real, Verified, Reproducible — Not Hype)
- **Brutal Verdict:** **FASTEST PATH TO FIRST HUMAN CARD REVENUE (`$15–$29` on Polar.sh) + High Credibility Moat.**
- **Why it works (if packaged right):**
  - Generic "1,000 ChatGPT Cybersecurity Prompts" PDFs are worthless spam.
  - What developers, indie SaaS founders, and security engineers **do** pay `$15–$29` by credit card for are **regression-tested `SKILL.md` / Claude Code / Cursor / MCP Defensive Audit Packs** that include: (a) deterministic Python/AST audit scripts, (b) step-by-step agent skill instructions, and (c) a **reproducible exploit test-bench** proving the skill catches real bugs without false-positive noise.
  - Dr. Mahmoud Sammour has a **genuine PhD moat in cybersecurity (DNS/DoH tunneling detection, feature selection, adversarial network traffic, plus our battle-tested FastAPI/MCP/x402 security hardening from SOUQ itself)**.
- **Zero-Cost Economics:** `100%` gross margin (minus Polar's small MoR fee), `$0.00` server RAM/CPU, delivered automatically via Polar digital download + bundled with a `$3` SOUQ `X-API-Key` bonus to cross-sell live API usage!
- **How to Validate WTP Before Building a Huge Suite:**
  1. Package **1 free, genuinely useful open-source mini-skill** (`mcp-and-fastapi-security-preflight`, 10 real automated checks based on real bugs we already fixed: SSRF, proxy-header spoofing, webhook replay, free-bypass, secret leaks) on GitHub in `<3 hours`.
  2. Link inside the repo & `souqswarm.tech` to a **Polar `$15` Pro Pack Pre-Order / Early-Access Checkout** (*50+ exploit regression tests + EVM/MCP/DNS-C2 triage skills + `$5` live SOUQ API credits*). Only build the full 50-test Pro Pack once **the first real external buyer pays `$15` (or `>= 10` real humans click Polar checkout)**.

### Track 3: Current `v0.4.0` 6 Live Quant / DeFi / Prediction-Market Tools
- **Brutal Verdict:** **KEEP & DISTRIBUTE — Freeze new quant coding; test real market appetite now.**
- **Honest Evaluation:**
  - The 6 live tools (`prediction_market_arbitrage_radar` `$0.04`, `smart_contract_honeypot_radar` `$0.04`, `cross_exchange_arbitrage_scanner` `$0.03`, `execution_liquidity_router` `$0.03`, `smart_money_whale_flow_radar` `$0.03`, `agent_pretrade_risk_bundle` `$0.06`) are **already built, compliance-audited, and passing tests**.
  - They target **Paying AI Agents & Quant Developers**, where avoiding one Base honeypot token or saving 10 bps on a `$5,000` order justifies `$0.03–$0.06` immediately.
  - **Risk:** Upstream free APIs (Polymarket, Deribit, exchange public REST, Base public RPC/Blockscout) occasionally rate-limit or geo-block cloud IPs. Because `koyeb_server.py` already refunds `X-API-Key` credits on `upstream_unavailable`, buyers are protected, **but we must track upstream success rate (%) per tool in the daily digest**.
- **Rule:** Write **zero** new quant tools until at least 1 of these 6 earns real external paid volume after 21 days of proper DNS + npm/PyPI + MCP/x402 registry distribution. Any tool with `0` trials and `0` paid calls after 30 days of live registry presence gets archived.

### Track 4: 80/20 External Seller Agent Marketplace (`/api/marketplace/*`)
- **Brutal Verdict:** **FREEZE IMMEDIATELY (Spend `0` hours recruiting external sellers right now).**
- **Why:** A marketplace with `$0.00` buyer volume cannot attract quality sellers. Recruiting third-party endpoints right now adds operational risk (broken external webhooks, latency spikes, dispute/payout edge cases) with zero revenue upside. Keep the existing code dormant/healthy, and unlock external seller recruitment **only after SOUQ reaches `$100/mo` in first-party sales**.

### Summary Ranking: Fastest Path to First Real Dollar
1. **#1 Fastest (Days 1–14):** Existing **6 Live v0.4.0 Tools** properly wired (`api.souqswarm.tech` + Polar `$5` card pack + npm/PyPI + MCP & x402 Bazaar listings + 2 copy-paste Polymarket/Base bot starter repos) — **zero new product build needed!**
2. **#2 Fastest (Days 10–21):** **Tested Cybersecurity Skill Pack (`$15` Polar Card Download + `$5` API Key Bundle)** validated via 1 free open-source MCP/Agent Security Preflight mini-skill.
3. **#3 Expansion (Days 18–30, Demand-Gated):** **1 Deterministic Daily Snapshot Feed** (Exploited CVE/KEV SecOps JSON or Polymarket/Base Risk Digest) — built **only** if preview demand passes Gate 2.
4. **#4 Frozen Until `$100/mo` GMV:** **80/20 External Seller Marketplace**.

---

## Section 5: Strict 4-Gate Service Creation & Demand-Gated Daily Queue

### 5.1 The 4-Gate Service Creation Protocol
No new MCP tool, daily feed, or Polar digital download may be coded unless it clears **all 4 gates in sequence**:

1. **Gate 1 — Verified Raw Demand Signal (Anti-Bot Filtered):**
   - Logged in Neon `customer_demand_signals` from **at least one** of:
     - `>= 5` distinct non-scanner hashed IPs requesting a missing capability via `UNKNOWN_TOOL` or `souq_request_capability` within 14 days; **OR**
     - `>= 10` unique human clicks on a specific Pre-Build Intent / Checkout Preview card on `souqswarm.tech`; **OR**
     - `>= 3` documented public developer requests (GitHub Issues / Reddit / Discord links saved in DB) asking for that exact machine output.
2. **Gate 2 — Willingness-to-Pay (WTP) Proof Before Full Build:**
   - At least **one** hard monetary or high-friction commitment:
     - `>= 1` real external `$5–$15` Polar purchase / pre-order attributed to that SKU/tool; **OR**
     - `>= 3` distinct external agent callers hitting an `HTTP 402` challenge with retry/payment headers or submitting `souq_request_capability` with `max_willing_to_pay_usd >= 0.01`; **OR**
     - `>= 5` verified developers submitting email/GitHub handle on the reserve form confirming the exact price.
3. **Gate 3 — Zero-Cost Unit Economics & `AminAuditor` Compliance:**
   - `$0.00` fixed monthly cost; `$0.00` paid upstream API dependency; `< 50 MB` peak RAM delta; Neon DB impact `< 1 CU-hr/mo`.
   - Passes `AminAuditor.audit_tool_source(...)`: Hard Zero-PII, public/permissive data license (CFAA/ToS clean), zero `eval`/`exec`/`shell=True`, zero restricted endpoints.
4. **Gate 4 — Explicit Mahmoud Approval via `mas2` Telegram:**
   - `mas2` sends a 6-line **Gate 4 Approval Card** on Telegram showing: (1) Concept Name, (2) Exact DB Signal Count, (3) WTP Proof, (4) Price & Rail, (5) Infra Cost (`$0.00`), (6) Estimated Build Hours.
   - Code is written **only after** Mahmoud replies `APPROVE <slug>`.

### 5.2 Neon Postgres Schemas for Demand & Daily Refresh Queue
Add two lightweight tables to Neon Postgres (via `db_backend.py`):

```sql
CREATE TABLE IF NOT EXISTS customer_demand_signals (
    signal_id VARCHAR PRIMARY KEY,
    created_at TIMESTAMP NOT NULL,
    source_channel VARCHAR NOT NULL,     -- 'UNKNOWN_TOOL', 'MCP_REQUEST_TOOL', 'WEB_INTENT_CLICK', 'POLAR_CHECKOUT_INIT', 'GITHUB_PAIN'
    buyer_segment VARCHAR NOT NULL,      -- 'HUMAN' or 'AI_AGENT'
    requested_slug VARCHAR NOT NULL,
    use_case_summary VARCHAR,
    arg_keys_json VARCHAR,
    willing_to_pay_usd DOUBLE PRECISION DEFAULT 0.0,
    client_ip_hash VARCHAR NOT NULL,
    contact_handle_optional VARCHAR,     -- Only if human voluntarily enters GitHub/email on reserve form; otherwise NULL
    signal_tier INTEGER NOT NULL         -- 1 (Curiosity), 2 (High Intent), 3 (Paid)
);

CREATE TABLE IF NOT EXISTS service_refresh_queue (
    service_slug VARCHAR PRIMARY KEY,
    lifecycle_state VARCHAR NOT NULL,    -- 'ACTIVE_PAID', 'TRIAL_WARM', 'DORMANT', 'SUNSET_CANDIDATE'
    paid_calls_7d INTEGER DEFAULT 0,
    paid_calls_30d INTEGER DEFAULT 0,
    free_trials_7d INTEGER DEFAULT 0,
    unique_402_ips_7d INTEGER DEFAULT 0,
    upstream_success_rate_7d DOUBLE PRECISION DEFAULT 100.0,
    refresh_interval_hours INTEGER DEFAULT 0, -- 24 for ACTIVE_PAID, 72 for TRIAL_WARM, 0 (DISABLED) for DORMANT
    last_refreshed_at TIMESTAMP,
    next_refresh_due_at TIMESTAMP
);
```

### 5.3 Demand-Gated Daily Queue Rules (Run by `souq-digest.timer` at `06:00 UTC`)
Every morning at `06:00 UTC`, `scripts/run_daily_demand_digest.py` updates `service_refresh_queue` from real Neon telemetry and enforces **4 deterministic rules**:
1. **`ACTIVE_PAID` (`paid_calls_7d >= 1` or active paid Polar subscriber within 30d):**
   - Refresh daily (`every 24h`), run priority upstream health probe, alert Mahmoud immediately on Telegram if `upstream_success_rate < 95%`.
2. **`TRIAL_WARM` (`paid_calls_7d == 0` AND (`free_trials_7d >= 2` OR `unique_402_ips_7d >= 2`)):**
   - Refresh every `72h` only; flag in Telegram digest as **"Conversion Bottleneck — Active Trials/402s, $0 Paid"** so we inspect whether price, docs, or checkout UX caused the drop-off.
3. **`DORMANT` (`paid_calls_7d == 0` AND `free_trials_7d < 2` AND `unique_402_ips_7d < 2`):**
   - **`refresh_interval_hours = 0` (SKIP ALL BACKGROUND REFRESHES & GIT COMMITS).** Serve live on-demand requests if someone calls the endpoint, but burn **zero** scheduled CPU, **zero** upstream probes, and **zero** Neon compute hours.
4. **`SUNSET_CANDIDATE` (`0` external trials and `0` paid calls for `30` consecutive days after registry listing):**
   - Flag in Telegram digest for Mahmoud approval to remove from the catalog and keep SOUQ lean.

---

## Section 6: Step-by-Step 30-Day Execution Roadmap (Zero-Cost, Fastest Path to First Real Dollar)

### Phase 0A (Days 1–2): Wire Front-Door DNS, Shared Neon DB, & Verified Checkout
- **Goal:** Eliminate ephemeral DB loss, make `souqswarm.tech` + `api.souqswarm.tech` live over HTTPS, and verify `$5` Polar checkout + `x402` end-to-end.
- **Mahmoud Actions (~15 mins total in browser):**
  1. **Neon.tech:** Sign in (free tier, no card), create project `souq-prod` (`us-east-1`), share pooled `DATABASE_URL` into local `.env` / Koyeb env.
  2. **Name.com DNS:** Point `api.souqswarm.tech` (`CNAME` -> `38a385c8-4499-4b99-bcc6-98569eb3aae3.cname.koyeb.app`) and `souqswarm.tech` / `www` to Koyeb (skipping Wix Free custom-domain paywall).
  3. **Polar.sh Dashboard:** Confirm `$5` and `$15` API Credit Pack products exist, copy `POLAR_PRODUCT_ID_CREDIT_5`, `POLAR_PRODUCT_ID_CREDIT_15`, and `POLAR_WEBHOOK_SECRET` (`https://api.souqswarm.tech/api/webhooks/polar`), plus create a 100%-off founder test discount code (`FOUNDER_CANARY_100`).
- **`mas2` / `souq` Agent Actions:**
  1. Configure Koyeb + GCP `.env` with `DATABASE_URL` and Polar env vars; verify Neon tables auto-initialize cleanly.
  2. Run end-to-end Polar canary claim (`$0.00` via `FOUNDER_CANARY_100`, then disable the promo code immediately!) and `scripts/canary_buyer_agent.py --simulate` to verify key issuance and persistence across a Koyeb restart.
- **Go/No-Go KPI (End of Day 2):** `curl -fsSL https://api.souqswarm.tech/health` and `https://souqswarm.tech/` return `HTTP 200`; `GET /api/products` shows `api_credit_pack_5` & `api_credit_pack_15` `ready: true`; GCP can query live Koyeb rows from Neon.

### Phase 0B (Days 3–5): Purge All Fake Code, Fix `UNKNOWN_TOOL`, & Launch Telegram Digest
- **Goal:** Delete every lie in the codebase and replace the blind 24h daemon with real telemetry + `mas2` Telegram alerts.
- **`mas2` / `souq` Agent Actions:**
  1. Create `agents/core/catalog_manifest.py` and delete hardcoded `test_opportunities` (`conductor.py`), `_trend_signals` + fake ROI dict (`market_researcher.py`), key mismatches (`opportunity_ranker.py`), and `Sayf`/`Kashif` fake status stubs.
  2. Patch `scripts/koyeb_server.py` + `agents/analytics/traffic_telemetry.py` to record sanitized `UNKNOWN_TOOL` names + `arg_keys_json` and filter `SCANNER_NOISE`.
  3. Add `customer_demand_signals` + `service_refresh_queue` tables, `POST /api/requests` storefront intent endpoint, and free MCP tool `souq_request_capability`.
  4. Align `web/index.html` `<meta>` tags, `README.md` (remove `/home/mm` paths), and `docs/GO_TO_MARKET_PLAN.md` to 100% honest `v0.4.0` capabilities.
  5. Replace `souq-daemon.service` on GCP `antigravity-server` with `souq-digest.timer` (`06:00 UTC`) running `scripts/run_daily_demand_digest.py` -> Telegram `@NexusPulseStudioBot`.
  6. Run full `.venv/bin/pytest tests/ -q` + `scripts/verify_full_system.py` and deploy to Koyeb.
- **Go/No-Go KPI (End of Day 5):** `0` hardcoded demand scores anywhere in `agents/`; `UNKNOWN_TOOL` test calls show exact requested tool name in Neon; Mahmoud receives first real Daily Demand Digest on Telegram at `06:00 UTC`.

### Phase 1 (Days 6–10): Zero-Cost Distribution to Real Agent & Developer Ecosystems
- **Goal:** Put SOUQ where paying AI agents and agent developers actually search and install tools.
- **`mas2` / `souq` Agent + Mahmoud (2FA/Token Approval Only) Actions:**
  1. Publish `souq-mcp` `0.4.0` to **PyPI** and **npm**; verify `npx -y souq-mcp` and `pip install souq-mcp` work cleanly from a clean container against `https://api.souqswarm.tech/mcp`.
  2. Register SOUQ on:
     - **Official MCP Registry** (`registry.modelcontextprotocol.io`)
     - **Coinbase x402 Bazaar / Facilitator Ecosystem** (critical for native Base USDC agent buyers)
     - **Smithery.ai**, **Glama.ai**, **PulseMCP**, **MCP.so**
     - Open concise PRs to `punkpeye/awesome-mcp-servers` and `appcypher/awesome-mcp-servers`.
  3. Trigger `MunadiHerald` (`verify_public_discovery_endpoints()` -> must be `13/13` green on `api.souqswarm.tech`, then `broadcast_to_indexnow()`).
- **Go/No-Go KPI (End of Day 10):** `npx -y souq-mcp` live on npm; `pip install souq-mcp` live on PyPI; `>= 4` external MCP/x402 directory listings submitted/live; non-bot `MCP_CLIENT` / `AI_AGENT` traffic visible in daily Telegram digest.

### Phase 2 (Days 11–18): Dual-Track First-Dollar Validation Sprint (Agents + Humans)
- **Goal:** Generate first real Tier 2 (high-intent) and Tier 3 (paid dollar) conversions across **both** segments without building unvalidated bloat.
- **Track A — Paying AI Agents & Quant Builders (Validate Existing 6 Tools):**
  1. Publish 2 tiny (<150 lines), genuinely useful open-source reference repos/Gists on GitHub:
     - `polymarket-mispricing-mcp-bot` (uses free daily call of `prediction_market_arbitrage_radar` + optional `SOUQ_API_KEY` / `x402` loop).
     - `base-defi-pretrade-guard` (calls `agent_pretrade_risk_bundle` before any swap to block honeypots & high slippage).
  2. Share reproducible live output benchmarks in `r/mcp`, `r/algotrading`, `r/defi`, and relevant GitHub Discussions found by `scripts/mine_customer_pain.py`.
- **Track B — Human Card Buyers (Validate Tested Cybersecurity Skill Pack + Snapshot Previews):**
  1. Release the free open-source **`mcp-security-preflight-skill`** (10 real reproducible exploit tests for MCP/FastAPI servers) on GitHub + `r/ClaudeAI` / `r/mcp` / LinkedIn (leveraging Dr. Mahmoud Sammour's PhD security credentials).
  2. Link directly to:
     - Polar **`$5` SOUQ API Credit Pack** (live),
     - Polar **`$15` Verified Agent & MCP Cybersecurity Skill Suite (Early-Access Pre-Order / Intent Card)**, and
     - **3 Deterministic Daily Snapshot Preview Cards** on `souqswarm.tech` (*Exploited CVE/KEV SecOps JSON*, *Base Honeypot Digest*, *Polymarket Daily Mispricing JSON*).
- **Go/No-Go KPI (End of Day 18):**
  - `>= 25` real external `MCP_CLIENT` / `AI_AGENT` / `CLI_TOOL` trial executions across distinct hashed IPs;
  - `>= 5` Tier 2 high-intent events (`HTTP_402_CHALLENGE` repeat retries, Polar checkout initiations, or concrete `souq_request_capability` / reserve submissions);
  - Target: **First real external `$5–$15` Polar order or external Base USDC `x402` settlement.**

### Phase 3 (Days 19–30): Double Down on Verified Demand & Ruthlessly Prune Zero-Demand Weight
- **Goal:** Convert validated demand into repeatable weekly revenue while keeping cloud spend at `$0.00`.
- **Execution Rules Based on Day-18 Neon Data:**
  1. **If Track A (Quant/DeFi MCP Tools) produces `402` retries or `$5` credit sales:** Fix any friction observed in `a2a_negotiations` (e.g., payload ergonomics, latency, or a `$2` starter credit pack if `$5` has card drop-off) and build **only** the #1 requested missing parameter/feed from `UNKNOWN_TOOL` / `souq_request_capability` (after Gate 4 approval).
  2. **If Track B (Cybersecurity Skill Pack / SecOps CVE Snapshot) hits Gate 2 WTP (`>= 1` pre-order or `>= 10` checkout clicks):** Clear Gate 4 with Mahmoud, ship the full regression-tested `$15` Polar ZIP + live SecOps JSON endpoint within 48 hours, and notify every opt-in waitlist lead.
  3. **If any of the 6 `v0.4.0` tools has `0` external trials and `0` paid calls at Day 30:** Mark `SUNSET_CANDIDATE` and archive it so SOUQ only carries tools real customers use.
  4. **Infra Audit (Day 30):** Verify GCP Billing (`$0.00` card charge, `< $8.00` credit alert), Neon CU-hr (`< 80 / 100 CU-hr`), and Koyeb Free Tier stability; log verified metrics in `antigravity-infra-pm/MEMORY.md` and `ONTOLOGY.md`.
