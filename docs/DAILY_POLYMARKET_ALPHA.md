# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-01 21:55 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$60,289.17` | Vol: `0.4791` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $60,000 on December 1? | `european_expiry` | 60.5% | 36.2% | `-2426.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $57,500 in December? | `one_touch_barrier` | 66.5% | 76.3% | `+982.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 14.5% | 4.8% | `-973.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $58,000 November 30-December 6? | `one_touch_barrier` | 43.5% | 51.3% | `+784.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $60,000 November 30-December 6? | `one_touch_barrier` | 87.5% | 94.8% | `+725.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,676.84` | Vol: `0.6033` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum reach $1,700 in December? | `one_touch_barrier` | 66.0% | 88.5% | `+2252.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum reach $1,700 November 30-December 6? | `one_touch_barrier` | 62.5% | 82.9% | `+2038.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,500 by December 31, 2026? | `one_touch_barrier` | 44.4% | 56.5% | `+1207.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 17.5% | 7.4% | `-1012.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,500 in December? | `one_touch_barrier` | 46.5% | 56.5% | `+997.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+6.77` | `0.0072%` | `+7.92%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+4.71` | `0.0018%` | `+1.94%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+6.84` | `0.0065%` | `+7.09%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
