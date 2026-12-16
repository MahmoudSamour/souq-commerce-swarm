# REAL SOUQ Correction & Action Plan (`v2.1` — Hydrogen-Medium Builder, Browser Agent & Reviewer Runbook)
**Author:** SOUQ Lead Specialist Agent (under Root Orchestrator `mas2`)  
**Principal:** Dr. Mahmoud Sammour  
**Date:** 2026-12-16  
**Target Execution Model:** `gemini-4-hydrogen-medium` (Hydrogen Medium — Deterministic step-by-step Builder, Browser Agent & Independent Reviewer execution)  
**Scope:** `MahmoudSamour/souq-commerce-swarm` (**PUBLIC REPO** — Koyeb Edge + GCP `antigravity-server` + GitHub Codespace `glorious-cod` + Neon Postgres + Name.com DNS + Polar.sh + Base L2 `x402`)  
**Status:** Ready-to-Execute Blueprint — Zero Production Code Edited Yet (Awaiting Mahmoud Confirmation of First Step)

---

## Non-Negotiable Operating Rules (Permanent Iron Laws)
1. **Strict `$0.00` Out-of-Pocket:** Operate strictly within GCP Always Free `e2-micro` (`antigravity-server`, 953 MiB RAM + 2 GiB swap), Koyeb Free Tier, Neon.tech Free Postgres (`100 CU-hr/mo`, `0.5 GB` storage), `.TECH` domain `souqswarm.tech` (Year 1 free), GitHub Student Pack (Codespace + GitHub Actions), Polar.sh MoR (`$0` monthly fee, pay-per-sale % only), and Base L2 USDC (`x402` gasless EIP-3009 / buyer-paid tx). Never charge a card or enable auto-reload.
2. **Zero Assumptions & Zero Cutting Corners:** Never guess requirements, DNS records, env values, schemas, file paths, or Mahmoud's preferences. Read actual files/UI state in full, ask Mahmoud whenever anything is uncertain, and confirm clear understanding + exact numbered steps **before** executing changes.
3. **Zero Hallucination / Zero Made-Up Metrics:** If demand is `0` or unverified, the score must read `0.0` (`UNVALIDATED`). Never invent demand scores, fake ROI percentages, fake customer quotes, or stub statuses claiming `"READY"` / `"ACTIVE"`.
4. **Interactive "Grill & Co-Design" Rule for Any Customer / New-Service Request:** Whenever Mahmoud asks to find customers, validate market demand, or create a new service/product, **stop and interview ("grill") Mahmoud interactively first** — working through target buyer (human vs. paying AI agent), exact painful problem, raw proof criteria, willingness-to-pay test, price/payment rail, distribution channel, and `$0.00` cost bounds — before writing any product code or claiming demand.
5. **Public-Repo Secret Hygiene (`CRITICAL`):** `MahmoudSamour/souq-commerce-swarm` is a **PUBLIC** GitHub repository. Never commit, log, or paste `.env` values, `DATABASE_URL`, `POLAR_*` tokens, `KOYEB_API_TOKEN`, `TELEGRAM_BOT_TOKEN`, `ALLOWED_USER_ID`, private VM IP addresses, or raw customer IPs in any tracked file, test, or commit message.
6. **Dual Customer Segments:**
   - **Humans (People):** Developers, indie agent builders, quant tinkerers, and cybersecurity practitioners paying by **Credit/Debit Card via Polar.sh** (`$5` / `$15` prepaid API credit packs, or `$15–$29` tested cybersecurity skill packs) or using clean web tools on `souqswarm.tech`.
   - **Paying AI Agents:** Autonomous coding, trading, and security agents (Claude Code, Cursor, Windsurf, LangGraph, CrewAI, Coinbase AgentKit, MCP clients) paying per call via **Prepaid `X-API-Key`** or **Base L2 USDC (`x402`)**.

---

## Section 0: Zero-Issue Setup & Execution Protocol for `Hydrogen Medium` Agents & Reviewers

> **Why this section exists:** Lighter models (`gemini-4-hydrogen-medium`) perform best when given **one atomic task card at a time**, exact file paths, pre-verified environment setup commands, explicit SQL/test traps to avoid, and a deterministic **Reviewer Checklist** that outputs `PASS` or `FAIL` with exact line numbers.

### 0.1 Environment & Workspace Preflight (Run Once Before Starting Any Task)
Agents may execute on **either** GitHub Codespace `glorious-cod` (preferred for multi-file coding & heavy pytest runs) **or** GCP `antigravity-server` (required only for `systemd` timer swap & live `.env` digest test).

Run this exact preflight block first and verify exit code `0`:

```bash
# 1. Resolve repo root cleanly in either Codespace or GCP server
if [ -d "/workspaces/antigravity-infra-pm/projects/souq-commerce-swarm" ]; then
  cd /workspaces/antigravity-infra-pm/projects/souq-commerce-swarm
elif [ -d "$HOME/projects/souq-commerce-swarm" ]; then
  cd "$HOME/projects/souq-commerce-swarm"
else
  echo "ERROR: souq-commerce-swarm directory not found" >&2; exit 1
fi

# 2. Sync latest main without overwriting untracked .env
git fetch origin
git status -sb

# 3. Bootstrap or verify Python virtual environment (.venv)
if [ ! -x ".venv/bin/pytest" ]; then
  python3 -m venv .venv
  .venv/bin/pip install --upgrade pip
  .venv/bin/pip install -r requirements.txt pytest
fi

# 4. Verify baseline unit + integration suite passes BEFORE making edits
.venv/bin/pytest tests/ -q
```

- **Expected Baseline Result:** `88 passed` (zero failures). **If baseline fails, STOP and report to `mas2` before editing any file.**
- **RAM Guard on GCP `antigravity-server` (`953 MiB` RAM):** Never run Playwright/Chromium or parallel `pytest -n auto` on GCP; always run `.venv/bin/pytest tests/ -q` single-process.

### 0.2 Required `.env` Variable Names (Check Names Only — Never Print Secret Values!)
To check which keys exist in `.env` **without exposing secrets in logs**, agents and reviewers MUST run:
```bash
cut -d= -f1 .env 2>/dev/null | grep -v '^#' | grep -v '^$' | sort
```
- **Required on BOTH Koyeb Service Env & GCP `~/projects/souq-commerce-swarm/.env` (`chmod 600`):**
  - `DATABASE_URL` (`postgresql://...pooler.neon.tech/neondb?sslmode=require`)
  - `SOUQ_PUBLIC_URL` (`https://api.souqswarm.tech`)
  - `SOUQ_ALLOWED_FRONTEND_ORIGINS` (`https://souqswarm.tech,https://www.souqswarm.tech`)
  - `SOUQ_IP_SALT` (random hex string for Zero-PII IP hashing)
  - `SOUQ_QUOTE_HMAC_SECRET` (32-byte hex secret for HMAC quote binding)
  - `POLAR_ACCESS_TOKEN`, `POLAR_ORGANIZATION_ID`, `POLAR_WEBHOOK_SECRET`, `POLAR_PRODUCT_ID_CREDIT_5`, `POLAR_PRODUCT_ID_CREDIT_15`
- **Required ONLY on GCP `antigravity-server` for Daily Telegram Digest:**
  - `TELEGRAM_BOT_TOKEN` and `ALLOWED_USER_ID` (loaded from `souq-commerce-swarm/.env` or fallback `../mas2-telegram-bridge/.env` read-only — never copy tokens into tracked files).

### 0.3 Mandatory 4-Role Workflow (`mas2` -> `souq` / `souq-browser` -> `souq-reviewer`)
To prevent mistakes on `Hydrogen Medium`, **always confirm understanding & exact steps with Mahmoud before starting**, **never execute more than ONE Task Card (`TASK-xx`) per turn**, and enforce this gate on every Task Card:

1. **Step 1 — `mas2` Coordinator Confirms With Mahmoud & Assigns One Task Card:** Summarizes the single Task ID (e.g., `TASK-0A-1` or `TASK-0A-2A`), exact steps, and expected outcome in plain English, gets Mahmoud's OK, then delegates to `souq` (code/CLI tasks) or `browser` / `souq-browser` (Neon, Koyeb, Name.com DNS, Polar, MCP registry tasks — **never run Playwright/Chromium on the 1 GB GCP `e2-micro`; run browser tasks via Antigravity IDE `browser` subagent or 8 GB Codespace `glorious-cod`**).
2. **Step 2 — `souq` (`Builder`) or `souq-browser` (`Browser Agent`) Executes Surgical Steps:**
   - **For Code Tasks (`souq`):** Reads target files in full before editing, makes minimal surgical edits, updates matching tests, and runs `.venv/bin/pytest tests/ -q` + `./deploy_koyeb.sh --dry-run`.
   - **For Browser Tasks (`browser` / `souq-browser`):** Navigates to the exact dashboard URL, **pauses immediately for Mahmoud on any Login / 2FA / OAuth / CAPTCHA screen** (never attempts to bypass!), verifies `$0.00` Free Tier badges before creating resources, **pauses and shows Mahmoud the exact before/after DNS or config values for confirmation before clicking Save/Deploy/Delete**, and transfers secrets strictly to gitignored `.env` (`chmod 600`) & Koyeb Secret env vars (never into chat logs or tracked files).
3. **Step 3 — `souq-reviewer` (`Independent Reviewer` Agent, Read-Only Audit):**
   - Runs `git status --short` and `git diff` across all modified files (or runs live `curl` / DNS / DB read-only probes for browser tasks).
   - Executes every command in the Task Card's **Reviewer Checklist** (`pytest`, fake-score grep scan, secret scan, SQL compatibility check, TLS/DNS health check).
   - Outputs a strict structured verdict:
     - `VERDICT: PASS` (with test count + verification output), **OR**
     - `VERDICT: FAIL` (with exact `file:line` or endpoint defect, reason, and required fix).
   - **Rule:** `souq` Builder may NOT commit or push until `souq-reviewer` outputs `VERDICT: PASS`.
4. **Step 4 — Explicit Commit (Never `git add -A`):**
   - Stage **explicit file paths only** (`git add path/to/file1.py path/to/test1.py`).
   - Run `./deploy_koyeb.sh --dry-run --confirm-clean` to verify clean tree + secret guard + full pytest suite.
   - Commit with conventional commit message and push (`./deploy_koyeb.sh -m "..."`) only when authorized by the Task Card.

### 0.4 Six Codebase Traps `Hydrogen Medium` Agents MUST Avoid (Verified in Code Audit)
1. **Trap 1 — `resolve_db_target` Working-Directory Bug (`agents/treasury/db_backend.py` lines 71–89):**
   - Currently `is_default` compares `os.path.abspath(target) == os.path.abspath("data/souq_treasury_lake.duckdb")`. If Python starts from outside `souq-commerce-swarm` (such as `mas2`'s root workspace or `systemd`), `os.path.abspath(default_path)` resolves against the wrong `cwd`, causing `DATABASE_URL` to be **silently ignored**!
   - **Mandatory Fix (`TASK-0A-1`):** Also match `os.path.abspath(os.path.join(PROJECT_ROOT, default_path))` while keeping pytest `tmp_path` DuckDB files isolated (`is_default = False`).
2. **Trap 2 — DuckDB vs. PostgreSQL SQL Dialect Differences:**
   - Local unit tests run on **DuckDB (`v2.x`)** while production runs on **Neon PostgreSQL**, translated via `agents/treasury/db_backend.py` (`?` -> `%s`, `DOUBLE` -> `DOUBLE PRECISION`).
   - **Mandatory SQL Rules:**
     - Always use `?` parameter placeholders (never `%s` directly and never f-string SQL values).
     - Never use Postgres-only `SERIAL`, `JSONB`, `ILIKE`, or SQL `INTERVAL` date arithmetic (DuckDB and Postgres differ on interval syntax). Instead, compute UTC cutoff timestamps in Python (`cutoff = datetime.now(timezone.utc) - timedelta(days=7)`) and pass `cutoff` as a `?` parameter!
     - Use `VARCHAR`, `INTEGER`, `DOUBLE PRECISION`, `BOOLEAN`, and `TIMESTAMP` column types only.
3. **Trap 3 — Four Existing Test/Verification Files Assert Old Status & Research Signatures:**
   - Changing `conductor.py` or `market_researcher.py` without updating tests will break:
     1. `tests/unit/test_market_researcher.py` (lines 2, 6–48)
     2. `tests/integration/test_end_to_end_settlement.py` (lines 128–131)
     3. `tests/unit/test_sprint4_x402_wallet_gate.py` (lines 356–375)
     4. `scripts/verify_full_system.py` (lines 206–222)
   - Every task card below specifies the exact updates to these 4 files so `pytest tests/ -q` stays 100% green.
4. **Trap 4 — Shared REST + MCP Tool Dispatch (`scripts/koyeb_server.py`):**
   - Both `POST /api/tools/call` and `POST /mcp` (`method == "tools/call"`, line 2097) route paid/unknown tools through `_authorize_and_execute_tool(request, tool_name, arguments)` (line 850), whereas free `souq_account_status` is handled at lines 2066–2095 (MCP) and `/api/tools/call` (REST). Any new free MCP tool (`souq_request_capability`) and `UNKNOWN_TOOL` telemetry capture MUST work identically across **both** `/mcp` and `/api/tools/call`.
5. **Trap 5 — HTTP Response Header Injection on `UNKNOWN_TOOL`:**
   - Never reflect raw, unsanitized user input into `X-Souq-Tool` HTTP response headers (CR/LF or control chars crash ASGI response writers). Always sanitize with `re.sub(r"[^a-zA-Z0-9_.:/-]", "", str(raw_tool or ""))[:64] or "<empty>"` and store via `request.state.souq_tool_name`.
6. **Trap 6 — Zero-PII Argument Capture:**
   - When logging `UNKNOWN_TOOL` requests, store **only sorted argument dictionary keys** (`sorted(list(args.keys()))[:12]`), **NEVER argument values** (callers might pass wallet addresses, keys, or private prompts in values).

---

## Section 1: Brutal Root-Cause Audit (Why Revenue Is Currently `$0.00`)

### 1.1 Verified Ground-Truth Numbers
- **Live Koyeb Edge (`v0.4.0`, `/api/stats`):**
  - `4,046` HTTP requests | `435` unique hashed IPs | `87` `UNKNOWN_TOOL` hits
  - `2` free trials | `2` HTTP `402` negotiations | **`0` paid orders | `$0.00` revenue | `0` external sellers**
- **GCP `antigravity-server` Local DuckDB (`data/souq_treasury_lake.duckdb`):**
  - **`0` real HTTP traffic rows.** Contains only `6` old synthetic test probes (`$0.04` total) referencing a deleted tool (`quant_microstructure_radar`).

### 1.2 Every Broken, Fake, or Disconnected Component Verified in the Repository

#### Flaw 1 — Split-Brain & Ephemeral Database (Koyeb vs. GCP Do Not Share State)
- **Where:** `agents/treasury/db_backend.py` (`resolve_db_target`, lines 71–89) and `scripts/koyeb_server.py` (`DB_PATH`, lines 41, 54–68).
- **What is actually happening:** `db_backend.py` already contains PostgreSQL pooling and Neon SSL reconnect logic (`psycopg_pool`), **but `DATABASE_URL` is unset on both Koyeb and GCP** (and `resolve_db_target` has a `cwd`-sensitive `abspath` bug).
- **Damage:**
  1. Koyeb writes all live traffic, free-trial usage, `x402_quotes`, `polar_checkout_claims`, `api_keys`, and `marketplace_listings` into an **ephemeral local DuckDB file inside the Koyeb container**. Every Koyeb redeploy or container reschedule **wipes customer API keys, unclaimed Polar checkouts, and traffic history**.
  2. `RaisConductor` running on GCP (`souq-daemon.service`) queries GCP's local `data/souq_treasury_lake.duckdb`, so GCP is **100% blind** to Koyeb's `4,046` requests.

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
  1. `_trend_signals` (lines 62–199) hardcodes 10 fake `AgentDemandSignal` entries (`9.1–9.9` search scores). Old deleted categories were remapped onto unrelated DeFi tools (`CONTEXT_OPTIMIZATION` -> `execution_liquidity_router`; `CYBER_PROMPT_FIREWALL` -> `agent_pretrade_risk_bundle`), and duplicate dictionary keys in `demand_map` (line 455) and `CONCEPT_TO_TOOL` (lines 41–58) overwrite earlier entries.
  2. `analyze_competitive_moat()` (lines 232–233) returns invented marketing claims (`"3.8x higher discovery rate"`, `"483% - 1900%"` net ROI).
  3. **Critical `UNKNOWN_TOOL` Blindness Bug:** In `scripts/koyeb_server.py`, `TrafficTelemetryMiddleware` (lines 269–270) records `tool_name = response.headers.get("X-Souq-Tool")`. When a caller requests a missing tool, line 873 returns `{"X-Souq-Billing": "UNKNOWN_TOOL"}` **without setting `X-Souq-Tool`**, writing `tool_name = NULL` in `http_traffic_telemetry`. Then `MarketResearchAgent.query_funnel_telemetry()` (line 394) filters `WHERE billing_status = 'UNKNOWN_TOOL' AND tool_name IS NOT NULL` — **discarding all `UNKNOWN_TOOL` hits!**

#### Flaw 4 — Naming Mismatch in `OpportunityRanker` Breaks Real Funnel Feedback
- **Where:** `agents/discovery/opportunity_ranker.py` (lines 53–61).
- **What is actually happening:** `opp.concept_id.lower()` looks up `"prediction_market_arbitrage"`, `"cross_exchange_arbitrage"`, and `"smart_money_whale_radar"`, whereas `a2a_negotiations.tool_requested` logs `"prediction_market_arbitrage_radar"`, `"cross_exchange_arbitrage_scanner"`, and `"smart_money_whale_flow_radar"`.

#### Flaw 5 — Useless 24-Hour Daemon & Legacy Crashed-Laptop Paths
- **Where:** `souq.sh` (lines 80–93), `scripts/daily_goods_upgrade.sh` (lines 20, 91–111), and `README.md` (lines 125–131).
- **What is actually happening:** `souq-daemon.service` runs `RaisConductor().run_daily_cycle()` inside `while true; sleep 86400`, throws away the output dict, sends zero Telegram alerts, and legacy scripts still reference `/home/mm/...` and push daily `DAILY_POLYMARKET_ALPHA.md` commits with `0` readers.

#### Flaw 6 — Dead Front-Door Domain, Bait-and-Switch Docs, & Zero Registry Presence
- **Where:** Name.com DNS, `README.md`, `docs/GO_TO_MARKET_PLAN.md`, `agents/distribution/munadi_herald.py` (line 13), and `web/index.html` (lines 6–12).
- **What is actually happening:**
  1. `souqswarm.tech` and `api.souqswarm.tech` are still parked at Name.com (`91.195.240.94`).
  2. `docs/GO_TO_MARKET_PLAN.md` and `web/index.html` meta tags still advertise purged tools (90% context compressor, prompt-injection firewall, `$79` Guardrail Eval Suite).
  3. `souq-mcp` is not yet published on **npm** or **PyPI**, nor listed on Official MCP Registry, Coinbase x402 Bazaar, Smithery, Glama, PulseMCP, or MCP.so.

---

## Section 2: Atomic Task Cards for Phase 0 (`Hydrogen Medium` Builder & Reviewer Specs)

> **Rule for Phase 0:** Build **zero** new paid products during Phase 0. Execute Task Cards **strictly in order (`TASK-0A-1` -> `TASK-0B-5`)**, one Task Card at a time, with `souq-reviewer` sign-off after every card.

---

### `TASK-0A-1` — Harden `resolve_db_target` & Neon Scale-to-Zero Telemetry Skip
- **Owner:** `souq` (Builder) -> `souq-reviewer` (Reviewer)
- **Files to Read First:**
  - `agents/treasury/db_backend.py` (lines 1–100)
  - `scripts/koyeb_server.py` (lines 225–290)
  - `tests/unit/test_hardening_regressions.py`
- **Exact Edits Required:**
  1. In `agents/treasury/db_backend.py` (`resolve_db_target`, lines 71–89):
     - Compute `project_default = os.path.abspath(os.path.join(PROJECT_ROOT, default_path))`.
     - Set `is_default = (target == default_path) or (os.path.abspath(target) in (os.path.abspath(default_path), project_default))`.
     - Verify that passing an explicit temporary path (e.g. `/tmp/pytest-xxx/test.duckdb`) still sets `is_default = False` even when `DATABASE_URL` is set in `os.environ`.
  2. In `scripts/koyeb_server.py` (`_should_skip_telemetry`, lines 237–248):
     - Keep skipping `/health`, `/robots.txt`, `/sitemap.xml`, `/favicon.ico`.
     - Also skip `HEAD` requests on `/` and `/health` from automated uptime monitors (`uptimerobot`, `koyeb`, `kube-probe`) so idle uptime checks let Neon Postgres auto-suspend after `300s` (preserving the `100 CU-hr/mo` free quota), **without** skipping real `GET /.well-known/mcp.json` or `POST /mcp` agent discovery calls.
  3. Add a unit test `test_resolve_db_target_from_any_cwd(monkeypatch, tmp_path)` in `tests/unit/test_hardening_regressions.py` proving:
     - When `DATABASE_URL="postgresql://user:pass@ep-test.us-east-1.aws.neon.tech/neondb?sslmode=require"` and `os.chdir(tmp_path)`, `resolve_db_target(os.path.join(PROJECT_ROOT, "data", "souq_treasury_lake.duckdb"))` returns `(DATABASE_URL, True)`.
     - `resolve_db_target(str(tmp_path / "isolated.duckdb"))` returns `(str(tmp_path / "isolated.duckdb"), False)`.
- **Builder Verification Command:**
  ```bash
  .venv/bin/pytest tests/unit/test_hardening_regressions.py tests/ -q
  ```
- **Reviewer (`souq-reviewer`) Checklist (`PASS` requires ALL 4):**
  - [ ] `git diff agents/treasury/db_backend.py` preserves `tmp_path` test isolation when `DATABASE_URL` is set.
  - [ ] `GET /.well-known/mcp.json` and `POST /mcp` are **not** skipped by `_should_skip_telemetry`.
  - [ ] `.venv/bin/pytest tests/ -q` passes 100% (`89+ passed, 0 failed`).
  - [ ] Zero real credentials or `DATABASE_URL` strings appear in `git diff`.

---

### `TASK-0A-2` — Browser Agent Runbook: Setup Neon Postgres, Koyeb Domains/Env, Name.com DNS & Polar `$0` Canary
- **Owner:** `browser` / `souq-browser` (Antigravity IDE Browser Subagent or Codespace `glorious-cod` Cloud Browser — **NEVER run Chromium on GCP `e2-micro`**) + **Mahmoud** (Login/2FA & Save Confirmations) + `souq` (CLI Secret/Health Wiring) + `souq-reviewer` (Independent Verification)
- **Universal Browser Agent Safety Rules (Mandatory Across `0A-2A`..`0A-2D`):**
  1. **Never Bypass Gates:** If any page shows a Login screen, 2FA code prompt, GitHub/Google OAuth consent, or CAPTCHA/Turnstile challenge, **STOP immediately and ask Mahmoud to complete it in the open browser tab**, then resume in that same session.
  2. **Strict `$0.00` Billing Check:** Before clicking "Create" or "Save" on Neon, Koyeb, Name.com, or Polar, visually confirm the plan/tier badge reads **`Free` / `$0.00`** and **never** enter payment card details or enable paid add-ons.
  3. **No Assumptions on Live UI Values:** Read exact CNAME/TXT validation targets, product UUIDs, and DNS record options directly from the live page DOM — never guess or hardcode assumed hostnames.
  4. **Confirm Before Mutating DNS / Deploys:** Show Mahmoud a clear summary of the exact records/settings about to be saved or deleted and wait for his `YES` before clicking final Save / Delete / Deploy.
  5. **Zero-Leak Secret Handling:** Never paste `DATABASE_URL`, `POLAR_WEBHOOK_SECRET`, or `POLAR_ACCESS_TOKEN` into tracked files, Git commits, or public logs; write them only to Koyeb Encrypted/Secret Environment Variables and gitignored `.env` (`chmod 600`).

#### Sub-Task `TASK-0A-2A` — Browser Agent: Provision Free Neon Postgres (`console.neon.tech`)
1. Open `https://console.neon.tech/`. If not signed in, pause for Mahmoud to sign in.
2. Confirm workspace plan badge shows **`Free Plan`** (`$0/mo`, `100 CU-hr/mo`, `0.5 GB` storage).
3. Click **New Project** (or open existing `souq-prod` if already created — check first, never create duplicates!):
   - **Project Name:** `souq-prod`
   - **Postgres Version:** `16` or `17` (default stable)
   - **Cloud Region:** `AWS US East 1 (N. Virginia)` (`aws-us-east-1` — matches Koyeb US-East for lowest latency)
4. Open **Project -> Branches -> `main` -> Compute -> Edit**:
   - Confirm **Compute size max** is `0.25 CU` (gives `400` active hours/month inside the `100 CU-hr` free limit).
   - Confirm **Suspend compute after inactivity (Scale to zero)** is enabled and set to **`5 minutes` (`300s`)**.
5. Open **Connect** modal on the Neon dashboard:
   - Toggle **Connection pooling** = **ON** (hostname must contain `-pooler.`).
   - Verify `?sslmode=require` is present at the end of the URI (`postgresql://<user>:<pass>@ep-...-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require`).
   - Hand off `DATABASE_URL` strictly to `souq` to write into GCP `~/projects/souq-commerce-swarm/.env` (`chmod 600`) and into Koyeb's `DATABASE_URL` secret env var in `TASK-0A-2B`.

#### Sub-Task `TASK-0A-2B` — Browser Agent: Register Custom Domains & Env Vars on Koyeb (`app.koyeb.com`)
1. Open `https://app.koyeb.com/` -> **Services** -> select `souq-commerce-swarm` (confirm instance type = **`Free` (`$0/mo`)**; never change to paid Nano/Micro!).
2. Open **Settings -> Domains** (or top-level **Domains** tab in Koyeb control panel):
   - Check existing custom domains:
     - Confirm `api.souqswarm.tech` exists and record its exact Koyeb CNAME target shown in the UI (currently `38a385c8-4499-4b99-bcc6-98569eb3aae3.cname.koyeb.app`, **verify exact string on screen**).
     - Add `www.souqswarm.tech` (assign to service `souq-commerce-swarm`) and record the exact CNAME target Koyeb displays.
     - Add root `souqswarm.tech` (assign to service `souq-commerce-swarm`) and record the exact `A` / `ANAME` / `CNAME` + `_acme-challenge` TXT target Koyeb displays on screen.
3. Open `souq-commerce-swarm` -> **Settings -> Environment variables**:
   - Verify/add (using Koyeb **Secret** type for credentials):
     - `DATABASE_URL` = pooled Neon Postgres URI from `TASK-0A-2A`
     - `SOUQ_PUBLIC_URL` = `https://api.souqswarm.tech`
     - `SOUQ_ALLOWED_FRONTEND_ORIGINS` = `https://souqswarm.tech,https://www.souqswarm.tech`
     - `POLAR_PRODUCT_ID_CREDIT_5`, `POLAR_PRODUCT_ID_CREDIT_15`, `POLAR_WEBHOOK_SECRET` (from `TASK-0A-2D`)
   - **Pause and show Mahmoud the list of variable NAMES (redacting secret values) before clicking "Deploy"**.

#### Sub-Task `TASK-0A-2C` — Browser Agent: Wire Name.com DNS (`souqswarm.tech` — Skip Wix Free Paywall)
1. Open `https://www.name.com/account/domain/details/souqswarm.tech#dns` (pause for Mahmoud login/2FA if prompted).
2. Read and record **all current DNS records & URL Forwarding entries** on the page first (currently parked at `91.195.240.94`). *Note: Do NOT point to Wix, because Wix Free blocks custom domains without a paid subscription, whereas Koyeb already serves SOUQ's full storefront UI at `/` for `$0.00`.*
3. Check whether Name.com's record-type dropdown for `souqswarm.tech` offers **`ANAME`** (apex CNAME flattening):
   - **Case 1 (`ANAME` is available in Name.com dropdown):**
     - Prepare records:
       - `CNAME` | Host: `api` | Answer: `<exact Koyeb target for api.souqswarm.tech>` | TTL: `300`
       - `CNAME` | Host: `www` | Answer: `<exact Koyeb target for www.souqswarm.tech>` | TTL: `300`
       - `ANAME` | Host: *(blank / `@`)* | Answer: `<exact Koyeb target for souqswarm.tech>` | TTL: `300` (plus any `_acme-challenge` `TXT`/`CNAME` Koyeb requested)
   - **Case 2 (`ANAME` is NOT offered or Koyeb provides an explicit `A` record IP / URL Forward needed):**
     - Use the exact `A` record IP Koyeb provides for apex `souqswarm.tech`, **OR** configure Name.com **URL Forwarding** (`https://souqswarm.tech` -> `301 Redirect` -> `https://www.souqswarm.tech`) so visitors on root `souqswarm.tech` land on the HTTPS Koyeb storefront with valid TLS.
4. **Pause and present the exact Before vs. After DNS table to Mahmoud** (including removing old parking `A` records `91.195.240.94`). After Mahmoud confirms `YES`:
   - Delete the parking `91.195.240.94` record(s), add the approved Koyeb DNS records, and save.
5. Return to Koyeb **Domains** tab -> click **Verify / Refresh** once DNS propagates (`dig +short api.souqswarm.tech CNAME`) until Koyeb status reads **`Active` (TLS certificate issued)**.

#### Sub-Task `TASK-0A-2D` — Browser Agent: Polar.sh Products, Webhook & `$0.00` End-to-End Canary Test (`polar.sh`)
1. Open `https://polar.sh/` organization dashboard (pause for Mahmoud login if prompted).
2. Go to **Products**:
   - Confirm **`SOUQ API Credit Pack — $5`** (`$5.00` one-time) and **`SOUQ API Credit Pack — $15`** (`$15.00` one-time) exist and are active; copy exact UUIDs (`POLAR_PRODUCT_ID_CREDIT_5`, `POLAR_PRODUCT_ID_CREDIT_15`).
   - Check if any old unbuilt `$49` / `$79` stub products exist on Polar; if any exist, **ask Mahmoud for confirmation and archive them** so zero unbuilt products can be bought.
3. Go to **Settings -> Webhooks**:
   - Create or update endpoint `https://api.souqswarm.tech/api/webhooks/polar` (Format: `JSON`; Events: `order.created`, `order.paid`, `checkout.updated`).
   - Copy `POLAR_WEBHOOK_SECRET`, hand off to Koyeb & GCP `.env` (`TASK-0A-2B`), and wait for Koyeb redeploy to show `Healthy`.
4. Go to **Products -> Discounts**:
   - Create temporary discount code `FOUNDER_CANARY_100`: `100%` discount, restricted to `$5 API Credit Pack`, **Max redemptions = `1`**.
5. Open a tab to `https://souqswarm.tech` (or `https://www.souqswarm.tech` / `https://api.souqswarm.tech`):
   - Click **Buy `$5` API Credit Pack** -> verify redirect to Polar HTTPS checkout -> apply code `FOUNDER_CANARY_100` -> **confirm total due reads `$0.00` (zero card required)** -> submit order.
   - Confirm redirect back to SOUQ claims a live `souq_live_...` API key (never paste the full live key in chat — verify prefix `souq_live_` + `$5.00` balance via `souq_account_status`, then revoke/zero out the founder test key in Neon so accounting stays 100% clean!).
6. **Mandatory Cleanup:** Immediately return to Polar -> **Discounts** and **delete/archive `FOUNDER_CANARY_100`**.

- **CLI Verification Commands (`souq` & `souq-reviewer` Run After `0A-2A..2D`):**
  ```bash
  # 1. Verify DNS resolution & HTTPS TLS on custom domains
  dig +short api.souqswarm.tech CNAME
  curl -fsSL https://api.souqswarm.tech/health
  curl -fsSLI https://souqswarm.tech | head -n 10
  curl -fsSL https://api.souqswarm.tech/api/products

  # 2. Verify GCP connects to shared Neon Postgres and sees Koyeb telemetry rows
  .venv/bin/python -c "
  from agents.treasury.db_backend import resolve_db_target, db_transaction
  target, is_pg = resolve_db_target('data/souq_treasury_lake.duckdb')
  assert is_pg is True, 'DATABASE_URL not active!'
  with db_transaction(target, read_only=True) as con:
      rows = con.execute('SELECT COUNT(*) FROM http_traffic_telemetry').fetchall()
      print('NEON_CONNECTED_OK, telemetry_rows=', rows[0][0])
  "
  ```
- **Reviewer (`souq-reviewer`) Checklist (`PASS` requires ALL 6):**
  - [ ] `https://api.souqswarm.tech/health` and `https://souqswarm.tech` return `HTTP 200` (or clean `301 -> 200`) over valid HTTPS TLS (no longer parked at `91.195.240.94`).
  - [ ] `GET https://api.souqswarm.tech/api/products` shows `api_credit_pack_5` and `api_credit_pack_15` `ready: true`, and zero `$49`/`$79` stub products `ready: true`.
  - [ ] `is_pg is True` on GCP, Neon auto-suspend is `300s` (`<= 0.25 CU`), and `.env` permissions are `-rw-------` (`600`).
  - [ ] Canary key survived a Koyeb service restart (proving persistence in Neon Postgres, not ephemeral container storage) and test key/balance is marked or revoked cleanly so revenue reports `$0.00` external revenue honestly.
  - [ ] `FOUNDER_CANARY_100` discount code is confirmed **deleted/disabled** in Polar so external users cannot claim free keys.
  - [ ] Zero secrets appear in `git status` or tracked files.

---

### `TASK-0B-1` — Create Canonical `catalog_manifest.py` & Purge All Fake Scores/Stubs
- **Owner:** `souq` (Builder) -> `souq-reviewer` (Reviewer)
- **Files to Read First:**
  - `scripts/koyeb_server.py` (lines 410–475: `TOOL_ECONOMICS`)
  - `agents/core/conductor.py` (full file)
  - `agents/discovery/market_researcher.py` (full file)
  - `agents/discovery/opportunity_ranker.py` (full file)
  - `tests/unit/test_market_researcher.py`
  - `tests/integration/test_end_to_end_settlement.py` (lines 120–135)
  - `scripts/verify_full_system.py` (lines 205–230)
- **Exact Edits Required:**
  1. **Create `agents/core/catalog_manifest.py` (Single Source of Truth):**
     - Define `CANONICAL_TOOLS: Dict[str, Dict[str, Any]]` keyed by the exact 6 live MCP tool slugs:
       - `prediction_market_arbitrage_radar` (`price_usdc: 0.04`, `concept_id: "PREDICTION_MARKET_ARBITRAGE"`, `category: "PREDICTION_MARKETS"`, `source_file: "agents/production/mcp_tool_builder.py"`)
       - `smart_contract_honeypot_radar` (`price_usdc: 0.04`, `concept_id: "SMART_CONTRACT_HONEYPOT_RADAR"`, `category: "DEFI_SECURITY"`, `source_file: "agents/production/cyber_defense_vault.py"`)
       - `cross_exchange_arbitrage_scanner` (`price_usdc: 0.03`, `concept_id: "CROSS_EXCHANGE_ARBITRAGE"`, `category: "MARKET_MICROSTRUCTURE"`, `source_file: "agents/production/mcp_tool_builder.py"`)
       - `execution_liquidity_router` (`price_usdc: 0.03`, `concept_id: "EXECUTION_LIQUIDITY_ROUTER"`, `category: "EXECUTION_ROUTING"`, `source_file: "agents/production/mcp_tool_builder.py"`)
       - `smart_money_whale_flow_radar` (`price_usdc: 0.03`, `concept_id: "SMART_MONEY_WHALE_RADAR"`, `category: "ONCHAIN_FLOW"`, `source_file: "agents/production/mcp_tool_builder.py"`)
       - `agent_pretrade_risk_bundle` (`price_usdc: 0.06`, `concept_id: "AGENT_PRETRADE_RISK_BUNDLE"`, `category: "PRETRADE_RISK"`, `source_file: "agents/production/mcp_tool_builder.py"`)
     - Provide helper `resolve_canonical_tool_slug(name_or_concept: str) -> Optional[str]` mapping either `concept_id` or `tool_name` (case-insensitive) to the canonical `tool_name`.
  2. **Clean `agents/discovery/opportunity_ranker.py`:**
     - Allow `demand_intensity` and `willingness_to_pay` on `ProductOpportunity` to be `>= 0.0` (`Field(ge=0.0, le=10.0)` instead of `ge=1.0`, so `0.0` unvalidated demand is valid!).
     - Add `tool_name: Optional[str] = None` to `ProductOpportunity`.
     - In `rank_opportunities()`: resolve canonical `tool_slug = opp.tool_name or resolve_canonical_tool_slug(opp.concept_id) or opp.concept_id.lower()`. Look up `dropoffs.get(tool_slug) or dropoffs.get(opp.concept_id) or {}`.
     - Compute `empirical_demand_score = round((settled * 10.0) + (challenged * 2.0) + (free_trials * 1.0), 3)`. If `settled == 0 and challenged == 0 and free_trials == 0`, set `demand_state = "UNVALIDATED"` and `empirical_demand_score = 0.0`. Include both `empirical_demand_score` and `demand_state` in each returned dict.
  3. **Clean `agents/discovery/market_researcher.py`:**
     - **Delete** hardcoded `self._trend_signals` (`9.1–9.9` scores), duplicate `CONCEPT_TO_TOOL`, and fabricated `"3.8x"` / `"483% - 1900%"` strings in `analyze_competitive_moat()`.
     - Keep `AgentDemandSignal` and `MarketResearchDirective` classes importable (so imports never break), but populate `scan_agent_economy_trends(db_path=...)` and `review_catalog_and_decide(catalog, db_path=...)` **strictly from real database telemetry** (`query_funnel_telemetry(db_path)` + `CANONICAL_TOOLS`). When the DB has `0` rows for a tool, report `empirical_calls = 0`, `settled_count = 0`, `demand_state = "UNVALIDATED"`.
     - Replace `analyze_competitive_moat(db_path=...)` with `analyze_empirical_funnel_health(db_path=...)` (keep `analyze_competitive_moat` as a thin alias returning real DB conversion counts — `0.0` when DB is empty, zero invented multipliers).
  4. **Clean `agents/core/conductor.py`:**
     - **Delete** the 11 hardcoded `test_opportunities` (lines 140–262) and **delete** the fake `cyber_sigs = {"total_rules": 0}` / `tech_trends = {"status": "skipped"}` blocks.
     - Build candidate `ProductOpportunity` items dynamically from `CANONICAL_TOOLS` with `demand_intensity=0.0, willingness_to_pay=0.0` unless real telemetry rows exist in `self.db_path`.
     - Compute truthful cycle `status`:
       - `"DEGRADED"` if `AminAuditor` rejects any active tool or `broadcast_search=True` fails endpoint verification;
       - `"LIVE_EARNING"` if settled revenue in DB `> 0` (excluding simulated test probes);
       - `"LIVE_ZERO_REVENUE"` when all checks pass and verified external revenue is `$0.00`.
  5. **Update the 3 Matching Test/Verification Files in Lockstep:**
     - `tests/unit/test_market_researcher.py`: Assert that on an empty DB, `scan_agent_economy_trends()` returns the 6 canonical tools with `0` fake demand scores (`demand_state == "UNVALIDATED"`), and when real `NegotiationTracker` / `TrafficTelemetryEngine` rows are inserted into `tmp_path`, scores increase deterministically; expect `report["status"] == "LIVE_ZERO_REVENUE"`.
     - `tests/integration/test_end_to_end_settlement.py` (line 130): Expect `cycle_report["status"] in ("LIVE_ZERO_REVENUE", "LIVE_EARNING")` (specifically `"LIVE_EARNING"` because Step 5 in that test settles a non-simulated receipt in `db_file`!) and `len(cycle_report["active_catalog"]) == 6`.
     - `scripts/verify_full_system.py` (line 220): Expect `report.get("status") in ("LIVE_ZERO_REVENUE", "LIVE_EARNING", "DEGRADED")`.
- **Builder Verification Commands:**
  ```bash
  .venv/bin/pytest tests/ -q
  .venv/bin/python scripts/verify_full_system.py
  ```
- **Reviewer (`souq-reviewer`) Checklist (`PASS` requires ALL 5):**
  - [ ] Run fake-number grep check (must return **0 matches**):
    ```bash
    grep -rnE "483%|1900%|3\.8x|TOKEN_CONTEXT_COMPRESSOR|DEV_API_CHEATSHEET_VAULT|5Y_CRYPTO_LAKE|demand_intensity=9\." agents/
    ```
  - [ ] All 6 tools in `CANONICAL_TOOLS` match `TOOL_ECONOMICS` in `scripts/koyeb_server.py` 1-for-1.
  - [ ] Empty DB produces `empirical_demand_score == 0.0` and `demand_state == "UNVALIDATED"`.
  - [ ] `.venv/bin/pytest tests/ -q` passes 100%.
  - [ ] `.venv/bin/python scripts/verify_full_system.py` prints `ALL VERIFICATION PROBES PASSED`.

---

### `TASK-0B-2` — Fix `UNKNOWN_TOOL` Blindness, Add `arg_keys_json` & Strip `SCANNER_NOISE`
- **Owner:** `souq` (Builder) -> `souq-reviewer` (Reviewer)
- **Files to Read First:**
  - `agents/analytics/traffic_telemetry.py` (lines 1–220)
  - `scripts/koyeb_server.py` (lines 235–295, 850–900, 2050–2120)
  - `agents/discovery/market_researcher.py` (`query_funnel_telemetry`)
  - `tests/unit/test_sprint4_x402_wallet_gate.py` (lines 355–385)
- **Exact Edits Required:**
  1. In `agents/analytics/traffic_telemetry.py`:
     - In `_init_db()`, keep `CREATE TABLE IF NOT EXISTS http_traffic_telemetry (...)` and execute two safe migration statements (supported identically in DuckDB `2.x` and PostgreSQL):
       ```sql
       ALTER TABLE http_traffic_telemetry ADD COLUMN IF NOT EXISTS arg_keys_json VARCHAR;
       ALTER TABLE http_traffic_telemetry ADD COLUMN IF NOT EXISTS is_scanner_noise BOOLEAN DEFAULT FALSE;
       ```
     - Add helper `is_obvious_scanner_noise(endpoint: str, user_agent: str, tool_name: Optional[str]) -> bool` returning `True` for exploit paths (`/wp-admin`, `/.env`, `/phpmyadmin`, `/.git`, `/actuator`, `/cgi-bin`), SQLi/XSS markers (`union select`, `<script`, `../`), empty `UNKNOWN_TOOL` names (`"<empty>"`), or `SEARCH_BOT` category.
     - Extend `record_request(..., arg_keys: Optional[List[str]] = None)` (default `None` so all existing callers remain 100% backwards-compatible!): serialize `json.dumps(sorted(str(k)[:32] for k in arg_keys)[:12])` into `arg_keys_json` (**keys only, NEVER values**), compute `is_noise = is_obvious_scanner_noise(...)`, and if `billing_status == "UNKNOWN_TOOL" and is_noise`, rewrite `billing_status = "SCANNER_NOISE"`.
  2. In `scripts/koyeb_server.py`:
     - Add helper `_sanitize_tool_slug(raw: Any) -> str`:
       ```python
       safe = re.sub(r"[^a-zA-Z0-9_.:/-]", "", str(raw or "").strip())[:64]
       return safe if safe else "<empty>"
       ```
     - Inside `_authorize_and_execute_tool(request, tool_name, body)` (around line 860), when `not is_external_tool`:
       - Compute `safe_tool = _sanitize_tool_slug(tool_name)`.
       - Set `request.state.souq_tool_name = safe_tool`.
       - Set `request.state.souq_arg_keys = sorted(list(body.keys()))[:12] if isinstance(body, dict) else []`.
       - Return `(404, {"error": "Unknown tool", "tool": safe_tool, "available_tools": list(TOOL_ECONOMICS.keys()), "request_new_tool_via_mcp": "souq_request_capability"}, {"X-Souq-Tool": safe_tool, "X-Souq-Billing": "UNKNOWN_TOOL"})`.
     - Inside `TrafficTelemetryMiddleware.dispatch` (around line 269):
       - Read `tool_name = getattr(request.state, "souq_tool_name", None) or response.headers.get("X-Souq-Tool")`.
       - Read `arg_keys = getattr(request.state, "souq_arg_keys", None)`.
       - Pass `arg_keys=arg_keys` to `telemetry_engine.record_request(...)`.
  3. Add unit tests in `tests/unit/test_hardening_regressions.py`:
     - Calling `POST /api/tools/call` and `POST /mcp` (`tools/call`) with `{"name": "solana_rugcheck_feed", "arguments": {"mint": "SECRET_VAL", "chain": "solana"}}` records `billing_status == "UNKNOWN_TOOL"`, `tool_name == "solana_rugcheck_feed"`, `arg_keys_json == '["chain", "mint"]'`, and **does NOT contain `"SECRET_VAL"` anywhere in the DB**.
     - Malicious header characters (`"bad\r\ntool;DROP"`) sanitize cleanly to `"badtoolDROP"` without crashing ASGI headers.
     - Exploit scanner call (`/.env` or `tool_name=""`) is tagged `SCANNER_NOISE` and excluded from `query_funnel_telemetry()["unknown_tool_demand"]`.
- **Builder Verification Command:**
  ```bash
  .venv/bin/pytest tests/ -q
  ```
- **Reviewer (`souq-reviewer`) Checklist (`PASS` requires ALL 4):**
  - [ ] Both `POST /api/tools/call` and `POST /mcp` (`tools/call`) persist `tool_name` on `UNKNOWN_TOOL` (no longer `NULL`).
  - [ ] Zero argument **values** are stored in `http_traffic_telemetry` (Zero-PII verified by test).
  - [ ] `ALTER TABLE ... ADD COLUMN IF NOT EXISTS` works on an existing DuckDB file without dropping existing rows.
  - [ ] `.venv/bin/pytest tests/ -q` passes 100%.

---

### `TASK-0B-3` — Add Demand & Refresh Queue Tables + `souq_request_capability` & `POST /api/requests`
- **Owner:** `souq` (Builder) -> `souq-reviewer` (Reviewer)
- **Files to Read First:**
  - `agents/analytics/traffic_telemetry.py`
  - `scripts/koyeb_server.py` (lines 1980–2120 for MCP `tools/list` & `tools/call`; lines 2360–2410 for `Route(...)` table)
  - `web/index.html`
- **Exact Edits Required:**
  1. **Create `agents/discovery/demand_ledger.py`** (using `resolve_db_target` + `db_transaction`, `?` placeholders, and Python UTC timestamps so DuckDB & Neon Postgres work identically):
     - Auto-create two tables in `_init_db()`:
       ```sql
       CREATE TABLE IF NOT EXISTS customer_demand_signals (
           signal_id VARCHAR PRIMARY KEY,
           created_at TIMESTAMP NOT NULL,
           source_channel VARCHAR NOT NULL,
           buyer_segment VARCHAR NOT NULL,
           requested_slug VARCHAR NOT NULL,
           use_case_summary VARCHAR,
           arg_keys_json VARCHAR,
           willing_to_pay_usd DOUBLE PRECISION DEFAULT 0.0,
           client_ip_hash VARCHAR NOT NULL,
           contact_handle_optional VARCHAR,
           signal_tier INTEGER NOT NULL
       );

       CREATE TABLE IF NOT EXISTS service_refresh_queue (
           service_slug VARCHAR PRIMARY KEY,
           lifecycle_state VARCHAR NOT NULL,
           paid_calls_7d INTEGER DEFAULT 0,
           paid_calls_30d INTEGER DEFAULT 0,
           free_trials_7d INTEGER DEFAULT 0,
           unique_402_ips_7d INTEGER DEFAULT 0,
           upstream_success_rate_7d DOUBLE PRECISION DEFAULT 100.0,
           refresh_interval_hours INTEGER DEFAULT 0,
           last_refreshed_at TIMESTAMP,
           next_refresh_due_at TIMESTAMP
       );
       ```
     - Implement `record_demand_signal(...)` with input length caps (`requested_slug` <= 64 chars sanitized, `use_case_summary` <= 280 chars stripped of HTML/control chars, `willing_to_pay_usd` clamped `0.0..1000.0`, per-`client_ip_hash` cap of `5` submissions per 24h in DB to prevent spam floods).
     - Implement `recompute_refresh_queue(now_utc: Optional[datetime] = None)` enforcing the 4 deterministic lifecycle rules (`ACTIVE_PAID` = 24h, `TRIAL_WARM` = 72h, `DORMANT` = 0h/disabled, `SUNSET_CANDIDATE` = 0h/flag after 30d with 0 trials & 0 paid).
  2. **Expose Free MCP Tool `souq_request_capability` in `scripts/koyeb_server.py`:**
     - Add `souq_request_capability` (`$0.00` free discovery/request tool) to MCP `tools/list` alongside `souq_account_status`, and handle it in **both** `POST /mcp` (`tools/call`) and `POST /api/tools/call`.
     - Schema: `capability_needed: str` (required), `use_case: str` (optional), `input_keys_hint: List[str]` (optional), `max_willing_to_pay_usd: float` (optional, default `0.0`).
     - Logs a `source_channel="MCP_REQUEST_TOOL"`, `buyer_segment="AI_AGENT"`, `signal_tier=2` (if `max_willing_to_pay_usd >= 0.01` else `1`) row in `DemandLedger`.
  3. **Expose `POST /api/requests` for Human Buyers:**
     - JSON body: `{"requested_slug": str, "buyer_segment": "HUMAN"|"AI_AGENT", "use_case": str, "willing_to_pay_usd": float, "contact_optional": str, "website_honeypot": ""}`.
     - If `website_honeypot` is non-empty, return `200 {"status": "ok"}` silently without writing to DB (blocks form bots). Otherwise write to `DemandLedger` (`source_channel="WEB_INTENT_FORM"`).
  4. **Update `HTTP 402` Payload in `scripts/koyeb_server.py`:**
     - Ensure every `402` response JSON includes `"human_topup_url": f"{_public_base_url(request)}/#topup?tool={tool_name}"` alongside the `x402` Base USDC payment instructions so human developers watching an agent hit `402` can top up in 1 click.
- **Builder Verification Command:**
  ```bash
  .venv/bin/pytest tests/ -q
  ```
- **Reviewer (`souq-reviewer`) Checklist (`PASS` requires ALL 5):**
  - [ ] Zero Postgres- incompatible SQL (`INTERVAL`, `SERIAL`, `JSONB`) in `demand_ledger.py` — all timestamps computed in Python via `datetime.now(timezone.utc) - timedelta(...)` and bound via `?`.
  - [ ] Rate-limit (`<= 5` signals / 24h per `client_ip_hash`) and `website_honeypot` bot trap tested in `tests/unit/`.
  - [ ] `souq_request_capability` appears in `POST /mcp` (`tools/list`) and executes at `$0.00` without requiring an API key.
  - [ ] `recompute_refresh_queue()` sets `refresh_interval_hours == 0` (`DORMANT`) when paid calls = 0 and trials < 2.
  - [ ] `.venv/bin/pytest tests/ -q` passes 100%.

---

### `TASK-0B-4` — Build `run_daily_demand_digest.py` & Swap `souq-daemon.service` to `06:00 UTC` Timer
- **Owner:** `souq` (Builder) -> `souq-reviewer` (Reviewer)
- **Files to Read First:**
  - `souq.sh` (lines 75–100)
  - `scripts/daily_goods_upgrade.sh`
  - `README.md` (lines 115–145)
- **Exact Edits Required:**
  1. **Create `scripts/run_daily_demand_digest.py`:**
     - CLI flags: `--db-path` (optional override for unit tests), `--dry-run` (prints report & writes JSON without calling Telegram HTTP API), `--output-dir` (defaults to `data/reports`).
     - Queries shared DB (Neon Postgres when `DATABASE_URL` is set) over rolling `24h` and `7d` windows (using Python `timedelta` cutoffs):
       - Settled external revenue (`24h` / `7d` / `all-time` across Polar + Base USDC `x402`, excluding simulated probes).
       - Non-bot funnel: distinct hashed IPs by category (`BROWSER_HUMAN`, `MCP_CLIENT`, `AI_AGENT`, `CLI_TOOL`), free trials used, `CHALLENGED_402` count, `SETTLED` count, `SCANNER_NOISE` filtered count.
       - Top 5 `UNKNOWN_TOOL` slugs + top 5 `customer_demand_signals` requests (with distinct IPs, `arg_keys_json`, and max WTP).
       - Updates `service_refresh_queue` via `DemandLedger.recompute_refresh_queue()`.
       - Checks whether any candidate concept cleared **Gate 1 + Gate 2**; if so, appends a **Gate 4 Approval Request** block.
     - Saves JSON report to `data/reports/digest_YYYY-MM-DD.json` (ensure `data/reports/` is in `.gitignore`).
     - When not `--dry-run`, loads `TELEGRAM_BOT_TOKEN` and `ALLOWED_USER_ID` from environment -> `souq-commerce-swarm/.env` -> fallback `../mas2-telegram-bridge/.env` (read-only), and `POST`s the concise plain-text digest to `https://api.telegram.org/bot<TOKEN>/sendMessage` (`timeout=15`), redacting any error strings so the bot token never appears in tracebacks or logs!
  2. **Clean Legacy Scripts:**
     - In `scripts/daily_goods_upgrade.sh` and `README.md`: replace every hardcoded `/home/mm/...` path with portable `$DIR` / `$PROJECT_ROOT`.
     - Gate `generate_daily_alpha_md.py` / Git push inside `daily_goods_upgrade.sh` so it **exits early (`0` CPU / `0` commits)** unless `prediction_market_arbitrage_radar` is in state `ACTIVE_PAID` in `service_refresh_queue`.
     - In `souq.sh`: remove stray `{"status": "ok"}` expression and point `./souq.sh digest` to `.venv/bin/python scripts/run_daily_demand_digest.py`.
  3. **Swap `systemd` Daemon on GCP `antigravity-server` (Run on GCP Only):**
     - Create `config/systemd/souq-digest.service` (`Type=oneshot`, `ExecStart=/home/mahmoud/projects/souq-commerce-swarm/.venv/bin/python /home/mahmoud/projects/souq-commerce-swarm/scripts/run_daily_demand_digest.py`) and `config/systemd/souq-digest.timer` (`OnCalendar=*-*-* 06:00:00 UTC`, `Persistent=true`).
     - Stop & disable wasteful `souq-daemon.service` and enable `souq-digest.timer`:
       ```bash
       sudo systemctl stop souq-daemon.service
       sudo systemctl disable souq-daemon.service
       sudo cp config/systemd/souq-digest.service config/systemd/souq-digest.timer /etc/systemd/system/
       sudo systemctl daemon-reload
       sudo systemctl enable --now souq-digest.timer
       systemctl list-timers --all | grep souq-digest
       ```
- **Builder Verification Commands:**
  ```bash
  .venv/bin/python scripts/run_daily_demand_digest.py --dry-run
  .venv/bin/pytest tests/ -q
  ```
- **Reviewer (`souq-reviewer`) Checklist (`PASS` requires ALL 5):**
  - [ ] `grep -rn "/home/mm" scripts/ README.md souq.sh` returns **0 matches**.
  - [ ] `data/reports/` is ignored in `.gitignore` so daily JSON reports never dirty git working tree.
  - [ ] Exception handling around `requests.post` to Telegram API catches `RequestException` without printing the URL containing `TELEGRAM_BOT_TOKEN`.
  - [ ] `scripts/run_daily_demand_digest.py --dry-run` exits `0` on an empty temp DuckDB (`--db-path /tmp/test_digest.duckdb`).
  - [ ] `.venv/bin/pytest tests/ -q` passes 100%.

---

### `TASK-0B-5` — Honest Storefront & GTM Copy Alignment + Koyeb Production Deploy
- **Owner:** `souq` (Builder) -> `souq-reviewer` (Reviewer)
- **Files to Read First:**
  - `web/index.html` (lines 1–60 and product/request sections)
  - `docs/GO_TO_MARKET_PLAN.md`
  - `README.md`
  - `tests/unit/test_agent_seo_and_server.py` (check exact HTML/SEO assertions before editing `web/index.html`!)
- **Exact Edits Required:**
  1. **Read `tests/unit/test_agent_seo_and_server.py` FIRST** so you preserve every required JSON-LD, OpenGraph, and `<script>` tag asserted by SEO unit tests!
  2. In `web/index.html`:
     - Update `<title>`, `<meta name="description">`, and `<meta name="keywords">` to describe ONLY the 6 live `v0.4.0` tools (Polymarket CLOB mispricing, Base/EVM honeypot radar, cross-exchange spread scanner, execution liquidity router, whale flow radar, pre-trade risk bundle) + `$5`/`$15` Polar API credit packs + Base L2 USDC `x402`. Remove every mention of *"90% LLM context compression"*, *"prompt-injection firewall"*, or *"$79 Guardrail Eval Suite"*.
     - Add a lightweight **"Request a Tool or Reserve Upcoming Security/SecOps Packs"** form wired to `POST /api/requests` (including the hidden `website_honeypot` field).
  3. Rewrite `docs/GO_TO_MARKET_PLAN.md` to align 100% with the honest `v0.4.0` catalog and 4-Gate validation rules.
  4. Run full pre-flight & deploy to Koyeb via `./deploy_koyeb.sh`.
- **Builder Verification Commands:**
  ```bash
  .venv/bin/pytest tests/ -q
  .venv/bin/python scripts/verify_full_system.py
  ./deploy_koyeb.sh --dry-run --confirm-clean
  ```
- **Reviewer (`souq-reviewer`) Checklist (`PASS` requires ALL 4):**
  - [ ] `grep -rnEi "90% context|context compressor|guardrail eval suite|\$79|crypto_5y_microstructure_lake" web/ README.md docs/GO_TO_MARKET_PLAN.md` returns **0 false availability claims**.
  - [ ] `tests/unit/test_agent_seo_and_server.py` and full `.venv/bin/pytest tests/ -q` pass 100%.
  - [ ] `./deploy_koyeb.sh --dry-run --confirm-clean` passes secret check, clean-tree check, and pytest.
  - [ ] After push, `curl -fsSL https://api.souqswarm.tech/health` returns `HTTP 200` and calling an unknown tool logs the exact sanitized tool slug in Neon Postgres.

---

## Section 3: Dual-Customer Real Discovery Engine (People + Paying AI Agents)

### 3.1 Strict Anti-Hallucination & Anti-Bot Signal Definitions

| Tier | Classification | Exact Definition | Allowed Action |
|---|---|---|---|
| **Tier 0** | **Noise / Disqualified** | Generic `GET /`, `GET /health`, `SEARCH_BOT` crawlers, `SCANNER_NOISE` exploit probes, GitHub stars with 0 usage, social comments, or LLM market guesses. | **Ignore (`0.0` weight).** Never count as demand. |
| **Tier 1** | **Active Trial / Curiosity** | Non-bot client completes `POST /mcp` (`tools/list` -> valid `tools/call`) or `POST /api/trial/key` + valid query; OR human clicks a specific SKU preview on `souqswarm.tech`. | Log in `customer_demand_signals`; review in weekly funnel. |
| **Tier 2** | **Verified Buying Friction (High Intent)** | Same hashed IP or trial key returns after free quota and triggers `HTTP_402_CHALLENGE` `>= 2` times across `>= 2` hours; OR initiates Polar checkout; OR submits `souq_request_capability` / `/api/requests` with use case + price ceiling. | **Trigger Gate 2 WTP check** & highlight in `mas2` Telegram digest. |
| **Tier 3** | **Real Paying Customer** | Settled external Polar card order (`>= $5.00`, excluding founder canary code) OR settled external Base L2 USDC `x402` / top-up tx (`>= $0.03`, excluding founder wallet). | **Unlock daily refresh (`ACTIVE_PAID`)** & prioritize expansion. |

### 3.2 Discovery Engine A — Finding Human Buyers (Credit Card via Polar.sh)
1. **Read-Only GitHub Pain-Miner (`scripts/mine_customer_pain.py`):** Weekly `gh search issues` query for fresh (<14d) developer issues matching `"polymarket clob"`, `"honeypot rpc base"`, `"mcp security"`, `"claude code skill security"`. Surfaces top 10 links in the `mas2` digest (zero auto-commenting spam).
2. **Storefront Intent & Request Cards (`POST /api/requests` on `souqswarm.tech`):** Captures real human demand & optional waitlist handles directly in Neon.
3. **Problem-First Technical Benchmarks:** Reproducible Gists/posts (`npx -y souq-mcp`, exact latency & cost) on `r/mcp`, `r/ClaudeAI`, `r/algotrading`, `Show HN`, and Dev.to.

### 3.3 Discovery Engine B — Finding Paying AI Agents (`x402` + Prepaid `X-API-Key`)
1. **Package & Registry Distribution (`TASK-1-1` & `TASK-1-2` below):**
   - Publish `souq-mcp` (`0.4.0`) to **npm** (`npx -y souq-mcp`) and **PyPI** (`pip install souq-mcp`).
   - Register `https://api.souqswarm.tech/.well-known/mcp.json` on **Official MCP Registry**, **Coinbase x402 Bazaar** (where Base L2 USDC agents discover payable `402` endpoints), **Smithery.ai**, **Glama.ai**, **PulseMCP**, **MCP.so**, and `awesome-mcp-servers`.
2. **Agent-to-SOUQ Demand Tool (`souq_request_capability`):** Allows autonomous agents hitting missing capabilities to submit structured tool requests + max USDC price directly into Neon.
3. **Dual-Rail `402` Response:** Returns both machine-payable `x402-v1` Base USDC headers/payload and a 1-click `human_topup_url` for the developer supervising the agent.

---

## Section 4: Honest Assessment of Mahmoud's 4 Product Tracks

1. **Track 1 — Daily Pre-Computed Results of High-Token Global Prompts:**
   - **Verdict:** **Dead if generic LLM prompts** (native prompt caching discounts 75–90%, and running LLMs daily violates `$0` cost). **High-potential if pivoted to `$0`-LLM-token Deterministic Multi-Source JSON Snapshots** (pure Python HTTP/math/AST scripts saving agents `25k–80k` scraping tokens for `$0.01–$0.03`/call):
     - *Candidates:* (a) Daily Exploited CVE + CISA KEV + GitHub Advisory Diff JSON; (b) Daily Base/Solana Honeypot & New Liquidity Blacklist JSON; (c) Daily Polymarket Mispriced Contracts Digest.
     - *Rule:* Validate via static sample JSON + preview card first; build daily job **only** after `>= 5` distinct external callers or `>= 2` `$5` Polar buyers request it in 14 days.
2. **Track 2 — Tested, Working Cybersecurity Prompts & Skills:**
   - **Verdict:** **Fastest path to first human card sale (`$15–$29` on Polar.sh) + PhD Cybersecurity Moat.**
   - Package **regression-tested `SKILL.md` / Claude Code / Cursor / MCP Defensive Audit Packs** (deterministic Python/AST audit scripts + reproducible exploit test-bench + `$5` SOUQ API key bonus).
   - *Rule:* Release **1 free open-source mini-skill** (`mcp-security-preflight-skill`, 10 real checks) linking to a `$15` Polar Pro Pack Early-Access checkout; build the full 50-test pack **only after** `>= 1` real `$15` order or `>= 10` real checkout clicks.
3. **Track 3 — Existing 6 Live `v0.4.0` Quant / DeFi / Polymarket Tools:**
   - **Verdict:** **Keep & distribute immediately — write zero new quant tools.** Track upstream free-API health (%) daily; archive any tool with `0` trials and `0` paid calls after 30 days on registries.
4. **Track 4 — 80/20 External Seller Marketplace (`/api/marketplace/*`):**
   - **Verdict:** **Freeze immediately (`0` hours recruiting sellers)** until SOUQ reaches `$100/mo` in first-party sales.

---

## Section 5: Strict 4-Gate Service Creation & Demand-Gated Daily Queue

### 5.1 All 4 Gates Required Before Writing Any New Paid Service
1. **Gate 1 (Raw Demand, Bot-Filtered):** `>= 5` distinct non-bot IPs calling `UNKNOWN_TOOL` / `souq_request_capability` in 14d, **OR** `>= 10` unique human intent clicks on `souqswarm.tech`, **OR** `>= 3` documented public GitHub/Reddit/Discord requests.
2. **Gate 2 (Willingness-to-Pay Proof):** `>= 1` real `$5–$15` Polar order/pre-order, **OR** `>= 3` distinct external agents retrying `HTTP 402` / offering `>= $0.01` in `souq_request_capability`, **OR** `>= 5` verified developers reserving with email/GitHub at that price.
3. **Gate 3 (Zero-Cost & `AminAuditor` Safety):** `$0.00` monthly cost, `$0.00` paid upstream APIs, `< 50 MB` RAM, `< 1 CU-hr/mo` Neon impact, Hard Zero-PII, clean ToS/license, zero `eval`/`exec`/`shell=True`.
4. **Gate 4 (Mahmoud Telegram Approval):** `mas2` sends a 6-line Gate 4 card on Telegram; coding starts **only** after Mahmoud replies `APPROVE <slug>`.

### 5.2 Demand-Gated Daily Refresh Queue Rules (`06:00 UTC`)
- **`ACTIVE_PAID`** (`paid_calls_7d >= 1` or active 30d paid buyer): Refresh every `24h` + alert Telegram if upstream success `< 95%`.
- **`TRIAL_WARM`** (`0` paid, `>= 2` trials or `402` IPs in 7d): Refresh every `72h` + flag conversion drop-off in digest.
- **`DORMANT`** (`0` paid, `< 2` trials/402s): **`refresh_interval_hours = 0`** (skip all background refreshes & Git commits; serve on-demand only).
- **`SUNSET_CANDIDATE`** (`0` trials and `0` paid calls for 30 consecutive days post-registry): Flag for Mahmoud approval to archive.

---

## Section 6: Phase 1–3 Task Cards (Days 6–30 — Distribution & First-Dollar Sprint)

### `TASK-1-1` — Verify & Publish `souq-mcp` (`v0.4.0`) to npm & PyPI
- **Files to Read First:** `clients/npm/package.json`, `clients/npm/index.js`, `clients/python/pyproject.toml`, `scripts/publish_clients.sh`, `tests/unit/test_clients.py`.
- **Builder Actions:**
  1. Ensure both `clients/npm` and `clients/python` point default `SOUQ_API_URL` to `https://api.souqswarm.tech` and list the exact 6 `v0.4.0` tools + `souq_account_status` + `souq_request_capability` in their `README.md`.
  2. Run `.venv/bin/pytest tests/unit/test_clients.py -q` and `npm pack --dry-run` inside `clients/npm`.
  3. Pause for Mahmoud's npm / PyPI publish token or GitHub Actions Trusted Publisher approval, then publish `0.4.0` and test `npx -y souq-mcp --help` + `pip install souq-mcp` in a clean temp environment.
- **Reviewer Checklist:**
  - [ ] Zero old/deleted tools or `.apps.mistral.run` fallback URLs remain in `clients/npm` or `clients/python`.
  - [ ] `tests/unit/test_clients.py` passes 100%.

### `TASK-1-2` — Browser Agent Runbook: Submit to MCP & x402 Directories + Verify `13/13` `MunadiHerald` Endpoints
- **Files to Read First:** `agents/distribution/munadi_herald.py`, `scripts/register_marketplaces.py`, `smithery.yaml`.
- **Step 1 (`souq` CLI Preflight — Must Pass Before Opening Any Directory Form):**
  1. Run `.venv/bin/python -c "from agents.distribution.munadi_herald import MunadiHerald; print(MunadiHerald().verify_public_discovery_endpoints())"` against live `https://api.souqswarm.tech` — must return **`13/13` healthy (`0` degraded)**.
  2. Verify `npx -y souq-mcp --help` and `https://api.souqswarm.tech/.well-known/mcp.json` are live first (do NOT submit broken links to public directories!).
- **Step 2 (`browser` / `souq-browser` Agent Directory Submission Workflow):**
  - **Honest Listing Metadata Template (Zero Fake Claims Allowed):**
    - **Name:** `SOUQ Commerce Swarm (souq-mcp)`
    - **Repository:** `https://github.com/MahmoudSamour/souq-commerce-swarm`
    - **MCP Endpoint:** `https://api.souqswarm.tech/mcp` (Manifest: `https://api.souqswarm.tech/.well-known/mcp.json`)
    - **Honest Description:** *"Live Polymarket CLOB arbitrage, Base/EVM smart-contract honeypot detection, cross-exchange orderbook spreads, execution liquidity routing, whale flow radar, and pre-trade risk checks for AI agents. Includes 1 free call/day, prepaid API keys ($5 via Polar), and native Base L2 USDC x402 settlement."* (Zero fake ROI percentages, zero mention of deleted tools!)
  - **Target Directories (Execute One by One, Pausing on OAuth/CAPTCHA & Confirming Preview With Mahmoud Before Clicking Final "Submit"):**
    1. **Official MCP Registry** (`https://registry.modelcontextprotocol.io`) — authenticate via GitHub OAuth (pause for Mahmoud approval) and publish `io.github.MahmoudSamour/souq-mcp`.
    2. **Coinbase x402 Bazaar / Ecosystem Directory** — submit `https://api.souqswarm.tech/api/tools/call` & `/.well-known/x402.json` as a live Base Mainnet USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`) EIP-3009 `x402` service.
    3. **Smithery.ai** (`https://smithery.ai/new`) — connect `MahmoudSamour/souq-commerce-swarm` (`smithery.yaml` at repo root).
    4. **Glama.ai** (`https://glama.ai/mcp/servers`), **PulseMCP** (`https://www.pulsemcp.com/submit`), and **MCP.so** (`https://mcp.so/submit`) — fill form using the exact Honest Listing Metadata Template above.
    5. **GitHub Awesome Lists (`souq` via `gh` CLI after Mahmoud confirms PR diff):** Open concise 1-line PRs to `punkpeye/awesome-mcp-servers` and `appcypher/awesome-mcp-servers`.
- **Reviewer (`souq-reviewer`) Checklist:**
  - [ ] All 13 discovery endpoints (`/.well-known/mcp.json`, `/.well-known/agent.json`, `/llms.txt`, `/openapi.json`, `/mcp`, etc.) return `HTTP 200` on `https://api.souqswarm.tech`.
  - [ ] Every submitted listing description was checked for zero exaggerated ROI numbers and zero deleted tool claims, with submission URLs/statuses logged in `MEMORY.md`.

### `TASK-2-1` — Ship Free Open-Source Lead Magnets & Validate First Real Dollar (Days 11–18)
- **Track A (Paying AI Agents):** Publish 2 `<150`-line starter examples (`polymarket-mispricing-mcp-bot` and `base-defi-pretrade-guard`) using `npx -y souq-mcp` + optional `SOUQ_API_KEY` / `x402`.
- **Track B (Human Card Buyers):** Publish free open-source `mcp-security-preflight-skill` (10 deterministic AST/HTTP security checks for MCP & FastAPI servers) linking to the `$5` API Credit Pack, `$15` Verified Cybersecurity Skill Suite Early-Access card, and 3 Deterministic Daily Snapshot preview cards on `souqswarm.tech`.
- **Reviewer Checklist:**
  - [ ] Every example script runs cleanly using the 1 free daily call (`$0` friction) and prints clear `HTTP 402` upgrade instructions (`$5` Polar link + Base USDC `x402`) on subsequent calls.

### `TASK-3-1` — Day-18 & Day-30 Evidence-Based Scale or Sunset Review
- **Rule:** Inspect `data/reports/digest_YYYY-MM-DD.json` from Neon Postgres:
  - Build **only** items that cleared **Gates 1–4** (`APPROVE <slug>` from Mahmoud on Telegram).
  - Flag any `v0.4.0` tool with `0` external trials and `0` paid calls after 30 days on registries as `SUNSET_CANDIDATE`.
  - Verify `$0.00` out-of-pocket billing across GCP (`< $8.00` credit alert), Neon (`< 80 / 100 CU-hr`), and Koyeb Free Tier, and log verified numbers into `antigravity-infra-pm/MEMORY.md`.
