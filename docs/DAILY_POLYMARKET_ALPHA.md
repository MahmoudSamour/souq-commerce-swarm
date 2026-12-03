# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-03 04:00 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$59,287.09` | Vol: `0.5022` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $58,000 November 30-December 6? | `one_touch_barrier` | 58.5% | 69.0% | `+1053.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 14.5% | 5.2% | `-934.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $55,000 by December 31, 2026? | `one_touch_barrier` | 53.5% | 62.8% | `+932.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $62,000 November 30-December 6? | `one_touch_barrier` | 30.5% | 38.8% | `+827.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 31.5% | 24.2% | `-729.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,660.91` | Vol: `0.5968` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,600 November 30-December 6? | `one_touch_barrier` | 44.0% | 56.8% | `+1276.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 16.5% | 6.9% | `-965.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $4k by December 31, 2027? | `one_touch_barrier` | 19.5% | 9.9% | `-959.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $3k by September 30, 2027? | `one_touch_barrier` | 29.0% | 19.6% | `-936.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,500 by December 31, 2026? | `one_touch_barrier` | 49.6% | 58.8% | `+910.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+9.43` | `0.0089%` | `+9.79%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+12.58` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+6.74` | `-0.0085%` | `-9.31%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
