# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-10 01:50 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$48,810.01` | Vol: `0.7269` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $47,000 on December 9? | `european_expiry` | 15.5% | 1.0% | `-1450.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $42,000 December 7-13? | `one_touch_barrier` | 15.0% | 5.6% | `-940.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 29.5% | 20.5% | `-904.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $46,000 on December 10? | `european_expiry` | 89.1% | 97.5% | `+835.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be less than $46,000 on December 10? | `european_expiry` | 10.2% | 2.5% | `-765.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,469.16` | Vol: `0.7981` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum hit $3k by December 31, 2027? | `one_touch_barrier` | 31.5% | 22.2% | `-931.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $4k by December 31, 2027? | `one_touch_barrier` | 20.5% | 11.6% | `-889.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 79.0% | 87.2% | `+816.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $4k by June 30, 2027? | `one_touch_barrier` | 13.0% | 5.3% | `-774.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 16.5% | 8.8% | `-766.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `-0.62` | `-0.0040%` | `-4.41%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+6.40` | `-0.0095%` | `-10.39%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `-2.98` | `0.0013%` | `+1.39%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
