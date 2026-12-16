"""
SOUQ // Empirical Customer Demand Ledger & Demand-Gated Refresh Queue
Stores human & agent capability requests, enforces per-IP anti-spam caps,
and computes deterministic lifecycle states for the 06:00 UTC refresh queue.
"""

import html
import json
import logging
import math
import re
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

from agents.core.catalog_manifest import CANONICAL_TOOLS
from agents.treasury.db_backend import (
    db_transaction,
    ensure_parent_dir,
    resolve_db_target,
)

logger = logging.getLogger("souq.demand_ledger")

MAX_SIGNALS_PER_IP_24H = 5
MAX_SLUG_LEN = 64
MAX_USE_CASE_LEN = 280
MAX_CONTACT_LEN = 120
MAX_WTP_USD = 1000.0

_HTML_TAG_RE = re.compile(r"<[^>]+>")
_CTRL_CHAR_RE = re.compile(r"[\x00-\x1f\x7f]")
_WHITESPACE_RE = re.compile(r"\s+")
_SLUG_SAFE_RE = re.compile(r"[^a-zA-Z0-9_.:/-]")
_KEY_SAFE_RE = re.compile(r"[^a-zA-Z0-9_.:-]")

_PAID_BILLING_STATUSES = (
    "PAID_SETTLED",
    "PAID_PREPAID_CREDIT",
    "PAID_X402_EIP3009",
    "PAID_SETTLEMENT",
)
_TRIAL_BILLING_STATUSES = (
    "FREE_TRIAL",
    "FREE_TRIAL_EVALUATION",
)


def _utc_now(now_utc: Optional[datetime] = None) -> datetime:
    if now_utc is None:
        return datetime.now(timezone.utc)
    if now_utc.tzinfo is None:
        return now_utc.replace(tzinfo=timezone.utc)
    return now_utc.astimezone(timezone.utc)


def _coerce_utc(val: Any) -> Optional[datetime]:
    if val is None:
        return None
    if isinstance(val, datetime):
        return val.replace(tzinfo=timezone.utc) if val.tzinfo is None else val.astimezone(timezone.utc)
    if isinstance(val, str):
        try:
            dt = datetime.fromisoformat(val.replace("Z", "+00:00"))
            return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)
        except ValueError:
            return None
    return None


def sanitize_slug(raw: Any) -> str:
    cleaned = _SLUG_SAFE_RE.sub("", str(raw or "").strip())[:MAX_SLUG_LEN]
    return cleaned if cleaned else "unspecified"


def sanitize_text(raw: Any, max_len: int = MAX_USE_CASE_LEN) -> str:
    text = html.unescape(str(raw or ""))
    text = _HTML_TAG_RE.sub(" ", text)
    text = _CTRL_CHAR_RE.sub(" ", text)
    text = _WHITESPACE_RE.sub(" ", text).strip()
    return text[:max_len]


def clamp_wtp_usd(raw: Any) -> float:
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return 0.0
    if math.isnan(val) or math.isinf(val):
        return 0.0
    return round(max(0.0, min(MAX_WTP_USD, val)), 4)


def sanitize_arg_keys(raw: Any) -> List[str]:
    if not isinstance(raw, (list, tuple)):
        return []
    keys: List[str] = []
    for item in raw:
        k = _KEY_SAFE_RE.sub("", str(item or "").strip())[:32]
        if k and k not in keys:
            keys.append(k)
        if len(keys) >= 12:
            break
    return keys


class DemandLedger:
    """
    DuckDB + PostgreSQL compatible store for customer_demand_signals and service_refresh_queue.
    All timestamps are computed in Python (UTC) and bound with '?' placeholders.
    """

    def __init__(self, db_path: str = "data/souq_treasury_lake.duckdb"):
        self.db_path = db_path
        self.db_target, self.is_postgres = resolve_db_target(db_path)
        if not self.is_postgres:
            ensure_parent_dir(self.db_target)
        self._init_db()

    def _init_db(self) -> None:
        with db_transaction(self.db_target, read_only=False) as con:
            con.execute(
                """
                CREATE TABLE IF NOT EXISTS customer_demand_signals (
                    signal_id VARCHAR PRIMARY KEY,
                    created_at TIMESTAMP NOT NULL,
                    source_channel VARCHAR NOT NULL,
                    buyer_segment VARCHAR NOT NULL,
                    requested_slug VARCHAR NOT NULL,
                    use_case_summary VARCHAR,
                    arg_keys_json VARCHAR,
                    willing_to_pay_usd DOUBLE PRECISION DEFAULT 0.0,
                    client_ip_hash VARCHAR NOT NULL,
                    contact_handle_optional VARCHAR,
                    signal_tier INTEGER NOT NULL
                );
                """
            )
            con.execute(
                """
                CREATE TABLE IF NOT EXISTS service_refresh_queue (
                    service_slug VARCHAR PRIMARY KEY,
                    lifecycle_state VARCHAR NOT NULL,
                    paid_calls_7d INTEGER DEFAULT 0,
                    paid_calls_30d INTEGER DEFAULT 0,
                    free_trials_7d INTEGER DEFAULT 0,
                    unique_402_ips_7d INTEGER DEFAULT 0,
                    upstream_success_rate_7d DOUBLE PRECISION DEFAULT 100.0,
                    refresh_interval_hours INTEGER DEFAULT 0,
                    last_refreshed_at TIMESTAMP,
                    next_refresh_due_at TIMESTAMP
                );
                """
            )

    def record_demand_signal(
        self,
        *,
        source_channel: str,
        buyer_segment: str,
        requested_slug: str,
        client_ip_hash: str,
        use_case_summary: str = "",
        arg_keys: Optional[List[str]] = None,
        willing_to_pay_usd: float = 0.0,
        contact_handle_optional: Optional[str] = None,
        signal_tier: Optional[int] = None,
        now_utc: Optional[datetime] = None,
    ) -> Dict[str, Any]:
        now = _utc_now(now_utc)
        cutoff_24h = now - timedelta(hours=24)

        ip_hash = sanitize_slug(client_ip_hash or "anon_unknown")
        slug = sanitize_slug(requested_slug)
        summary = sanitize_text(use_case_summary, MAX_USE_CASE_LEN)
        contact = sanitize_text(contact_handle_optional, MAX_CONTACT_LEN) if contact_handle_optional else None
        contact = contact or None
        wtp = clamp_wtp_usd(willing_to_pay_usd)
        clean_keys = sanitize_arg_keys(arg_keys)
        arg_keys_json = json.dumps(clean_keys) if clean_keys else None

        channel = sanitize_slug(source_channel).upper()
        segment = sanitize_slug(buyer_segment).upper()
        tier = int(signal_tier) if signal_tier is not None else (2 if wtp >= 0.01 else 1)

        with db_transaction(self.db_target, read_only=False) as con:
            row = con.execute(
                """
                SELECT COUNT(*)
                FROM customer_demand_signals
                WHERE client_ip_hash = ? AND created_at >= ?
                """,
                (ip_hash, cutoff_24h),
            ).fetchone()
            recent_count = int(row[0]) if row else 0
            if recent_count >= MAX_SIGNALS_PER_IP_24H:
                return {
                    "status": "rate_limited",
                    "accepted": False,
                    "reason": "rate_limit_exceeded",
                    "limit_24h": MAX_SIGNALS_PER_IP_24H,
                    "submissions_24h": recent_count,
                }

            signal_id = f"SIG-{uuid.uuid4().hex[:12].upper()}"
            con.execute(
                """
                INSERT INTO customer_demand_signals (
                    signal_id, created_at, source_channel, buyer_segment,
                    requested_slug, use_case_summary, arg_keys_json,
                    willing_to_pay_usd, client_ip_hash, contact_handle_optional,
                    signal_tier
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    signal_id,
                    now,
                    channel,
                    segment,
                    slug,
                    summary,
                    arg_keys_json,
                    wtp,
                    ip_hash,
                    contact,
                    tier,
                ),
            )

        return {
            "status": "recorded",
            "accepted": True,
            "signal_id": signal_id,
            "requested_slug": slug,
            "willing_to_pay_usd": wtp,
            "signal_tier": tier,
        }

    def _table_exists(self, con: Any, table_name: str) -> bool:
        try:
            row = con.execute(
                "SELECT COUNT(*) FROM information_schema.tables WHERE table_name = ?",
                (table_name,),
            ).fetchone()
            return bool(row and int(row[0]) > 0)
        except Exception:
            return False

    def _safe_scalar(self, con: Any, sql: str, params: tuple) -> int:
        try:
            row = con.execute(sql, params).fetchone()
            return int(row[0]) if row and row[0] is not None else 0
        except Exception:
            return 0

    def _safe_ts(self, con: Any, sql: str, params: tuple) -> Optional[datetime]:
        try:
            row = con.execute(sql, params).fetchone()
            return _coerce_utc(row[0]) if row else None
        except Exception:
            return None

    def recompute_refresh_queue(self, now_utc: Optional[datetime] = None) -> Dict[str, Any]:
        """
        Evaluates 7d and 30d demand/payment signals per canonical service and updates
        service_refresh_queue with deterministic lifecycle states:
        - ACTIVE_PAID (24h)
        - TRIAL_WARM (72h)
        - DORMANT (0h)
        - SUNSET_CANDIDATE (0h after 30d with 0 trials and 0 paid calls)
        """
        now = _utc_now(now_utc)
        cutoff_7d = now - timedelta(days=7)
        cutoff_30d = now - timedelta(days=30)

        results: Dict[str, Dict[str, Any]] = {}
        with db_transaction(self.db_target, read_only=False) as con:
            has_telemetry = self._table_exists(con, "http_traffic_telemetry")
            has_negotiations = self._table_exists(con, "a2a_negotiations")
            existing_rows = con.execute(
                "SELECT service_slug, last_refreshed_at FROM service_refresh_queue"
            ).fetchall()
            existing_map = {r[0]: _coerce_utc(r[1]) for r in existing_rows}

            slugs = list(dict.fromkeys([*CANONICAL_TOOLS.keys(), *existing_map.keys()]))
            for slug in slugs:
                paid_tel_7d = 0 if not has_telemetry else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM http_traffic_telemetry
                    WHERE tool_name = ?
                      AND COALESCE(is_scanner_noise, FALSE) = FALSE
                      AND billing_status IN (?, ?, ?, ?)
                      AND timestamp_utc >= ?
                    """,
                    (slug, *_PAID_BILLING_STATUSES, cutoff_7d),
                )
                paid_tel_30d = 0 if not has_telemetry else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM http_traffic_telemetry
                    WHERE tool_name = ?
                      AND COALESCE(is_scanner_noise, FALSE) = FALSE
                      AND billing_status IN (?, ?, ?, ?)
                      AND timestamp_utc >= ?
                    """,
                    (slug, *_PAID_BILLING_STATUSES, cutoff_30d),
                )
                paid_neg_7d = 0 if not has_negotiations else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM a2a_negotiations
                    WHERE tool_requested = ?
                      AND outcome = 'SETTLED'
                      AND COALESCE(settled_price_usd, 0) > 0
                      AND payment_protocol != 'simulated_probe'
                      AND timestamp_utc >= ?
                    """,
                    (slug, cutoff_7d),
                )
                paid_neg_30d = 0 if not has_negotiations else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM a2a_negotiations
                    WHERE tool_requested = ?
                      AND outcome = 'SETTLED'
                      AND COALESCE(settled_price_usd, 0) > 0
                      AND payment_protocol != 'simulated_probe'
                      AND timestamp_utc >= ?
                    """,
                    (slug, cutoff_30d),
                )

                paid_calls_7d = max(paid_tel_7d, paid_neg_7d)
                paid_calls_30d = max(paid_tel_30d, paid_neg_30d)

                trials_tel_7d = 0 if not has_telemetry else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM http_traffic_telemetry
                    WHERE tool_name = ?
                      AND COALESCE(is_scanner_noise, FALSE) = FALSE
                      AND billing_status IN (?, ?)
                      AND timestamp_utc >= ?
                    """,
                    (slug, *_TRIAL_BILLING_STATUSES, cutoff_7d),
                )
                trials_tel_30d = 0 if not has_telemetry else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM http_traffic_telemetry
                    WHERE tool_name = ?
                      AND COALESCE(is_scanner_noise, FALSE) = FALSE
                      AND billing_status IN (?, ?)
                      AND timestamp_utc >= ?
                    """,
                    (slug, *_TRIAL_BILLING_STATUSES, cutoff_30d),
                )
                trials_neg_7d = 0 if not has_negotiations else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM a2a_negotiations
                    WHERE tool_requested = ?
                      AND outcome = 'FREE_TRIAL_GRANTED'
                      AND timestamp_utc >= ?
                    """,
                    (slug, cutoff_7d),
                )
                trials_neg_30d = 0 if not has_negotiations else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM a2a_negotiations
                    WHERE tool_requested = ?
                      AND outcome = 'FREE_TRIAL_GRANTED'
                      AND timestamp_utc >= ?
                    """,
                    (slug, cutoff_30d),
                )
                free_trials_7d = max(trials_tel_7d, trials_neg_7d)
                free_trials_30d = max(trials_tel_30d, trials_neg_30d)

                unique_402_ips_7d = 0 if not has_telemetry else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(DISTINCT client_ip_hash)
                    FROM http_traffic_telemetry
                    WHERE tool_name = ?
                      AND COALESCE(is_scanner_noise, FALSE) = FALSE
                      AND (status_code = 402 OR billing_status = 'HTTP_402_CHALLENGE')
                      AND timestamp_utc >= ?
                    """,
                    (slug, cutoff_7d),
                )

                exec_total_7d = 0 if not has_telemetry else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM http_traffic_telemetry
                    WHERE tool_name = ?
                      AND COALESCE(is_scanner_noise, FALSE) = FALSE
                      AND (status_code < 400 OR status_code >= 500)
                      AND timestamp_utc >= ?
                    """,
                    (slug, cutoff_7d),
                )
                exec_ok_7d = 0 if not has_telemetry else self._safe_scalar(
                    con,
                    """
                    SELECT COUNT(*) FROM http_traffic_telemetry
                    WHERE tool_name = ?
                      AND COALESCE(is_scanner_noise, FALSE) = FALSE
                      AND status_code < 400
                      AND timestamp_utc >= ?
                    """,
                    (slug, cutoff_7d),
                )
                success_rate_7d = round((100.0 * exec_ok_7d / exec_total_7d), 2) if exec_total_7d > 0 else 100.0

                earliest_tel = None if not has_telemetry else self._safe_ts(
                    con,
                    "SELECT MIN(timestamp_utc) FROM http_traffic_telemetry WHERE tool_name = ?",
                    (slug,),
                )
                earliest_neg = None if not has_negotiations else self._safe_ts(
                    con,
                    "SELECT MIN(timestamp_utc) FROM a2a_negotiations WHERE tool_requested = ?",
                    (slug,),
                )
                candidates = [t for t in (earliest_tel, earliest_neg, existing_map.get(slug)) if t is not None]
                earliest_seen = min(candidates) if candidates else None
                aged_30d = bool(earliest_seen is not None and earliest_seen <= cutoff_30d)

                if paid_calls_7d >= 1 or paid_calls_30d >= 1:
                    lifecycle_state = "ACTIVE_PAID"
                    refresh_interval_hours = 24
                elif free_trials_7d >= 2 or unique_402_ips_7d >= 2:
                    lifecycle_state = "TRIAL_WARM"
                    refresh_interval_hours = 72
                elif aged_30d and paid_calls_30d == 0 and free_trials_30d == 0:
                    lifecycle_state = "SUNSET_CANDIDATE"
                    refresh_interval_hours = 0
                else:
                    lifecycle_state = "DORMANT"
                    refresh_interval_hours = 0

                last_refreshed_at = existing_map.get(slug)
                next_refresh_due_at = (
                    now + timedelta(hours=refresh_interval_hours)
                    if refresh_interval_hours > 0
                    else None
                )

                con.execute(
                    """
                    INSERT INTO service_refresh_queue (
                        service_slug, lifecycle_state, paid_calls_7d, paid_calls_30d,
                        free_trials_7d, unique_402_ips_7d, upstream_success_rate_7d,
                        refresh_interval_hours, last_refreshed_at, next_refresh_due_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT (service_slug) DO UPDATE SET
                        lifecycle_state = EXCLUDED.lifecycle_state,
                        paid_calls_7d = EXCLUDED.paid_calls_7d,
                        paid_calls_30d = EXCLUDED.paid_calls_30d,
                        free_trials_7d = EXCLUDED.free_trials_7d,
                        unique_402_ips_7d = EXCLUDED.unique_402_ips_7d,
                        upstream_success_rate_7d = EXCLUDED.upstream_success_rate_7d,
                        refresh_interval_hours = EXCLUDED.refresh_interval_hours,
                        last_refreshed_at = EXCLUDED.last_refreshed_at,
                        next_refresh_due_at = EXCLUDED.next_refresh_due_at
                    """,
                    (
                        slug,
                        lifecycle_state,
                        paid_calls_7d,
                        paid_calls_30d,
                        free_trials_7d,
                        unique_402_ips_7d,
                        success_rate_7d,
                        refresh_interval_hours,
                        last_refreshed_at,
                        next_refresh_due_at,
                    ),
                )

                results[slug] = {
                    "lifecycle_state": lifecycle_state,
                    "paid_calls_7d": paid_calls_7d,
                    "paid_calls_30d": paid_calls_30d,
                    "free_trials_7d": free_trials_7d,
                    "unique_402_ips_7d": unique_402_ips_7d,
                    "upstream_success_rate_7d": success_rate_7d,
                    "refresh_interval_hours": refresh_interval_hours,
                    "next_refresh_due_at": next_refresh_due_at.isoformat() if next_refresh_due_at else None,
                }

        return {"computed_at": now.isoformat(), "services": results}
