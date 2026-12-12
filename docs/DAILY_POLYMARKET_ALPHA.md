# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-12 04:38 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$47,529.34` | Vol: `0.6912` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $46,000 December 7-13? | `one_touch_barrier` | 31.5% | 53.7% | `+2224.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $50,000 December 7-13? | `one_touch_barrier` | 12.5% | 31.3% | `+1881.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $46,000 on December 13? | `european_expiry` | 91.5% | 76.3% | `-1515.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $48,000 on December 12? | `european_expiry` | 24.5% | 34.8% | `+1026.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $50,000 on December 13? | `european_expiry` | 2.9% | 12.3% | `+940.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,458.38` | Vol: `0.7481` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,400 December 7-13? | `one_touch_barrier` | 24.8% | 47.6% | `+2286.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum reach $1,500 December 7-13? | `one_touch_barrier` | 42.5% | 59.6% | `+1710.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Ethereum be above $1,400 on December 13? | `european_expiry` | 95.0% | 79.6% | `-1536.0` | `BUY_NO_OVERVALUED` |
| Will the price of Ethereum be above $1,500 on December 12? | `european_expiry` | 3.4% | 15.4% | `+1208.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Ethereum be above $1,500 on December 13? | `european_expiry` | 16.5% | 27.3% | `+1076.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+4.35` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+2.33` | `0.0083%` | `+9.14%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+4.92` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
