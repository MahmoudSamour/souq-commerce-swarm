# Daily Live Polymarket & Crypto Funding Alpha Snapshot

> **Auto-updated:** `2026-12-02 04:00 UTC` via [`souq-mcp`](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground) (5 free calls/day, no signup).
> Run live in Claude/Cursor with `npx -y souq-mcp` or test in the [browser sandbox](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground).

## 1. Polymarket vs Deribit DVOL Black-Scholes Discrepancies

### BTC (Spot: `$59,775.95` | Vol: `0.4743` via `BTC_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Bitcoin hit $150k by December 31, 2027? | `one_touch_barrier` | 13.5% | 4.4% | `-908.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin dip to $57,500 in December? | `one_touch_barrier` | 72.5% | 80.7% | `+819.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin dip to $58,000 November 30-December 6? | `one_touch_barrier` | 52.5% | 60.0% | `+750.0` | `BUY_YES_UNDERVALUED` |
| Will Bitcoin hit $150k by September 30, 2027? | `one_touch_barrier` | 9.5% | 2.4% | `-711.0` | `BUY_NO_OVERVALUED` |
| Will Bitcoin hit $100k by June 30, 2027? | `one_touch_barrier` | 19.5% | 12.5% | `-702.0` | `BUY_NO_OVERVALUED` |

### ETH (Spot: `$1,662.94` | Vol: `0.5905` via `ETH_DVOL`)

| Market | Type | Poly Odds | Model Prob | Edge (bps) | Signal |
|---|---|---|---|---|---|
| Will Ethereum dip to $1,500 by December 31, 2026? | `one_touch_barrier` | 46.1% | 58.5% | `+1246.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum dip to $1,600 November 30-December 6? | `one_touch_barrier` | 48.5% | 59.6% | `+1109.0` | `BUY_YES_UNDERVALUED` |
| Will Ethereum hit $3k by September 30, 2027? | `one_touch_barrier` | 30.5% | 19.5% | `-1101.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum hit $4k by September 30, 2027? | `one_touch_barrier` | 17.5% | 6.7% | `-1079.0` | `BUY_NO_OVERVALUED` |
| Will Ethereum dip to $1,500 in December? | `one_touch_barrier` | 49.0% | 58.5% | `+951.0` | `BUY_YES_UNDERVALUED` |

## 2. Spot vs Perpetual Basis & Delta-Neutral Funding APR

| Pair | Sources | Basis (bps) | 8h Funding | Annualized APR | Regime |
|---|---|---|---|---|---|
| `BTC/USDT` | `coinbase_exchange+hyperliquid` | `+8.71` | `0.0100%` | `+10.95%` | `EQUILIBRIUM_LOW_SPREAD` |
| `ETH/USDT` | `coinbase_exchange+hyperliquid` | `+6.98` | `0.0076%` | `+8.34%` | `EQUILIBRIUM_LOW_SPREAD` |
| `SOL/USDT` | `coinbase_exchange+hyperliquid` | `+8.16` | `0.0077%` | `+8.48%` | `EQUILIBRIUM_LOW_SPREAD` |

---

- **Test 5 free calls/day:** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground](https://written-emera-arapython-bf7436a4.apps.mistral.run/#playground)
- **Prepaid $5 API Key (~250 calls, Card or Base USDC):** [https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup](https://written-emera-arapython-bf7436a4.apps.mistral.run/#topup)
- **MCP Quickstart:** `npx -y souq-mcp`
