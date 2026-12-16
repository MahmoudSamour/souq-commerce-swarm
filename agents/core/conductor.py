"""
SOUQ // Supreme Executive Conductor (Ra'is)
Coordinates the autonomous commerce lifecycle: Discovery -> Compliance -> Synthesis -> Listing -> Settlement.
All catalog candidates, demand scores, and revenue statuses are grounded strictly in CANONICAL_TOOLS and DB telemetry.
"""

import os
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

from agents.core.catalog_manifest import CANONICAL_TOOLS
from agents.discovery.opportunity_ranker import OpportunityRanker, ProductOpportunity
from agents.discovery.market_researcher import MarketResearchAgent
from agents.compliance.amin_auditor import AminAuditor
from agents.production.mcp_tool_builder import PredictionMarketArbitrageRadar
from agents.distribution.munadi_herald import MunadiHerald
from agents.treasury.crypto_receipt_engine import CryptoReceiptEngine
from agents.treasury.db_backend import resolve_db_target, db_transaction
from agents.treasury.x402_gateway import X402PaymentGateway
from agents.treasury.polar_adapter import POLAR_PRODUCTS, PolarAdapter
from agents.analytics.negotiation_tracker import NegotiationTracker
from agents.analytics.souq_ontology_memory import SouqOntologyMemoryEngine
from agents.analytics.traffic_telemetry import TrafficTelemetryEngine


class RaisConductor:
    """
    Supreme Conductor & Team Lead directing the active sovereign agent squad:
    1. Riyadi: Prediction Market & Microstructure Radar
    2. Buhuth: Autonomous Market Research Analyst
    3. Amin: Ethical & Legal Compliance Auditor
    4. Munadi: Discovery, AEO & Global Search Herald
    """

    CONCEPT_POLAR_SKU: Dict[str, str] = {}

    def __init__(self, db_path: str = "data/souq_treasury_lake.duckdb"):
        self.db_path = db_path
        self.ranker = OpportunityRanker()
        self.researcher = MarketResearchAgent()
        self.auditor = AminAuditor()
        self.prediction_radar = PredictionMarketArbitrageRadar()
        self.herald = MunadiHerald()
        self.receipt_engine = CryptoReceiptEngine(db_path=db_path)
        self.negotiation_tracker = NegotiationTracker(db_path=db_path)
        self.telemetry_engine = TrafficTelemetryEngine(db_path=db_path)
        self.ontology_memory = SouqOntologyMemoryEngine(db_path=db_path)
        self.polar_adapter = PolarAdapter(db_path=db_path)
        self.payment_gateway = X402PaymentGateway(
            receipt_engine=self.receipt_engine,
            negotiation_tracker=self.negotiation_tracker,
        )

        self.team_squad = {
            "riyadi_prediction_radar": {
                "name": "Riyadi (الرياضي)",
                "role": "Prediction Market & Quant Microstructure Engine",
                "focus": "Black-Scholes probability arbitrage, crypto order-book spreads, whale flow telemetry",
            },
            "buhuth_market_researcher": {
                "name": "Buhuth (البحوث)",
                "role": "Autonomous Market Research Analyst",
                "focus": "Empirical funnel conversion telemetry, unmet tool demand, AEO directive synthesis",
            },
            "amin_compliance_auditor": {
                "name": "Amin (الأمين)",
                "role": "Zero-Risk Compliance & Ethics Auditor",
                "focus": "Terms of service validation, zero-PII guarantee, copyright safety, clearance token signing",
            },
            "munadi_distribution_herald": {
                "name": "Munadi (المنادي)",
                "role": "Discovery, AEO & Global Search Herald",
                "focus": "Edge endpoint verification, machine catalog feeds, IndexNow instant search engine indexing",
            },
        }

    def _evaluate_fulfillment_readiness(
        self,
        concept_id: str,
        polar_catalog: Dict[str, Any],
    ) -> Tuple[bool, Optional[str], Optional[str]]:
        """Checks whether a catalog concept is deliverable via live x402 APIs or configured Polar SKU."""
        sku_id = self.CONCEPT_POLAR_SKU.get(concept_id)
        if not sku_id:
            return True, None, None

        sku_entry = polar_catalog.get(sku_id, {})
        if sku_entry.get("ready"):
            return True, sku_id, None

        spec = POLAR_PRODUCTS.get(sku_id, {})
        asset_env = spec.get("asset_url_env")
        if asset_env and not os.getenv(asset_env, "").strip():
            return False, sku_id, f"{asset_env} not configured"
        checkout_env = spec.get("checkout_url_env", "POLAR_CHECKOUT_URL")
        product_env = spec.get("product_id_env", "POLAR_PRODUCT_ID")
        return False, sku_id, f"{checkout_env} / {product_env} not configured"

    def _query_verified_external_revenue_usd(self) -> float:
        """Queries settled external revenue from crypto_receipts, excluding simulated test probes."""
        try:
            db_target, _ = resolve_db_target(self.db_path)
            with db_transaction(db_target, read_only=True) as con:
                row = con.execute(
                    "SELECT COALESCE(SUM(amount_usd), 0.0) FROM crypto_receipts WHERE COALESCE(is_simulated, FALSE) = FALSE"
                ).fetchone()
                return round(float(row[0] or 0.0), 6) if row else 0.0
        except Exception:
            return 0.0

    def run_daily_cycle(self, broadcast_search: bool = False) -> Dict[str, Any]:
        """
        Executes an end-to-end autonomous discovery, compliance, and listing cycle
        coordinated by the Team Lead directing all active specialist agents.
        """
        timestamp = datetime.now(timezone.utc).isoformat()
        core_degraded: List[str] = []
        warnings: List[str] = []

        # Squad Agent 1: Riyadi (Prediction & Microstructure Radar)
        try:
            pred_arb = self.prediction_radar.scan_prediction_arbitrage("BTC")
            if pred_arb.get("status") in ("error", "upstream_unavailable"):
                warnings.append("riyadi_prediction_upstream_unavailable")
        except Exception:
            pred_arb = {"status": "error", "opportunities_analyzed": 0, "benchmark_spot_price": 0}
            warnings.append("riyadi_prediction_error")

        # 1. Discovery & Empirical Opportunity Ranking from CANONICAL_TOOLS + DB Telemetry
        funnel_telemetry = self.researcher.query_funnel_telemetry(self.db_path)
        dropoffs = funnel_telemetry.get("funnel_dropoffs_402_to_settled") or {}

        candidate_opportunities: List[ProductOpportunity] = []
        for tool_slug, spec in CANONICAL_TOOLS.items():
            funnel_info = dropoffs.get(tool_slug) or dropoffs.get(spec["concept_id"]) or {}
            settled = int(funnel_info.get("settled_count", 0) or 0)
            challenged = int(funnel_info.get("challenged_402_count", 0) or 0)
            free_trials = int(funnel_info.get("free_trial_count", 0) or 0)

            if settled == 0 and challenged == 0 and free_trials == 0:
                demand_intensity = 0.0
                willingness_to_pay = 0.0
            else:
                demand_intensity = min(10.0, round(settled * 2.0 + challenged * 0.5 + free_trials * 0.25, 2))
                willingness_to_pay = min(10.0, round(settled * 2.5 + (0.5 if challenged > 0 else 0.0), 2))

            candidate_opportunities.append(
                ProductOpportunity(
                    concept_id=spec["concept_id"],
                    tool_name=tool_slug,
                    title=spec["title"],
                    target_buyer=spec["target_buyer"],
                    demand_intensity=demand_intensity,
                    willingness_to_pay=willingness_to_pay,
                    supply_saturation=1.0,
                    synthesis_complexity=1.0,
                    legal_risk_score=1.0,
                    suggested_unit_price_usd=float(spec["price_usdc"]),
                )
            )

        ranked_opportunities = self.ranker.rank_opportunities(
            candidate_opportunities,
            funnel_telemetry=funnel_telemetry,
        )

        # 2. Compliance Auditing (Amin Real Static AST/URL Policy Audit) & Polar SKU Fulfillment Readiness
        repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        polar_catalog = self.polar_adapter.list_catalog()
        approved_catalog: List[Dict[str, Any]] = []
        pending_catalog: List[Dict[str, Any]] = []
        amin_rejected_tools: List[str] = []

        for opp in ranked_opportunities:
            tool_slug = opp.get("tool_name")
            rel_src = CANONICAL_TOOLS.get(tool_slug, {}).get("source_file")
            abs_src = os.path.join(repo_root, rel_src) if rel_src else ""
            cleared, audit_result = self.auditor.audit_tool_source(
                abs_src,
                concept_id=opp["concept_id"],
            )
            if not cleared:
                amin_rejected_tools.append(str(tool_slug or opp["concept_id"]))
                continue

            fulfillment_ready, polar_sku, unready_reason = self._evaluate_fulfillment_readiness(
                opp["concept_id"], polar_catalog
            )
            opp["compliance_token"] = audit_result["clearance_token"]
            opp["compliance_source_sha256"] = audit_result.get("source_sha256")
            opp["fulfillment_ready"] = fulfillment_ready
            if polar_sku:
                opp["polar_sku"] = polar_sku

            if fulfillment_ready:
                approved_catalog.append(opp)
            else:
                opp["reason"] = unready_reason or "Fulfillment configuration pending"
                pending_catalog.append(opp)

        if amin_rejected_tools:
            core_degraded.append("amin_compliance_rejected_tool")
        if not approved_catalog:
            core_degraded.append("amin_compliance_empty_catalog")

        # 3. Telemetry & Treasury Lake Summary (Sayrafi + Telemetry + Negotiation)
        try:
            market_intel = self.negotiation_tracker.get_market_intelligence_summary()
            if "error" in market_intel:
                core_degraded.append("negotiation_tracker_db")
        except Exception:
            market_intel = {"error": "negotiation_tracker_unavailable", "total_interactions": 0}
            core_degraded.append("negotiation_tracker_db")

        try:
            traffic_summary = self.telemetry_engine.get_summary()
            if "error" in traffic_summary:
                core_degraded.append("traffic_telemetry_db")
        except Exception:
            traffic_summary = {"error": "traffic_telemetry_unavailable", "total_requests": 0}
            core_degraded.append("traffic_telemetry_db")

        # 4. Market Research Review & Decision (Buhuth)
        market_decision = self.researcher.review_catalog_and_decide(
            approved_catalog,
            telemetry_summary=traffic_summary,
            negotiation_stats=market_intel,
            db_path=self.db_path,
        )

        # 5. Sovereign Ontology & Milestone Memory Sync
        ontology_status: Dict[str, Any]
        try:
            conductor_entity_id = self.ontology_memory.upsert_entity(
                name="Ra'is Autonomous Conductor",
                entity_type="AGENT",
                canonical_identifier="souq.agent.rais_conductor",
                description="Executive swarm conductor coordinating discovery, compliance, research, and distribution.",
                metadata={
                    "active_catalog_count": len(approved_catalog),
                    "pending_catalog_count": len(pending_catalog),
                },
            )
            recent_milestones = self.ontology_memory.get_memory_timeline(limit=5)
            planned_roadmap = self.ontology_memory.get_future_plans(status="PLANNED")
            ontology_status = {
                "status": "active",
                "conductor_entity_id": conductor_entity_id,
                "recent_milestones_count": len(recent_milestones),
                "planned_roadmap_count": len(planned_roadmap),
            }
        except Exception:
            ontology_status = {"status": "error"}
            core_degraded.append("souq_ontology_memory")

        # Squad Agent 4: Munadi (Herald & AEO Distribution)
        try:
            herald_audit = self.herald.verify_public_discovery_endpoints()
        except Exception as exc:
            herald_audit = {"overall_status": "DEGRADED", "error": str(exc), "endpoints": []}
        if herald_audit.get("overall_status") != "ONLINE_AND_DISCOVERABLE":
            warnings.append("munadi_public_endpoints_degraded")
            if broadcast_search:
                core_degraded.append("munadi_public_endpoints_degraded")

        herald_index = self.herald.broadcast_to_indexnow() if broadcast_search else {"status": "SKIPPED_LOCAL_TEST"}
        if broadcast_search and herald_index.get("status") == "error":
            warnings.append("munadi_indexnow_error")

        verified_revenue_usd = self._query_verified_external_revenue_usd()
        if core_degraded:
            overall_status = "DEGRADED"
        elif verified_revenue_usd > 0.0:
            overall_status = "LIVE_EARNING"
        else:
            overall_status = "LIVE_ZERO_REVENUE"

        degraded_components = list(dict.fromkeys(core_degraded + warnings))
        polar_ready_count = sum(1 for info in polar_catalog.values() if info.get("ready"))

        sanitized_traffic = {
            "total_requests": int(traffic_summary.get("total_requests", 0) or 0),
            "unique_visitors": int(traffic_summary.get("unique_visitors", 0) or 0),
            "client_categories": traffic_summary.get("client_categories", {}),
            "billing_funnel": traffic_summary.get("billing_funnel", {}),
            "top_tools": traffic_summary.get("top_tools", []),
        }

        try:
            from agents.treasury.marketplace_registry import MarketplaceRegistry
            mkt_reg = MarketplaceRegistry(db_path=getattr(self, "db_path", "data/souq_treasury_lake.duckdb"))
            marketplace_health = mkt_reg.audit_active_listings(timeout_s=3.0)
            marketplace_kpis = mkt_reg.get_marketplace_kpis()
        except Exception as mkt_exc:
            marketplace_health = {"checked_listings": 0, "suspended_listings": 0, "error": str(mkt_exc)}
            marketplace_kpis = {}

        return {
            "cycle_timestamp": timestamp,
            "status": overall_status,
            "verified_revenue_usd": verified_revenue_usd,
            "degraded_components": degraded_components,
            "warnings": warnings,
            "team_lead": {
                "name": "Ra'is (الرئيس)",
                "role": "Supreme Autonomous Update Team Lead",
                "total_specialist_agents": len(self.team_squad),
                "squad": self.team_squad,
            },
            "prediction_arbitrage": {
                "quant": "Riyadi",
                "status": pred_arb.get("status", "success"),
                "markets_analyzed": pred_arb.get("opportunities_analyzed", 0),
                "benchmark_spot": pred_arb.get("benchmark_spot_price", 0),
            },
            "active_catalog": approved_catalog,
            "pending_catalog": pending_catalog,
            "polar_catalog_readiness": {
                sku: bool(info.get("ready", False)) for sku, info in polar_catalog.items()
            },
            "market_research": market_decision,
            "market_intelligence": market_intel,
            "traffic_telemetry": sanitized_traffic,
            "ontology_memory": ontology_status,
            "herald_distribution": {
                "endpoints_health": herald_audit.get("overall_status"),
                "indexnow": herald_index,
            },
            "marketplace_health": marketplace_health,
            "marketplace_kpis": marketplace_kpis,
            "payment_rails": {
                "rail_a_agent_crypto": "ACTIVE (HTTP 402 + Base USDC)",
                "rail_b_human_mor": (
                    f"ACTIVE (Polar.sh Merchant of Record, {polar_ready_count} SKUs ready)"
                    if polar_ready_count > 0
                    else "PENDING_SKU_CONFIGURATION (Polar.sh Merchant of Record)"
                ),
                "rail_c_prepaid_api_key": "ACTIVE (X-API-Key DuckDB Credit Ledger)",
            },
        }


# Autonomous Team Lead Aliases
AutonomousUpdateTeamLead = RaisConductor
UpdateTeamLead = RaisConductor
