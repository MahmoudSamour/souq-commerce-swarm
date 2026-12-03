# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-03 13:57 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$52,466.20` | Vol: `0.7544` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will the price of Bitcoin be above $54,000 on December 3? | `european_expiry` | 25.5% | 2.1% | `-2338.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $50,000 by December 31, 2026? | `one_touch_barrier` | 71.7% | 88.9% | `+1725.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $45,000 by December 31, 2026? | `one_touch_barrier` | 36.2% | 52.4% | `+1617.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $50,000 on December 3? | `european_expiry` | 83.4% | 99.0% | `+1565.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 37.5% | 52.4% | `+1487.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,546.77` | Vol: `0.7453` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,450 on December 3? | `european_expiry` | 27.5% | 1.9% | `-2554.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum reach $1,650 on December 3? | `one_touch_barrier` | 22.8% | 3.6% | `-1922.0` | `BUY_NO_OVERVALUED` |
| Will the price of Ethereum be above $1,600 on December 3? | `european_expiry` | 17.9% | 1.0% | `-1690.0` | `BUY_NO_OVERVALUED` |
| Will the price of Ethereum be above $1,500 on December 3? | `european_expiry` | 84.4% | 98.5% | `+1418.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,400 on December 3? | `european_expiry` | 13.6% | 1.0% | `-1255.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+15.78` | `0.0100%` | `+10.95%` | `BASIS_SPREAD_DIVERGENCE` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+14.42` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+10.73` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
