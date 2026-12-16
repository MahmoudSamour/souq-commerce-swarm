# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-16 20:28 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$43,732.38` | Vol: `0.7535` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $42,500 in December? | `one_touch_barrier` | 82.4% | 90.5% | `+806.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $40,000 by December 31, 2026? | `one_touch_barrier` | 52.9% | 60.9% | `+796.0` | `BUY_YES_UNDERVALUED` |
| Will the price of Bitcoin be greater than $54,000 on December 22? | `european_expiry` | 9.2% | 1.2% | `-792.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $40,000 in December? | `one_touch_barrier` | 53.0% | 60.9% | `+786.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $32,500 in December? | `one_touch_barrier` | 13.5% | 6.3% | `-715.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,352.06` | Vol: `0.796` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,250 by December 31, 2026? | `one_touch_barrier` | 58.5% | 68.1% | `+964.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $3k by December 31, 2027? | `one_touch_barrier` | 27.0% | 18.4% | `-863.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,300 December 14-20? | `one_touch_barrier` | 59.5% | 67.9% | `+839.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $6k by September 30, 2027? | `one_touch_barrier` | 9.5% | 1.6% | `-790.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $6k by December 31, 2027? | `one_touch_barrier` | 10.0% | 2.9% | `-709.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+14.32` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+10.65` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+9.66` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
