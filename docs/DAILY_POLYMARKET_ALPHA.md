# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-18 16:58 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$45,494.86` | Vol: `0.6682` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin reach $48,000 December 14-20? | `one_touch_barrier` | 15.5% | 32.1% | `+1665.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $44,000 on December 20? | `european_expiry` | 85.5% | 74.4% | `-1110.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $48,000 on December 20? | `european_expiry` | 4.5% | 13.5% | `+899.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be above $44,000 on December 21? | `european_expiry` | 79.0% | 70.1% | `-890.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $44,000 on December 19? | `european_expiry` | 91.5% | 82.7% | `-883.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,502.77` | Vol: `0.7118` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,400 December 14-20? | `one_touch_barrier` | 12.5% | 23.9% | `+1137.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum reach $1,600 December 14-20? | `one_touch_barrier` | 17.3% | 27.6% | `+1029.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $3k by December 31, 2027? | `one_touch_barrier` | 30.0% | 21.1% | `-893.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 9.5% | 1.4% | `-809.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 57.0% | 64.5% | `+747.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+6.19` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+8.85` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+5.27` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
