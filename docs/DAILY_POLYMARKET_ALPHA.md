# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-17 17:22 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$46,191.77` | Vol: `0.6826` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 52.5% | 89.1% | `+3657.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $48,000 December 14-20? | `one_touch_barrier` | 46.5% | 54.6% | `+815.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $50,000 December 14-20? | `one_touch_barrier` | 14.5% | 22.4% | `+792.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $47,000 on December 17? | `one_touch_barrier` | 40.0% | 47.7% | `+773.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 22.5% | 16.4% | `-606.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,499.84` | Vol: `0.7079` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 51.0% | 66.7% | `+1567.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $3k by December 31, 2027? | `one_touch_barrier` | 35.5% | 20.9% | `-1461.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum reach $1,600 December 14-20? | `one_touch_barrier` | 21.5% | 33.5% | `+1203.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 9.5% | 1.4% | `-813.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by June 30, 2027? | `one_touch_barrier` | 9.0% | 1.0% | `-800.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+6.33` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+7.73` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+10.40` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
