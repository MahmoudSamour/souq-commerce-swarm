"""
SOUQ // Buhuth Market Research & Strategy Agent (البحوث)
Autonomous market research analyst for the agent-to-agent economy.
Strictly grounds all demand signals, funnel health metrics, and catalog directives
in real DuckDB/PostgreSQL telemetry and the canonical tool manifest.
"""

import re
import time
from typing import Any, Dict, List, Optional, Tuple
from pydantic import BaseModel, Field

from agents.core.catalog_manifest import CANONICAL_TOOLS, resolve_canonical_tool_slug


class AgentDemandSignal(BaseModel):
    category: str
    target_tool: str
    search_volume_score: float = Field(ge=0.0, le=10.0)
    willingness_to_pay_usdc: float
    competitive_density: str  # LOW, MEDIUM, HIGH, UNVERIFIED
    key_intent_queries: List[str]
    growth_driver: str
    empirical_calls: int = 0
    settled_count: int = 0
    demand_state: str = "UNVALIDATED"


class MarketResearchDirective(BaseModel):
    directive_id: str
    generated_at: float
    market_regime: str
    prioritized_tools: List[str]
    pricing_adjustments: Dict[str, float]
    aeo_target_keywords: List[str]
    strategic_verdict: str


class MarketResearchAgent:
    """
    Autonomous intelligence officer that analyzes real A2A marketplace telemetry,
    audits daily catalog proposals, and issues evidence-backed AEO and pricing directives.
    """

    @staticmethod
    def _normalize_slug(value: str) -> str:
        return re.sub(r"[^a-z0-9]+", "_", str(value or "").strip().lower()).strip("_")

    @staticmethod
    def _load_live_stats(
        db_path: str,
        telemetry_summary: Optional[Dict[str, Any]],
        negotiation_stats: Optional[Dict[str, Any]],
    ) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        loaded_telemetry = telemetry_summary
        loaded_negotiations = negotiation_stats
        if loaded_telemetry is None:
            try:
                from agents.analytics.traffic_telemetry import TrafficTelemetryEngine

                loaded_telemetry = TrafficTelemetryEngine(db_path=db_path).get_summary()
            except Exception:
                loaded_telemetry = {}
        if loaded_negotiations is None:
            try:
                from agents.analytics.negotiation_tracker import NegotiationTracker

                loaded_negotiations = NegotiationTracker(db_path=db_path).get_market_intelligence_summary()
            except Exception:
                loaded_negotiations = {}
        return loaded_telemetry or {}, loaded_negotiations or {}

    @staticmethod
    def query_funnel_telemetry(db_path: str) -> Dict[str, Any]:
        """
        Queries real Postgres/DuckDB tables for:
        1. 402 -> SETTLED conversion & drop-off rates per tool (a2a_negotiations)
        2. Live invocations & free-trial usage per tool (http_traffic_telemetry)
        3. UNKNOWN_TOOL unmet buyer demand (http_traffic_telemetry)
        """
        dropoffs: Dict[str, Dict[str, Any]] = {}
        unknown_tools: List[Dict[str, Any]] = []
        try:
            from agents.treasury.db_backend import resolve_db_target, db_transaction

            db_target, _ = resolve_db_target(db_path)
            with db_transaction(db_target, read_only=True) as con:
                try:
                    rows = con.execute("""
                        SELECT
                            tool_requested,
                            SUM(CASE WHEN outcome = 'CHALLENGED_402' THEN 1 ELSE 0 END) AS challenged_402,
                            SUM(CASE WHEN outcome = 'SETTLED' THEN 1 ELSE 0 END) AS settled_count,
                            COUNT(*) AS total_events
                        FROM a2a_negotiations
                        GROUP BY tool_requested
                    """).fetchall()
                    for tool_name, ch_402, settled, total in rows:
                        ch_i = int(ch_402 or 0)
                        set_i = int(settled or 0)
                        dropoff_pct = round(((ch_i - set_i) / ch_i) * 100.0, 2) if ch_i > 0 else 0.0
                        dropoffs[str(tool_name)] = {
                            "tool": str(tool_name),
                            "challenged_402_count": ch_i,
                            "settled_count": set_i,
                            "free_trial_count": 0,
                            "live_invocations": 0,
                            "total_events": int(total or 0),
                            "dropoff_rate_pct": max(0.0, dropoff_pct),
                        }
                except Exception:
                    pass

                try:
                    traffic_rows = con.execute("""
                        SELECT
                            tool_name,
                            COUNT(*) AS total_hits,
                            SUM(CASE WHEN billing_status IN ('FREE_TIER', 'FREE_TRIAL', 'FREEMIUM_TRIAL') THEN 1 ELSE 0 END) AS free_trials
                        FROM http_traffic_telemetry
                        WHERE tool_name IS NOT NULL AND billing_status NOT IN ('UNKNOWN_TOOL', 'SCANNER_NOISE')
                        GROUP BY tool_name
                    """).fetchall()
                    for t_name, total_hits, free_trials in traffic_rows:
                        key = str(t_name)
                        entry = dropoffs.setdefault(key, {
                            "tool": key,
                            "challenged_402_count": 0,
                            "settled_count": 0,
                            "free_trial_count": 0,
                            "live_invocations": 0,
                            "total_events": 0,
                            "dropoff_rate_pct": 0.0,
                        })
                        entry["live_invocations"] = int(total_hits or 0)
                        entry["free_trial_count"] = int(free_trials or 0)
                except Exception:
                    pass

                try:
                    unk_rows = con.execute("""
                        SELECT tool_name, COUNT(*) AS hits, MAX(arg_keys_json) AS arg_keys_json
                        FROM http_traffic_telemetry
                        WHERE billing_status = 'UNKNOWN_TOOL'
                          AND COALESCE(is_scanner_noise, FALSE) = FALSE
                          AND tool_name IS NOT NULL
                        GROUP BY tool_name
                        ORDER BY hits DESC
                        LIMIT 20
                    """).fetchall()
                    unknown_tools = [
                        {
                            "requested_tool": str(r[0]),
                            "hits": int(r[1] or 0),
                            **({"arg_keys_json": r[2]} if r[2] is not None else {}),
                        }
                        for r in unk_rows
                    ]
                except Exception:
                    pass
        except Exception:
            pass

        return {
            "funnel_dropoffs_402_to_settled": dropoffs,
            "unknown_tool_demand": unknown_tools,
        }

    def scan_agent_economy_trends(self, db_path: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Synthesizes empirical demand signals strictly from CANONICAL_TOOLS and real DB telemetry.
        When the DB has 0 rows for a tool, reports 0.0 score and demand_state='UNVALIDATED'.
        """
        funnel_metrics = self.query_funnel_telemetry(db_path) if db_path else {
            "funnel_dropoffs_402_to_settled": {},
            "unknown_tool_demand": [],
        }
        dropoffs = funnel_metrics.get("funnel_dropoffs_402_to_settled") or {}

        signals: List[AgentDemandSignal] = []
        for tool_slug, spec in CANONICAL_TOOLS.items():
            info = dropoffs.get(tool_slug) or dropoffs.get(spec["concept_id"]) or {}
            settled = int(info.get("settled_count", 0) or 0)
            challenged = int(info.get("challenged_402_count", 0) or 0)
            free_trials = int(info.get("free_trial_count", 0) or 0)
            live_invocations = int(info.get("live_invocations", 0) or 0)
            empirical_calls = live_invocations + challenged + settled

            if empirical_calls == 0 and settled == 0:
                demand_state = "UNVALIDATED"
                score = 0.0
            else:
                demand_state = "VALIDATED"
                score = round(
                    min(10.0, (settled * 2.0) + (challenged * 0.5) + (free_trials * 0.25) + (live_invocations * 0.25)),
                    2,
                )

            signals.append(
                AgentDemandSignal(
                    category=spec["category"],
                    target_tool=tool_slug,
                    search_volume_score=score,
                    willingness_to_pay_usdc=float(spec["price_usdc"]),
                    competitive_density="UNVERIFIED",
                    key_intent_queries=list(spec.get("aeo_keywords", [])),
                    growth_driver=(
                        f"Empirical telemetry: {settled} settled, {challenged} 402 challenges, "
                        f"{live_invocations} traffic hits."
                    ),
                    empirical_calls=empirical_calls,
                    settled_count=settled,
                    demand_state=demand_state,
                )
            )
        return [s.model_dump() for s in signals]

    def analyze_empirical_funnel_health(self, db_path: Optional[str] = None) -> Dict[str, Any]:
        """
        Reports real database 402 -> SETTLED conversion counts and unmet UNKNOWN_TOOL demand.
        Returns 0.0 conversion metrics when the database is empty (zero invented multipliers).
        """
        funnel_metrics = self.query_funnel_telemetry(db_path) if db_path else {
            "funnel_dropoffs_402_to_settled": {},
            "unknown_tool_demand": [],
        }
        dropoffs = funnel_metrics.get("funnel_dropoffs_402_to_settled") or {}
        total_402 = sum(int(v.get("challenged_402_count", 0) or 0) for v in dropoffs.values())
        total_settled = sum(int(v.get("settled_count", 0) or 0) for v in dropoffs.values())
        total_free_trials = sum(int(v.get("free_trial_count", 0) or 0) for v in dropoffs.values())
        total_invocations = sum(int(v.get("live_invocations", 0) or 0) for v in dropoffs.values())
        conversion_pct = round((total_settled / total_402) * 100.0, 2) if total_402 > 0 else 0.0

        return {
            "total_402_challenges": total_402,
            "total_settled": total_settled,
            "total_free_trials": total_free_trials,
            "total_live_invocations": total_invocations,
            "conversion_rate_pct": conversion_pct,
            "per_tool_funnel": dropoffs,
            "unknown_tool_demand": funnel_metrics.get("unknown_tool_demand", []),
        }

    def analyze_competitive_moat(self, db_path: Optional[str] = None) -> Dict[str, Any]:
        """Backwards-compatible alias returning real empirical funnel health (zero fake multipliers)."""
        return self.analyze_empirical_funnel_health(db_path=db_path)

    @staticmethod
    def _synthesize_regime_and_verdict(
        prioritized_tools: List[str],
        telemetry_summary: Dict[str, Any],
        negotiation_stats: Dict[str, Any],
    ) -> Tuple[str, str]:
        total_interactions = int(negotiation_stats.get("total_interactions", 0) or 0)
        successful_settlements = int(negotiation_stats.get("successful_settlements", 0) or 0)
        conversion_rate_pct = float(negotiation_stats.get("conversion_rate_pct", 0.0) or 0.0)
        rejections = negotiation_stats.get("rejection_analysis") or []

        total_requests = int(telemetry_summary.get("total_requests", 0) or 0)
        client_cats = telemetry_summary.get("client_categories") or {}
        agent_traffic = int(client_cats.get("AI_AGENT", 0) or 0) + int(client_cats.get("MCP_CLIENT", 0) or 0)

        if successful_settlements > 0 and conversion_rate_pct >= 50.0:
            market_regime = "HIGH_CONVERSION_AGENT_SETTLEMENT"
        elif successful_settlements > 0:
            market_regime = "GROWING_SETTLEMENT_WITH_PRICE_DISCOVERY"
        elif total_interactions > 0:
            market_regime = "HIGH_402_CHALLENGE_FRICTION"
        elif total_requests > 0:
            market_regime = "ACTIVE_DISCOVERY_TRAFFIC_SCALING"
        else:
            market_regime = "UNVALIDATED_COLD_START"

        verdict_parts: List[str] = []
        if prioritized_tools:
            top_focus = ", ".join(prioritized_tools[:3])
            verdict_parts.append(f"Catalog tools ready: {top_focus}.")
        else:
            verdict_parts.append("No fulfillment-ready tools currently prioritized; verify catalog and SKU readiness.")

        if total_interactions > 0:
            neg_clause = (
                f"Observed {total_interactions} A2A negotiations "
                f"({successful_settlements} settled, {conversion_rate_pct:.1f}% conversion)."
            )
            if rejections:
                top_rej = max(rejections, key=lambda r: int(r.get("count", 0) or 0))
                neg_clause += (
                    f" Primary friction: {top_rej.get('rejection_reason')} "
                    f"({int(top_rej.get('count', 0) or 0)} events)."
                )
            verdict_parts.append(neg_clause)
        else:
            verdict_parts.append(
                "No live A2A negotiations recorded yet; demand remains UNVALIDATED until external agent calls arrive."
            )

        if total_requests > 0:
            verdict_parts.append(
                f"Edge traffic telemetry: {total_requests} requests ({agent_traffic} AI/MCP clients)."
            )

        return market_regime, " ".join(verdict_parts)

    def review_catalog_and_decide(
        self,
        proposed_catalog: List[Dict[str, Any]],
        telemetry_summary: Optional[Dict[str, Any]] = None,
        negotiation_stats: Optional[Dict[str, Any]] = None,
        db_path: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Audits proposed catalog items strictly against CANONICAL_TOOLS and real DB telemetry.
        """
        funnel_metrics = self.query_funnel_telemetry(db_path) if db_path else {
            "funnel_dropoffs_402_to_settled": {},
            "unknown_tool_demand": [],
        }
        if db_path and (telemetry_summary is None or negotiation_stats is None):
            live_telemetry, live_negotiations = self._load_live_stats(
                db_path=db_path,
                telemetry_summary=telemetry_summary,
                negotiation_stats=negotiation_stats,
            )
        else:
            live_telemetry = telemetry_summary if isinstance(telemetry_summary, dict) else {}
            live_negotiations = negotiation_stats if isinstance(negotiation_stats, dict) else {}

        neg_by_tool: Dict[str, Dict[str, Any]] = {
            str(entry.get("tool_requested")): entry
            for entry in (live_negotiations.get("tool_telemetry") or [])
            if isinstance(entry, dict) and entry.get("tool_requested")
        }
        hits_by_tool: Dict[str, int] = {
            str(entry.get("tool")): int(entry.get("invocations", 0) or 0)
            for entry in (live_telemetry.get("top_tools") or [])
            if isinstance(entry, dict) and entry.get("tool")
        }
        dropoffs = funnel_metrics.get("funnel_dropoffs_402_to_settled") or {}

        reviewed_items: List[Dict[str, Any]] = []
        prioritized_candidates: List[Tuple[str, float, int]] = []
        pricing_directives: Dict[str, float] = {}
        all_aeo_keywords: List[str] = []

        for idx, item in enumerate(proposed_catalog):
            concept_id = str(item.get("concept_id", "") or "")
            explicit_tool = item.get("tool_name")
            resolved_tool = (
                resolve_canonical_tool_slug(str(explicit_tool))
                if explicit_tool
                else None
            ) or resolve_canonical_tool_slug(concept_id)

            canonical_spec = CANONICAL_TOOLS.get(resolved_tool) if resolved_tool else None
            neg = neg_by_tool.get(resolved_tool, {}) if resolved_tool else {}
            funnel_info = dropoffs.get(resolved_tool, {}) if resolved_tool else {}

            settled_calls = int(neg.get("successful_calls", 0) or funnel_info.get("settled_count", 0) or 0)
            challenged_402 = int(funnel_info.get("challenged_402_count", 0) or 0)
            free_trials = int(funnel_info.get("free_trial_count", 0) or 0)
            settled_volume = float(neg.get("total_volume_usd", 0.0) or 0.0)
            live_invocations = int(
                hits_by_tool.get(resolved_tool, 0)
                or funnel_info.get("live_invocations", 0)
                or 0
            ) if resolved_tool else 0

            empirical_calls = live_invocations + challenged_402 + settled_calls
            if empirical_calls == 0 and settled_calls == 0:
                demand_state = "UNVALIDATED"
                demand_score = 0.0
            else:
                demand_state = "VALIDATED"
                demand_score = round(
                    min(10.0, settled_calls * 2.0 + challenged_402 * 0.5 + free_trials * 0.25 + live_invocations * 0.25),
                    2,
                )

            is_ready = item.get("fulfillment_ready", True) is not False
            recommended_price = (
                float(canonical_spec["price_usdc"])
                if canonical_spec
                else float(item.get("suggested_price", 0.0) or 0.0)
            )

            if not is_ready:
                decision = "DEFERRED_UNCONFIGURED_SKU"
            elif canonical_spec and settled_calls > 0:
                decision = "APPROVED_VALIDATED_DEMAND"
            elif canonical_spec:
                decision = "APPROVED_UNVALIDATED"
            else:
                decision = "UNMAPPED_NON_CANONICAL"

            if is_ready and resolved_tool and canonical_spec:
                prioritized_candidates.append((resolved_tool, demand_score, idx))
                pricing_directives[resolved_tool] = recommended_price
                all_aeo_keywords.extend(canonical_spec.get("aeo_keywords", []))

            reviewed_items.append({
                "concept_id": item.get("concept_id"),
                "title": item.get("title"),
                "matched_tool": resolved_tool,
                "market_demand_score": demand_score,
                "demand_state": demand_state,
                "empirical_calls": empirical_calls,
                "review_decision": decision,
                "current_price_usd": item.get("suggested_price"),
                "recommended_price_usd": recommended_price,
                "settled_calls": settled_calls,
                "settled_volume_usd": round(settled_volume, 4),
                "live_invocations": live_invocations,
            })

        prioritized_candidates.sort(key=lambda entry: (-entry[1], entry[2]))
        unique_keywords = list(dict.fromkeys(all_aeo_keywords))
        unique_prioritized_tools = list(dict.fromkeys(tool for tool, _, _ in prioritized_candidates))

        market_regime, strategic_verdict = self._synthesize_regime_and_verdict(
            prioritized_tools=unique_prioritized_tools,
            telemetry_summary=live_telemetry,
            negotiation_stats=live_negotiations,
        )

        directive = MarketResearchDirective(
            directive_id=f"MRD-{int(time.time())}",
            generated_at=time.time(),
            market_regime=market_regime,
            prioritized_tools=unique_prioritized_tools,
            pricing_adjustments=pricing_directives,
            aeo_target_keywords=unique_keywords,
            strategic_verdict=strategic_verdict,
        )

        return {
            "status": "REVIEW_COMPLETE",
            "total_items_reviewed": len(reviewed_items),
            "reviewed_catalog": reviewed_items,
            "funnel_dropoffs_402_to_settled": dropoffs,
            "unknown_tool_demand": funnel_metrics.get("unknown_tool_demand", []),
            "market_directive": directive.model_dump(),
        }
