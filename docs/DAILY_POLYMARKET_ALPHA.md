# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-21 20:29 UTC` via [`souq-mcp`](https://api.souqswarm.tech/#playground) (1 free call/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://api.souqswarm.tech/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$44,554.87` | Vol: `0.6667` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $44,000 on December 21? | `one_touch_barrier` | 36.5% | 54.9% | `+1843.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $42,500 in December? | `one_touch_barrier` | 59.6% | 70.7% | `+1111.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $100k by December 31, 2027? | `one_touch_barrier` | 24.5% | 14.3% | `-1022.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $44,000 December 21-27? | `one_touch_barrier` | 82.0% | 91.4% | `+944.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 12.0% | 3.9% | `-811.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,463.62` | Vol: `0.744` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,450 on December 21? | `one_touch_barrier` | 36.0% | 69.2% | `+3320.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,400 December 21-27? | `one_touch_barrier` | 55.0% | 68.0% | `+1305.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,400 in December? | `one_touch_barrier` | 65.5% | 76.2% | `+1075.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $3k by December 31, 2027? | `one_touch_barrier` | 30.0% | 20.5% | `-949.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum reach $1,500 in December? | `one_touch_barrier` | 88.5% | 80.4% | `-812.0` | `BUY_NO_OVERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+6.31` | `-0.0010%` | `-1.14%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+4.65` | `0.0035%` | `+3.81%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+9.68` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 1 free call/day:** [https://api.souqswarm.tech/#playground](https://api.souqswarm.tech/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://api.souqswarm.tech/#topup](https://api.souqswarm.tech/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
