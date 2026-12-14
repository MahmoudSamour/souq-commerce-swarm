# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-14 02:44 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$47,806.04` | Vol: `0.6567` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 26.5% | 17.3% | `-922.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 64.5% | 72.2% | `+769.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $55,000 in December? | `one_touch_barrier` | 24.0% | 30.9% | `+693.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by June 30, 2027? | `one_touch_barrier` | 8.0% | 1.1% | `-692.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $45,000 by December 31, 2026? | `one_touch_barrier` | 65.5% | 72.2% | `+669.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,484.03` | Vol: `0.7055` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum hit $4k by December 31, 2027? | `one_touch_barrier` | 20.5% | 9.5% | `-1097.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $3k by December 31, 2027? | `one_touch_barrier` | 31.0% | 20.4% | `-1059.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 15.5% | 6.7% | `-880.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 67.7% | 75.9% | `+825.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,000 by December 31, 2026? | `one_touch_barrier` | 8.2% | 1.4% | `-677.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+1.67` | `-0.0069%` | `-7.53%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+3.17` | `-0.0039%` | `-4.28%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+1.56` | `0.0066%` | `+7.23%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
