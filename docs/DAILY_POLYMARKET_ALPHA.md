# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-13 03:24 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$47,948.25` | Vol: `0.6771` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin reach $50,000 December 7-13? | `one_touch_barrier` | 10.5% | 24.7% | `+1420.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $46,000 December 7-13? | `one_touch_barrier` | 14.0% | 26.4% | `+1241.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $45,000 by December 31, 2026? | `one_touch_barrier` | 64.5% | 72.8% | `+830.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 64.5% | 72.8% | `+830.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 26.0% | 18.1% | `-789.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,470.09` | Vol: `0.7298` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum reach $1,500 December 7-13? | `one_touch_barrier` | 40.0% | 59.9% | `+1988.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,400 December 7-13? | `one_touch_barrier` | 7.8% | 22.2% | `+1445.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Ethereum be above $1,500 on December 13? | `european_expiry` | 13.0% | 23.9% | `+1087.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $4k by December 31, 2027? | `one_touch_barrier` | 20.5% | 9.9% | `-1057.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 10.0% | 1.5% | `-847.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+0.36` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+1.90` | `0.0074%` | `+8.05%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+2.78` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
