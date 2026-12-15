# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-15 08:59 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$44,561.11` | Vol: `0.7431` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $43,000 on December 15? | `european_expiry` | 41.5% | 16.1% | `-2543.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $42,000 on December 15? | `european_expiry` | 21.5% | 4.9% | `-1661.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $41,000 on December 15? | `european_expiry` | 11.5% | 1.0% | `-1050.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 27.0% | 16.7% | `-1029.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $46,000 on December 15? | `european_expiry` | 17.5% | 7.6% | `-989.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,367.70` | Vol: `0.7897` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,350 on December 15? | `european_expiry` | 68.5% | 37.1% | `-3142.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by December 31, 2027? | `one_touch_barrier` | 21.0% | 2.9% | `-1805.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,300 on December 15? | `european_expiry` | 23.5% | 9.1% | `-1436.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $3k by December 31, 2027? | `one_touch_barrier` | 30.5% | 18.8% | `-1175.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 11.0% | 1.6% | `-937.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+3.57` | `0.0011%` | `+1.25%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+2.19` | `0.0088%` | `+9.59%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+3.97` | `0.0042%` | `+4.56%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
