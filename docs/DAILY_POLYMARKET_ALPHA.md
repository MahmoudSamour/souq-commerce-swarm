# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-20 16:24 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$46,442.35` | Vol: `0.6993` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 75.5% | 83.9% | `+839.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 13.0% | 5.2% | `-777.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 24.5% | 17.1% | `-742.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $42,500 in December? | `one_touch_barrier` | 43.5% | 50.7% | `+726.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $35,000 in December? | `one_touch_barrier` | 7.5% | 2.6% | `-490.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,536.63` | Vol: `0.7601` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum reach $1,600 on December 20? | `one_touch_barrier` | 24.0% | 15.5% | `-846.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum reach $1,600 December 14-20? | `one_touch_barrier` | 23.0% | 15.5% | `-746.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,450 on December 20? | `one_touch_barrier` | 10.5% | 4.4% | `-606.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,100 in December? | `one_touch_barrier` | 7.5% | 1.6% | `-594.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,500 December 14-20? | `one_touch_barrier` | 46.5% | 40.7% | `-578.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+3.59` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+3.06` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `-0.67` | `0.0088%` | `+9.63%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
