# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-22 18:24 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$45,037.14` | Vol: `0.6412` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 25.5% | 13.8% | `-1166.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin reach $48,000 December 21-27? | `one_touch_barrier` | 30.0% | 39.8% | `+984.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 12.0% | 3.5% | `-848.0` | `BUY_NO_OVERVALUED` |
| Will the price of Bitcoin be above $44,000 on December 27? | `european_expiry` | 69.5% | 61.2% | `-835.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $42,500 in December? | `one_touch_barrier` | 52.5% | 60.2% | `+766.0` | `BUY_YES_UNDERVALUED` |

### ETH (Spot: `$1,462.18` | Vol: `0.7113` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,400 December 21-27? | `one_touch_barrier` | 54.0% | 64.2% | `+1021.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 9.5% | 1.2% | `-831.0` | `BUY_NO_OVERVALUED` |
| Will the price of Ethereum be above $1,400 on December 27? | `european_expiry` | 76.5% | 68.8% | `-767.0` | `BUY_NO_OVERVALUED` |
| Will the price of Ethereum be above $1,400 on December 26? | `european_expiry` | 78.5% | 71.2% | `-735.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 13.5% | 6.2% | `-729.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+9.96` | `-0.0002%` | `-0.23%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+8.34` | `-0.0016%` | `-1.76%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+5.79` | `0.0027%` | `+2.91%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
