# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-25 17:59 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$49,358.89` | Vol: `0.6115` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $49,000 on December 25? | `one_touch_barrier` | 61.0% | 74.3% | `+1330.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $48,000 December 21-27? | `one_touch_barrier` | 47.5% | 59.1% | `+1162.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 27.5% | 16.8% | `-1070.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $48,000 on December 25? | `one_touch_barrier` | 9.5% | 20.1% | `+1063.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $52,000 December 21-27? | `one_touch_barrier` | 18.8% | 29.0% | `+1023.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,569.83` | Vol: `0.6834` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,500 December 21-27? | `one_touch_barrier` | 26.5% | 43.0% | `+1655.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,550 on December 25? | `one_touch_barrier` | 45.0% | 60.7% | `+1571.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Ethereum be above $1,500 on December 27? | `european_expiry` | 92.0% | 81.3% | `-1072.0` | `BUY_NO_OVERVALUED` |
| Will the price of Ethereum be above $1,500 on December 28? | `european_expiry` | 85.0% | 76.2% | `-875.0` | `BUY_NO_OVERVALUED` |
| Will the price of Ethereum be above $1,600 on December 26? | `european_expiry` | 20.5% | 28.9% | `+837.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+1.85` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+0.45` | `-0.0003%` | `-0.32%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `-0.82` | `-0.0044%` | `-4.81%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
