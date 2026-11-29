# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-11-29 04:00 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$59,214.74` | Vol: `0.5475` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $55,000 by December 31, 2026? | `one_touch_barrier` | 58.5% | 69.6% | `+1111.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $58,000 November 23-29? | `one_touch_barrier` | 37.5% | 48.4% | `+1095.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $58,000 on November 29? | `european_expiry` | 92.5% | 83.6% | `-898.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 15.5% | 6.8% | `-871.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $60,000 on November 29? | `european_expiry` | 18.5% | 26.3% | `+784.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,640.99` | Vol: `0.6641` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,500 by December 31, 2026? | `one_touch_barrier` | 58.6% | 71.1% | `+1258.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,600 November 23-29? | `one_touch_barrier` | 39.0% | 48.4% | `+942.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $4k by December 31, 2027? | `one_touch_barrier` | 21.0% | 11.9% | `-914.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $3k by September 30, 2027? | `one_touch_barrier` | 30.5% | 21.7% | `-879.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 17.5% | 8.8% | `-872.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+4.10` | `-0.0006%` | `-0.60%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+5.55` | `0.0080%` | `+8.77%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+4.41` | `-0.0075%` | `-8.24%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
