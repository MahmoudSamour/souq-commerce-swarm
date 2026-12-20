#!/usr/bin/env python3
"""
SOUQ // Daily Demand, Funnel & Revenue Digest (06:00 UTC)
Queries the shared DuckDB/PostgreSQL store using Python UTC timedelta cutoffs
and '?' placeholders, updates service_refresh_queue via DemandLedger, saves
data/reports/digest_YYYY-MM-DD.json, and optionally posts a concise digest
to Telegram without ever exposing TELEGRAM_BOT_TOKEN in logs or tracebacks.
"""

import argparse
import json
import logging
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests
from dotenv import dotenv_values

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from agents.discovery.demand_ledger import DemandLedger  # noqa: E402
from agents.treasury.db_backend import db_transaction, resolve_db_target  # noqa: E402

logger = logging.getLogger("souq.daily_digest")

_PAID_BILLING_STATUSES = (
    "PAID_SETTLED",
    "PAID_PREPAID_CREDIT",
    "PAID_X402_EIP3009",
    "PAID_SETTLEMENT",
)
_TRIAL_BILLING_STATUSES = ("FREE_TRIAL", "FREE_TRIAL_EVALUATION")
_CLIENT_CATEGORIES = ("BROWSER_HUMAN", "MCP_CLIENT", "AI_AGENT", "CLI_TOOL")


def _table_exists(con: Any, table_name: str) -> bool:
    try:
        row = con.execute(
            "SELECT COUNT(*) FROM information_schema.tables WHERE table_name = ?",
            (table_name,),
        ).fetchone()
        return bool(row and int(row[0]) > 0)
    except Exception:
        return False


def _safe_int(con: Any, sql: str, params: Tuple[Any, ...] = ()) -> int:
    try:
        row = con.execute(sql, params).fetchone()
        return int(row[0]) if row and row[0] is not None else 0
    except Exception:
        return 0


def _safe_float(con: Any, sql: str, params: Tuple[Any, ...] = ()) -> float:
    try:
        row = con.execute(sql, params).fetchone()
        return round(float(row[0]), 4) if row and row[0] is not None else 0.0
    except Exception:
        return 0.0


def _safe_rows(con: Any, sql: str, params: Tuple[Any, ...] = ()) -> List[Tuple[Any, ...]]:
    try:
        return list(con.execute(sql, params).fetchall())
    except Exception:
        return []


def _query_revenue(
    con: Any, cutoff_24h: datetime, cutoff_7d: datetime
) -> Dict[str, Any]:
    x402_filter = (
        "COALESCE(is_simulated, FALSE) = FALSE "
        "AND COALESCE(LOWER(tx_hash), '') NOT LIKE 'sim-%'"
    )
    polar_filter = (
        "COALESCE(LOWER(order_id), '') NOT LIKE 'sim_%' "
        "AND COALESCE(LOWER(order_id), '') NOT LIKE 'canary_%' "
        "AND COALESCE(LOWER(sku), '') NOT LIKE 'sim_%'"
    )

    has_crypto = _table_exists(con, "crypto_receipts")
    has_polar = _table_exists(con, "polar_checkout_claims")

    x402_24h = 0.0 if not has_crypto else _safe_float(
        con,
        f"SELECT COALESCE(SUM(amount_usd), 0.0) FROM crypto_receipts WHERE {x402_filter} AND timestamp_utc >= ?",
        (cutoff_24h,),
    )
    x402_7d = 0.0 if not has_crypto else _safe_float(
        con,
        f"SELECT COALESCE(SUM(amount_usd), 0.0) FROM crypto_receipts WHERE {x402_filter} AND timestamp_utc >= ?",
        (cutoff_7d,),
    )
    x402_all = 0.0 if not has_crypto else _safe_float(
        con,
        f"SELECT COALESCE(SUM(amount_usd), 0.0) FROM crypto_receipts WHERE {x402_filter}",
    )

    polar_24h = 0.0 if not has_polar else _safe_float(
        con,
        f"SELECT COALESCE(SUM(COALESCE(amount_cents, 0)) / 100.0, 0.0) FROM polar_checkout_claims WHERE {polar_filter} AND created_at >= ?",
        (cutoff_24h,),
    )
    polar_7d = 0.0 if not has_polar else _safe_float(
        con,
        f"SELECT COALESCE(SUM(COALESCE(amount_cents, 0)) / 100.0, 0.0) FROM polar_checkout_claims WHERE {polar_filter} AND created_at >= ?",
        (cutoff_7d,),
    )
    polar_all = 0.0 if not has_polar else _safe_float(
        con,
        f"SELECT COALESCE(SUM(COALESCE(amount_cents, 0)) / 100.0, 0.0) FROM polar_checkout_claims WHERE {polar_filter}",
    )

    return {
        "x402_24h_usd": round(x402_24h, 4),
        "x402_7d_usd": round(x402_7d, 4),
        "x402_all_time_usd": round(x402_all, 4),
        "polar_24h_usd": round(polar_24h, 4),
        "polar_7d_usd": round(polar_7d, 4),
        "polar_all_time_usd": round(polar_all, 4),
        "total_24h": round(x402_24h + polar_24h, 4),
        "total_7d": round(x402_7d + polar_7d, 4),
        "total_all_time": round(x402_all + polar_all, 4),
    }


def _query_funnel(con: Any, cutoff: datetime) -> Dict[str, Any]:
    if not _table_exists(con, "http_traffic_telemetry"):
        return {
            "distinct_ips_by_category": {cat: 0 for cat in _CLIENT_CATEGORIES},
            "free_trials_used": 0,
            "challenged_402": 0,
            "settled": 0,
            "scanner_noise_filtered": 0,
        }
    by_category: Dict[str, int] = {}
    for cat in _CLIENT_CATEGORIES:
        by_category[cat] = _safe_int(
            con,
            """
            SELECT COUNT(DISTINCT client_ip_hash)
            FROM http_traffic_telemetry
            WHERE COALESCE(is_scanner_noise, FALSE) = FALSE
              AND client_category = ?
              AND timestamp_utc >= ?
            """,
            (cat, cutoff),
        )

    free_trials_used = _safe_int(
        con,
        """
        SELECT COUNT(*)
        FROM http_traffic_telemetry
        WHERE COALESCE(is_scanner_noise, FALSE) = FALSE
          AND billing_status IN (?, ?)
          AND timestamp_utc >= ?
        """,
        (*_TRIAL_BILLING_STATUSES, cutoff),
    )
    challenged_402 = _safe_int(
        con,
        """
        SELECT COUNT(*)
        FROM http_traffic_telemetry
        WHERE COALESCE(is_scanner_noise, FALSE) = FALSE
          AND billing_status = 'HTTP_402_CHALLENGE'
          AND timestamp_utc >= ?
        """,
        (cutoff,),
    )
    settled = _safe_int(
        con,
        """
        SELECT COUNT(*)
        FROM http_traffic_telemetry
        WHERE COALESCE(is_scanner_noise, FALSE) = FALSE
          AND billing_status IN (?, ?, ?, ?)
          AND timestamp_utc >= ?
        """,
        (*_PAID_BILLING_STATUSES, cutoff),
    )
    scanner_noise_filtered = _safe_int(
        con,
        """
        SELECT COUNT(*)
        FROM http_traffic_telemetry
        WHERE (COALESCE(is_scanner_noise, FALSE) = TRUE OR billing_status = 'SCANNER_NOISE')
          AND timestamp_utc >= ?
        """,
        (cutoff,),
    )

    return {
        "distinct_ips_by_category": by_category,
        "free_trials_used": free_trials_used,
        "challenged_402": challenged_402,
        "settled": settled,
        "scanner_noise_filtered": scanner_noise_filtered,
    }


def _query_top_unknown_tools(con: Any, cutoff_7d: datetime) -> List[Dict[str, Any]]:
    if not _table_exists(con, "http_traffic_telemetry"):
        return []
    rows = _safe_rows(
        con,
        """
        SELECT COALESCE(NULLIF(tool_name, ''), endpoint) AS slug,
               COUNT(DISTINCT client_ip_hash) AS distinct_ips,
               COUNT(*) AS calls
        FROM http_traffic_telemetry
        WHERE billing_status = 'UNKNOWN_TOOL'
          AND COALESCE(is_scanner_noise, FALSE) = FALSE
          AND timestamp_utc >= ?
        GROUP BY 1
        ORDER BY distinct_ips DESC, calls DESC
        LIMIT 5
        """,
        (cutoff_7d,),
    )
    return [
        {"slug": str(r[0]), "distinct_ips": int(r[1]), "calls": int(r[2])}
        for r in rows
    ]


def _query_top_demand_signals(con: Any, cutoff_14d: datetime) -> List[Dict[str, Any]]:
    if not _table_exists(con, "customer_demand_signals"):
        return []
    rows = _safe_rows(
        con,
        """
        SELECT requested_slug,
               COUNT(DISTINCT client_ip_hash) AS distinct_ips,
               COUNT(*) AS signals_count,
               MAX(COALESCE(willing_to_pay_usd, 0.0)) AS max_wtp_usd
        FROM customer_demand_signals
        WHERE created_at >= ?
        GROUP BY requested_slug
        ORDER BY distinct_ips DESC, max_wtp_usd DESC, signals_count DESC
        LIMIT 5
        """,
        (cutoff_14d,),
    )
    results: List[Dict[str, Any]] = []
    for r in rows:
        slug = str(r[0])
        arg_rows = _safe_rows(
            con,
            """
            SELECT arg_keys_json
            FROM customer_demand_signals
            WHERE requested_slug = ? AND arg_keys_json IS NOT NULL
            ORDER BY created_at DESC
            LIMIT 1
            """,
            (slug,),
        )
        arg_keys_json = arg_rows[0][0] if arg_rows else None
        results.append(
            {
                "requested_slug": slug,
                "distinct_ips": int(r[1]),
                "signals_count": int(r[2]),
                "max_wtp_usd": round(float(r[3] or 0.0), 4),
                "arg_keys_json": arg_keys_json,
            }
        )
    return results


def _evaluate_gate4_candidates(con: Any, cutoff_14d: datetime) -> List[Dict[str, Any]]:
    has_sig = _table_exists(con, "customer_demand_signals")
    has_tel = _table_exists(con, "http_traffic_telemetry")
    has_polar = _table_exists(con, "polar_checkout_claims")
    sig_slugs = [] if not has_sig else [
        str(r[0])
        for r in _safe_rows(
            con,
            "SELECT DISTINCT requested_slug FROM customer_demand_signals WHERE created_at >= ?",
            (cutoff_14d,),
        )
    ]
    unk_slugs = [] if not has_tel else [
        str(r[0])
        for r in _safe_rows(
            con,
            """
            SELECT DISTINCT COALESCE(NULLIF(tool_name, ''), endpoint)
            FROM http_traffic_telemetry
            WHERE billing_status = 'UNKNOWN_TOOL'
              AND COALESCE(is_scanner_noise, FALSE) = FALSE
              AND timestamp_utc >= ?
            """,
            (cutoff_14d,),
        )
    ]
    candidates = list(dict.fromkeys([*sig_slugs, *unk_slugs]))
    approved_for_gate4: List[Dict[str, Any]] = []

    for slug in candidates:
        unknown_ips_14d = 0 if not has_tel else _safe_int(
            con,
            """
            SELECT COUNT(DISTINCT client_ip_hash)
            FROM http_traffic_telemetry
            WHERE billing_status = 'UNKNOWN_TOOL'
              AND COALESCE(is_scanner_noise, FALSE) = FALSE
              AND COALESCE(NULLIF(tool_name, ''), endpoint) = ?
              AND timestamp_utc >= ?
            """,
            (slug, cutoff_14d),
        )
        signal_ips_14d = 0 if not has_sig else _safe_int(
            con,
            """
            SELECT COUNT(DISTINCT client_ip_hash)
            FROM customer_demand_signals
            WHERE requested_slug = ? AND created_at >= ?
            """,
            (slug, cutoff_14d),
        )
        gate_1 = (unknown_ips_14d >= 5) or (signal_ips_14d >= 5)
        if not gate_1:
            continue

        wtp_signal_ips_14d = 0 if not has_sig else _safe_int(
            con,
            """
            SELECT COUNT(DISTINCT client_ip_hash)
            FROM customer_demand_signals
            WHERE requested_slug = ?
              AND COALESCE(willing_to_pay_usd, 0.0) >= 0.01
              AND created_at >= ?
            """,
            (slug, cutoff_14d),
        )
        retry_402_ips_14d = 0 if not has_tel else _safe_int(
            con,
            """
            SELECT COUNT(DISTINCT client_ip_hash)
            FROM http_traffic_telemetry
            WHERE tool_name = ?
              AND billing_status = 'HTTP_402_CHALLENGE'
              AND COALESCE(is_scanner_noise, FALSE) = FALSE
              AND timestamp_utc >= ?
            """,
            (slug, cutoff_14d),
        )
        polar_orders_14d = 0 if not has_polar else _safe_int(
            con,
            """
            SELECT COUNT(*)
            FROM polar_checkout_claims
            WHERE sku = ?
              AND COALESCE(amount_cents, 0) >= 500
              AND COALESCE(LOWER(order_id), '') NOT LIKE 'sim_%'
              AND COALESCE(LOWER(order_id), '') NOT LIKE 'canary_%'
              AND created_at >= ?
            """,
            (slug, cutoff_14d),
        )
        gate_2 = (polar_orders_14d >= 1) or (wtp_signal_ips_14d >= 3) or (retry_402_ips_14d >= 3)
        if gate_1 and gate_2:
            approved_for_gate4.append(
                {
                    "slug": slug,
                    "distinct_unknown_ips_14d": unknown_ips_14d,
                    "distinct_signal_ips_14d": signal_ips_14d,
                    "wtp_signal_ips_14d": wtp_signal_ips_14d,
                    "retry_402_ips_14d": retry_402_ips_14d,
                    "polar_orders_14d": polar_orders_14d,
                }
            )
    return approved_for_gate4


def _load_telegram_credentials() -> Tuple[Optional[str], Optional[str]]:
    env_candidates = [
        os.path.join(PROJECT_ROOT, ".env"),
        os.path.abspath(os.path.join(PROJECT_ROOT, "..", "mas2-telegram-bridge", ".env")),
    ]
    merged: Dict[str, str] = {}
    for path in env_candidates:
        if os.path.isfile(path):
            vals = dotenv_values(path)
            for k, v in vals.items():
                if k and v and k not in merged:
                    merged[k] = str(v).strip()

    token = (os.getenv("TELEGRAM_BOT_TOKEN") or merged.get("TELEGRAM_BOT_TOKEN") or "").strip() or None
    chat_id = (os.getenv("ALLOWED_USER_ID") or merged.get("ALLOWED_USER_ID") or "").strip() or None
    return token, chat_id


def _format_digest_text(report: Dict[str, Any]) -> str:
    rev = report["revenue"]
    f24 = report["funnel_24h"]
    f7 = report["funnel_7d"]
    cats24 = f24["distinct_ips_by_category"]
    queue_counts: Dict[str, int] = {}
    for svc in report.get("refresh_queue", {}).get("services", {}).values():
        st = svc.get("lifecycle_state", "DORMANT")
        queue_counts[st] = queue_counts.get(st, 0) + 1

    lines = [
        f"SOUQ Daily Demand & Revenue Digest ({report['date_utc']})",
        f"Revenue: 24h=${rev['total_24h']:.2f} | 7d=${rev['total_7d']:.2f} | All=${rev['total_all_time']:.2f}",
        f"  (x402=${rev['x402_all_time_usd']:.2f}, Polar=${rev['polar_all_time_usd']:.2f})",
        (
            f"Funnel 24h (non-bot IPs, UA-based, UNVERIFIED as human): BrowserLike={cats24['BROWSER_HUMAN']} "
            f"MCP={cats24['MCP_CLIENT']} Agent={cats24['AI_AGENT']} CLI={cats24['CLI_TOOL']} | "
            f"Trials={f24['free_trials_used']} 402={f24['challenged_402']} "
            f"Settled={f24['settled']} Noise={f24['scanner_noise_filtered']}"
        ),
        (
            f"Funnel 7d: Trials={f7['free_trials_used']} 402={f7['challenged_402']} "
            f"Settled={f7['settled']} Noise={f7['scanner_noise_filtered']}"
        ),
        f"Refresh Queue: {queue_counts or {'DORMANT': 0}}",
    ]

    unk = report.get("top_unknown_tools_7d", [])
    if unk:
        lines.append("Top UNKNOWN_TOOL (7d): " + ", ".join(f"{u['slug']}({u['distinct_ips']} IPs)" for u in unk))
    else:
        lines.append("Top UNKNOWN_TOOL (7d): NONE")

    reqs = report.get("top_demand_signals_14d", [])
    if reqs:
        lines.append(
            "Top Demand Signals (14d): "
            + ", ".join(f"{r['requested_slug']}({r['distinct_ips']} IPs, maxWTP=${r['max_wtp_usd']:.2f})" for r in reqs)
        )
    else:
        lines.append("Top Demand Signals (14d): NONE")

    g4 = report.get("gate4_approval_requests", [])
    if g4:
        lines.append("Gate 4 Approval Request:")
        for c in g4:
            lines.append(
                f"  - {c['slug']}: unkIPs={c['distinct_unknown_ips_14d']} sigIPs={c['distinct_signal_ips_14d']} "
                f"wtpIPs={c['wtp_signal_ips_14d']} 402IPs={c['retry_402_ips_14d']} polar={c['polar_orders_14d']} "
                f"-> Reply: APPROVE {c['slug']}"
            )
    else:
        lines.append("Gate 4 Approval Request: NONE")

    return "\n".join(lines)


def _send_telegram(text: str, token: str, chat_id: str) -> bool:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    try:
        resp = requests.post(
            url,
            json={"chat_id": chat_id, "text": text},
            timeout=15,
        )
        if resp.status_code != 200:
            logger.warning("Telegram API returned HTTP %s", resp.status_code)
            return False
        return True
    except requests.RequestException as exc:
        # Never print or log the URL containing TELEGRAM_BOT_TOKEN.
        logger.warning("Telegram delivery failed (%s)", type(exc).__name__)
        return False


def generate_digest(
    db_path: str = "data/souq_treasury_lake.duckdb",
    output_dir: str = "data/reports",
    dry_run: bool = False,
    now_utc: Optional[datetime] = None,
) -> Dict[str, Any]:
    now = now_utc.astimezone(timezone.utc) if now_utc else datetime.now(timezone.utc)
    cutoff_24h = now - timedelta(hours=24)
    cutoff_7d = now - timedelta(days=7)
    cutoff_14d = now - timedelta(days=14)

    ledger = DemandLedger(db_path=db_path)
    refresh_queue = ledger.recompute_refresh_queue(now_utc=now)
    db_target, is_postgres = resolve_db_target(db_path)

    with db_transaction(db_target, read_only=True) as con:
        revenue = _query_revenue(con, cutoff_24h, cutoff_7d)
        funnel_24h = _query_funnel(con, cutoff_24h)
        funnel_7d = _query_funnel(con, cutoff_7d)
        top_unknown_tools_7d = _query_top_unknown_tools(con, cutoff_7d)
        top_demand_signals_14d = _query_top_demand_signals(con, cutoff_14d)
        gate4_candidates = _evaluate_gate4_candidates(con, cutoff_14d)

    report: Dict[str, Any] = {
        "generated_at_utc": now.isoformat(),
        "date_utc": now.strftime("%Y-%m-%d"),
        "backend": "postgres" if is_postgres else "duckdb",
        "revenue": revenue,
        "funnel_24h": funnel_24h,
        "funnel_7d": funnel_7d,
        "top_unknown_tools_7d": top_unknown_tools_7d,
        "top_demand_signals_14d": top_demand_signals_14d,
        "refresh_queue": refresh_queue,
        "gate4_approval_requests": gate4_candidates,
    }

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    report_path = out_dir / f"digest_{report['date_utc']}.json"
    report_path.write_text(json.dumps(report, indent=2, default=str) + "\n", encoding="utf-8")

    digest_text = _format_digest_text(report)
    print(digest_text)
    print(f"Saved JSON report: {report_path}")

    if not dry_run:
        token, chat_id = _load_telegram_credentials()
        if token and chat_id:
            sent = _send_telegram(digest_text, token, chat_id)
            print(f"Telegram delivery: {'OK' if sent else 'FAILED'}")
        else:
            print("Telegram delivery: SKIPPED (missing TELEGRAM_BOT_TOKEN or ALLOWED_USER_ID)")

    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="SOUQ Daily Demand & Revenue Digest")
    parser.add_argument(
        "--db-path",
        default="data/souq_treasury_lake.duckdb",
        help="Optional DuckDB path override (defaults to shared Neon/DuckDB target)",
    )
    parser.add_argument(
        "--output-dir",
        default="data/reports",
        help="Directory for digest_YYYY-MM-DD.json output",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print digest & write JSON without calling Telegram HTTP API",
    )
    args = parser.parse_args()
    generate_digest(
        db_path=args.db_path,
        output_dir=args.output_dir,
        dry_run=args.dry_run,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
