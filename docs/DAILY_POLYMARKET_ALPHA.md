# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-11 04:51 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$46,693.29` | Vol: `0.7243` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 29.5% | 18.3% | `-1118.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $32,500 in December? | `one_touch_barrier` | 12.5% | 4.4% | `-809.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $100k by September 30, 2027? | `one_touch_barrier` | 22.5% | 15.0% | `-754.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $45,000 in December? | `one_touch_barrier` | 81.5% | 88.8% | `+732.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $45,000 by December 31, 2026? | `one_touch_barrier` | 81.5% | 88.8% | `+732.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,451.56` | Vol: `0.7691` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum reach $1,500 December 7-13? | `one_touch_barrier` | 49.0% | 61.7% | `+1273.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $6k by June 30, 2027? | `one_touch_barrier` | 11.5% | 1.0% | `-1050.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 December 7-13? | `one_touch_barrier` | 52.5% | 62.5% | `+1004.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 10.5% | 1.9% | `-862.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum reach $1,600 December 7-13? | `one_touch_barrier` | 7.0% | 15.4% | `+845.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+1.87` | `0.0023%` | `+2.55%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+2.34` | `0.0081%` | `+8.90%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+0.86` | `-0.0046%` | `-5.09%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
