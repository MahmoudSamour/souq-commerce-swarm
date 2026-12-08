# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-08 00:52 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$47,022.15` | Vol: `0.7999` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $46,000 on December 7? | `european_expiry` | 38.0% | 10.3% | `-2772.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $45,000 on December 7? | `european_expiry` | 11.9% | 1.0% | `-1090.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 30.0% | 20.5% | `-954.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $38,000 December 7-13? | `one_touch_barrier` | 12.5% | 4.5% | `-799.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $42,000 on December 11? | `european_expiry` | 84.0% | 91.5% | `+752.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,435.57` | Vol: `0.8305` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,400 on December 7? | `european_expiry` | 29.5% | 8.2% | `-2130.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 88.5% | 98.0% | `+955.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $4k by December 31, 2027? | `one_touch_barrier` | 21.0% | 11.7% | `-931.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 17.0% | 9.0% | `-796.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,200 December 7-13? | `one_touch_barrier` | 18.5% | 10.7% | `-783.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+1.88` | `0.0018%` | `+1.96%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+5.09` | `0.0067%` | `+7.40%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+1.35` | `0.0024%` | `+2.57%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
