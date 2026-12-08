# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-08 22:40 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$47,492.38` | Vol: `0.7565` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 31.0% | 20.0% | `-1105.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $30,000 by December 31, 2026? | `one_touch_barrier` | 8.8% | 2.0% | `-674.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $100k by September 30, 2027? | `one_touch_barrier` | 23.5% | 16.8% | `-673.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $150k by September 30, 2027? | `one_touch_barrier` | 11.5% | 4.8% | `-667.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 77.5% | 84.0% | `+651.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,433.96` | Vol: `0.8034` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum hit $6k by June 30, 2027? | `one_touch_barrier` | 10.0% | 1.0% | `-900.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 89.1% | 97.5% | `+843.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,000 by December 31, 2026? | `one_touch_barrier` | 17.2% | 9.1% | `-805.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,000 in December? | `one_touch_barrier` | 17.1% | 9.1% | `-800.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 9.5% | 2.2% | `-729.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+3.50` | `0.0019%` | `+2.12%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+3.07` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+3.84` | `0.0022%` | `+2.36%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
