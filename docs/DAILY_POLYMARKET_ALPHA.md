# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-19 16:07 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$47,159.99` | Vol: `0.666` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $46,000 on December 19? | `one_touch_barrier` | 17.5% | 33.6% | `+1611.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $48,000 on December 19? | `one_touch_barrier` | 36.5% | 48.4% | `+1193.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $46,000 on December 20? | `european_expiry` | 85.5% | 75.4% | `-1012.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 65.5% | 74.1% | `+860.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 12.5% | 4.8% | `-771.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,561.14` | Vol: `0.7217` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum hit $3k by December 31, 2027? | `one_touch_barrier` | 32.5% | 23.3% | `-923.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 10.5% | 1.8% | `-874.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 36.5% | 44.8% | `+828.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum reach $1,600 on December 19? | `one_touch_barrier` | 30.5% | 37.0% | `+646.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,500 on December 19? | `one_touch_barrier` | 9.0% | 15.3% | `+634.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | unavailable | - | - | - | `UPSTREAM_UNAVAILABLE` |
| `ETH/USDT` | unavailable | - | - | - | `UPSTREAM_UNAVAILABLE` |
| `SOL/USDT` | unavailable | - | - | - | `UPSTREAM_UNAVAILABLE` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
