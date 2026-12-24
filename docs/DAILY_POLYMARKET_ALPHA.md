# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-24 17:58 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$49,550.22` | Vol: `0.6418` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin reach $52,000 December 21-27? | `one_touch_barrier` | 31.1% | 42.6% | `+1146.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $48,000 December 21-27? | `one_touch_barrier` | 52.0% | 62.8% | `+1082.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $48,000 on December 27? | `european_expiry` | 80.5% | 70.1% | `-1040.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $46,000 December 21-27? | `one_touch_barrier` | 15.5% | 24.4% | `+889.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $48,000 on December 28? | `european_expiry` | 76.0% | 67.3% | `-866.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,571.12` | Vol: `0.7184` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,500 December 21-27? | `one_touch_barrier` | 35.0% | 52.6% | `+1765.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Ethereum be above $1,500 on December 27? | `european_expiry` | 86.0% | 75.5% | `-1053.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,500 in December? | `one_touch_barrier` | 58.5% | 68.3% | `+978.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Ethereum be above $1,500 on December 28? | `european_expiry` | 81.5% | 72.2% | `-932.0` | `BUY_NO_OVERVALUED` |
| Will the price of Ethereum be above $1,500 on December 26? | `european_expiry` | 89.5% | 80.5% | `-904.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `-0.45` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+3.06` | `0.0092%` | `+10.12%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+4.10` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
