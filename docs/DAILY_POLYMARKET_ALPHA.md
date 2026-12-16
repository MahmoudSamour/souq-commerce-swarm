# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-16 05:17 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$44,975.43` | Vol: `0.7185` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $45,000 on December 16? | `european_expiry` | 98.1% | 51.2% | `-4690.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $44,000 on December 16? | `european_expiry` | 55.5% | 28.4% | `-2708.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $43,000 on December 16? | `european_expiry` | 26.5% | 11.8% | `-1470.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $42,000 on December 16? | `european_expiry` | 12.5% | 3.5% | `-901.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $44,000 on December 22? | `european_expiry` | 65.0% | 57.5% | `-749.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,406.92` | Vol: `0.7461` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,400 on December 16? | `european_expiry` | 89.5% | 45.6% | `-4390.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,350 on December 16? | `european_expiry` | 25.0% | 14.8% | `-1023.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by June 30, 2027? | `one_touch_barrier` | 10.5% | 1.0% | `-950.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 10.5% | 1.4% | `-912.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by December 31, 2027? | `one_touch_barrier` | 11.5% | 2.6% | `-887.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+9.02` | `0.0021%` | `+2.32%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+9.81` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+7.69` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
