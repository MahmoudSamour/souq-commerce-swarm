# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-01 00:28 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$59,246.00` | Vol: `0.5247` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $55,000 by December 31, 2026? | `one_touch_barrier` | 56.5% | 66.5% | `+999.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 15.0% | 6.0% | `-903.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin reach $60,000 in November? | `one_touch_barrier` | 36.5% | 28.9% | `-760.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $150k by September 30, 2027? | `one_touch_barrier` | 9.5% | 3.6% | `-593.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $150k by June 30, 2027? | `one_touch_barrier` | 7.0% | 1.4% | `-560.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,654.01` | Vol: `0.6369` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,500 by December 31, 2026? | `one_touch_barrier` | 52.0% | 65.1% | `+1309.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 8.5% | 1.5% | `-704.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by December 31, 2027? | `one_touch_barrier` | 9.5% | 2.8% | `-672.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,250 by December 31, 2026? | `one_touch_barrier` | 21.5% | 15.2% | `-628.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,000 by December 31, 2026? | `one_touch_barrier` | 7.1% | 1.0% | `-610.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+7.09` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+5.99` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+10.57` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
