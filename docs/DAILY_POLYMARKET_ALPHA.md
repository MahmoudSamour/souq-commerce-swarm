# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-05 19:36 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$43,211.48` | Vol: `1.0108` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $40,000 November 30-December 6? | `one_touch_barrier` | 40.8% | 22.6% | `-1811.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $40,000 by December 31, 2026? | `one_touch_barrier` | 69.8% | 87.3% | `+1747.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $38,000 November 30-December 6? | `one_touch_barrier` | 21.5% | 4.2% | `-1728.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $40,000 on December 5? | `european_expiry` | 18.0% | 1.0% | `-1699.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin reach $46,000 November 30-December 6? | `one_touch_barrier` | 46.5% | 30.3% | `-1624.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,315.57` | Vol: `1.0839` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum reach $1,500 November 30-December 6? | `one_touch_barrier` | 34.5% | 4.6% | `-2987.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,300 in December? | `one_touch_barrier` | 74.0% | 99.0% | `+2500.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,300 November 30-December 6? | `one_touch_barrier` | 64.5% | 88.3% | `+2380.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,200 November 30-December 6? | `one_touch_barrier` | 33.9% | 17.9% | `-1595.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,200 on December 5? | `european_expiry` | 16.9% | 1.0% | `-1585.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+17.25` | `0.0100%` | `+10.95%` | `BASIS_SPREAD_DIVERGENCE` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+11.63` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+10.73` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
