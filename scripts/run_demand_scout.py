#!/usr/bin/env python3
"""
SOUQ // Daily Demand Scout (read-only, $0 spend).

Reads two PUBLIC sources and reports only what they actually show:
  1. x402 Bazaar discovery catalog (Coinbase CDP facilitator): competing paid
     services, their USDC prices and 30-day call/payer stats per SOUQ category.
  2. GitHub issue search: public requests that look like a buyer asking for a tool.

Rules: no invented scores, no scraping behind logins, no posting or messaging.
Missing/failed source -> reported as UNVERIFIED, never filled in.
Output: data/reports/scout_YYYY-MM-DD.json and an optional Telegram summary.
"""
import argparse
import json
import os
import re
import statistics
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import requests

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BAZAAR_URL = "https://api.cdp.coinbase.com/platform/v2/x402/discovery/resources"
USDC_DECIMALS = 6  # Base USDC (0x8335...2913)

# Buckets mirror SOUQ's six catalog categories. Keyword match on resource URL + description.
BUCKETS: Dict[str, List[str]] = {
    "prediction_market": ["polymarket", "prediction market", "kalshi"],
    "token_security": ["honeypot", "rug pull", "rugpull", "token security", "contract audit", "scam token"],
    "arbitrage": ["arbitrage", "basis spread", "funding rate"],
    "execution_routing": ["liquidity", "slippage", "swap route", "dex route", "order routing"],
    "whale_flow": ["whale", "smart money", "wallet flow"],
    "pretrade_risk": ["pre-trade", "pretrade", "risk score", "risk check"],
}

# GitHub queries that tend to surface buyers (not sellers listing their own servers).
PAIN_QUERIES = [
    'is there an MCP server for polymarket in:title,body type:issue',
    'looking for tool honeypot token check agent in:title,body type:issue',
    'agent needs cross-exchange arbitrage data api in:title,body type:issue',
    'MCP tool whale wallet tracking request in:title,body type:issue',
]
SUPPLY_TITLE = re.compile(r"\b(add|listing|submission|submit|register|release|v\d)\b", re.I)
# Auto-generated digest/trending issues are not buyers asking for a tool.
DIGEST_TITLE = re.compile(r"(trend|daily|digest|weekly|newsletter|radar|日报|周报|\b20\d\d-\d\d-\d\d\b)", re.I)


def fetch_bazaar(max_pages: int, page_size: int = 100) -> Dict[str, Any]:
    items: List[Dict[str, Any]] = []
    total: Optional[int] = None
    error: Optional[str] = None
    for page in range(max_pages):
        try:
            r = requests.get(BAZAAR_URL, params={"limit": page_size, "offset": page * page_size}, timeout=30)
            r.raise_for_status()
            data = r.json()
        except Exception as exc:  # network, HTTP, JSON
            error = f"{type(exc).__name__} on page {page}"
            break
        batch = data.get("items") or []
        total = (data.get("pagination") or {}).get("total", total)
        items.extend(batch)
        if len(batch) < page_size:
            break
        time.sleep(0.5)
    return {"items": items, "catalog_total": total, "error": error}


def price_usdc(item: Dict[str, Any]) -> Optional[float]:
    for acc in item.get("accepts") or []:
        try:
            return int(acc["amount"]) / 10 ** USDC_DECIMALS
        except (KeyError, ValueError, TypeError):
            continue
    return None


def suspect_wash(calls: int, payers: int) -> bool:
    """Heuristic only: ~one payer per call at volume looks like sybil/test traffic."""
    return calls >= 500 and payers >= 0.95 * calls


def summarize_bazaar(fetched: Dict[str, Any]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for bucket, words in BUCKETS.items():
        rows = []
        for it in fetched["items"]:
            text = f"{it.get('resource', '')} {it.get('description', '')}".lower()
            if any(w in text for w in words):
                q = it.get("quality") or {}
                rows.append({
                    "resource": it.get("resource"),
                    "price_usdc": price_usdc(it),
                    "calls_30d": int(q.get("l30DaysTotalCalls") or 0),
                    "payers_30d": int(q.get("l30DaysUniquePayers") or 0),
                })
        prices = [r["price_usdc"] for r in rows if r["price_usdc"] is not None]
        clean = [r for r in rows if not suspect_wash(r["calls_30d"], r["payers_30d"])]
        out[bucket] = {
            "listings": len(rows),
            "median_price_usdc": round(statistics.median(prices), 4) if prices else None,
            "calls_30d_all": sum(r["calls_30d"] for r in rows),
            "calls_30d_excl_suspected_wash": sum(r["calls_30d"] for r in clean),
            "suspected_wash_listings": len(rows) - len(clean),
            "top": sorted(rows, key=lambda r: r["calls_30d"], reverse=True)[:3],
        }
    return out


def fetch_pain(days: int = 30) -> Dict[str, Any]:
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    since = (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%d")
    seen: Dict[str, Dict[str, Any]] = {}
    errors: List[str] = []
    for q in PAIN_QUERIES:
        try:
            r = requests.get("https://api.github.com/search/issues", headers=headers, timeout=30,
                             params={"q": f"{q} created:>{since}", "per_page": 20, "sort": "created"})
            r.raise_for_status()
        except Exception as exc:
            errors.append(f"{type(exc).__name__}: {q[:30]}")
            continue
        for it in r.json().get("items", []):
            title = it.get("title", "")
            if SUPPLY_TITLE.search(title) or DIGEST_TITLE.search(title):
                continue  # sellers' listings and bot digests, not buyer demand
            if (it.get("user") or {}).get("type") != "User":
                continue  # skip bot-authored issues
            seen.setdefault(it["html_url"], {"url": it["html_url"], "title": title[:120],
                                             "created": it.get("created_at"), "query": q[:40]})
        time.sleep(2.5)  # unauthenticated search limit is ~10 req/min
    return {"candidates": list(seen.values()), "errors": errors,
            "note": "Candidates only. A human must read each before counting it as demand."}


def render_text(report: Dict[str, Any]) -> str:
    b, p = report["bazaar"], report["github_pain"]
    lines = [f"SOUQ Demand Scout ({report['date_utc']}) — public sources only"]
    if report["bazaar_error"]:
        lines.append(f"Bazaar: UNVERIFIED ({report['bazaar_error']})")
    lines.append(f"Bazaar scanned {report['bazaar_items_scanned']} of {report['bazaar_catalog_total']} listings")
    for name, s in b.items():
        lines.append(f"- {name}: listings={s['listings']} median=${s['median_price_usdc']} "
                     f"calls30d={s['calls_30d_excl_suspected_wash']} (wash-suspect listings={s['suspected_wash_listings']})")
    lines.append(f"GitHub buyer-request candidates (30d, unreviewed): {len(p['candidates'])}"
                 + (f" | errors={len(p['errors'])}" if p["errors"] else ""))
    lines.append("Our inbound capability requests: see digest (this scout does not read them).")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-pages", type=int, default=30, help="Bazaar pages of 100 (default 30)")
    ap.add_argument("--telegram", action="store_true")
    args = ap.parse_args()

    fetched = fetch_bazaar(args.max_pages)
    report = {
        "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "bazaar_catalog_total": fetched["catalog_total"],
        "bazaar_items_scanned": len(fetched["items"]),
        "bazaar_error": fetched["error"],
        "bazaar": summarize_bazaar(fetched),
        "github_pain": fetch_pain(),
    }
    out_dir = PROJECT_ROOT / "data" / "reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"scout_{report['date_utc']}.json"
    path.write_text(json.dumps(report, indent=2))
    text = render_text(report)
    print(text)

    if args.telegram:
        sys.path.insert(0, str(PROJECT_ROOT / "scripts"))
        from run_daily_demand_digest import _load_telegram_credentials, _send_telegram
        token, chat = _load_telegram_credentials()
        if token and chat:
            _send_telegram(text, token, chat)
        else:
            print("Telegram credentials not found; skipped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
