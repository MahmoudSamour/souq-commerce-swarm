# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-04 19:57 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$48,704.30` | Vol: `0.8056` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $48,000 on December 4? | `european_expiry` | 62.0% | 29.1% | `-3286.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $47,000 on December 4? | `european_expiry` | 30.5% | 8.7% | `-2179.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $45,000 by December 31, 2026? | `one_touch_barrier` | 61.0% | 79.2% | `+1827.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 62.5% | 79.2% | `+1672.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $46,000 on December 4? | `european_expiry` | 15.8% | 1.4% | `-1441.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,548.14` | Vol: `0.7599` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,500 on December 4? | `european_expiry` | 26.5% | 10.1% | `-1644.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,500 in December? | `one_touch_barrier` | 78.5% | 94.9% | `+1640.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Ethereum be above $1,100 on December 11? | `european_expiry` | 86.0% | 99.0% | `+1300.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,000 by December 31, 2026? | `one_touch_barrier` | 14.3% | 4.4% | `-988.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 59.5% | 69.2% | `+975.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+20.88` | `0.0100%` | `+10.95%` | `BASIS_SPREAD_DIVERGENCE` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+16.54` | `0.0100%` | `+10.95%` | `BASIS_SPREAD_DIVERGENCE` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+15.61` | `0.0100%` | `+10.95%` | `BASIS_SPREAD_DIVERGENCE` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
