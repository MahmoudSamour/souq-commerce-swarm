# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-06 19:33 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$46,076.05` | Vol: `0.9426` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $44,000 November 30-December 6? | `one_touch_barrier` | 31.5% | 13.8% | `-1768.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $46,000 on December 13? | `european_expiry` | 31.0% | 48.2% | `+1719.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $48,000 November 30-December 6? | `one_touch_barrier` | 34.5% | 18.0% | `-1652.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $40,000 on December 13? | `european_expiry` | 69.0% | 84.9% | `+1594.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin reach $48,000 on December 6? | `one_touch_barrier` | 33.0% | 18.0% | `-1502.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,437.51` | Vol: `0.9056` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 65.0% | 99.0% | `+3400.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,350 on December 6? | `european_expiry` | 14.5% | 1.8% | `-1275.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum reach $1,500 on December 6? | `one_touch_barrier` | 26.0% | 14.7% | `-1131.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum reach $1,500 November 30-December 6? | `one_touch_barrier` | 25.5% | 14.7% | `-1081.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 November 30-December 6? | `one_touch_barrier` | 47.0% | 37.9% | `-911.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+6.72` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+4.10` | `-0.0040%` | `-4.38%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+1.13` | `0.0029%` | `+3.18%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
