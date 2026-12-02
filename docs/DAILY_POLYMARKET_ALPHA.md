# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-02 09:34 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$59,792.13` | Vol: `0.4606` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin dip to $59,000 on December 2? | `european_expiry` | 54.5% | 27.2% | `-2735.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $58,000 on December 2? | `european_expiry` | 21.5% | 8.1% | `-1337.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 13.5% | 4.0% | `-954.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin reach $61,000 on December 2? | `one_touch_barrier` | 43.5% | 35.3% | `-816.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $100k by June 30, 2027? | `one_touch_barrier` | 19.5% | 11.6% | `-786.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,670.23` | Vol: `0.5915` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,650 on December 2? | `european_expiry` | 62.0% | 33.5% | `-2853.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,500 by December 31, 2026? | `one_touch_barrier` | 45.0% | 56.6% | `+1170.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,600 November 30-December 6? | `one_touch_barrier` | 43.5% | 54.4% | `+1086.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 16.5% | 6.9% | `-964.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,500 in December? | `one_touch_barrier` | 47.5% | 56.6% | `+915.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+8.68` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+7.60` | `-0.0029%` | `-3.15%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+7.03` | `0.0096%` | `+10.52%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
