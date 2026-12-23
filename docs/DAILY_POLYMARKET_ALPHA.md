# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-23 18:18 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$46,838.98` | Vol: `0.6393` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $44,000 December 21-27? | `one_touch_barrier` | 25.5% | 39.1% | `+1358.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $46,000 on December 23? | `one_touch_barrier` | 29.5% | 42.6% | `+1308.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 28.0% | 15.4% | `-1258.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin reach $50,000 December 21-27? | `one_touch_barrier` | 21.5% | 34.1% | `+1257.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $46,000 December 21-27? | `one_touch_barrier` | 73.0% | 81.9% | `+892.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,510.62` | Vol: `0.7139` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,400 December 21-27? | `one_touch_barrier` | 21.5% | 35.1% | `+1362.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum reach $1,600 December 21-27? | `one_touch_barrier` | 32.5% | 44.6% | `+1212.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 41.5% | 51.2% | `+972.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Ethereum be above $1,400 on December 27? | `european_expiry` | 92.5% | 84.0% | `-853.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum reach $1,550 on December 23? | `one_touch_barrier` | 21.5% | 30.0% | `+847.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+10.89` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+8.47` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+6.09` | `-0.0100%` | `-10.93%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
