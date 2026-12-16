"""
SOUQ // Opportunity Scoring & Elasticity Engine
Evaluates digital product concepts using the Souq Opportunity Metric (SOM)
and empirical funnel demand telemetry.
"""

from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field

from agents.core.catalog_manifest import resolve_canonical_tool_slug


class ProductOpportunity(BaseModel):
    concept_id: str
    title: str
    target_buyer: str                       # 'A2A_AGENT', 'RESEARCHER', 'DEVELOPER'
    demand_intensity: float = Field(ge=0.0, le=10.0)
    willingness_to_pay: float = Field(ge=0.0, le=10.0)
    supply_saturation: float = Field(ge=1.0, le=10.0)
    synthesis_complexity: float = Field(ge=1.0, le=10.0)
    legal_risk_score: float = Field(ge=1.0, le=10.0)
    suggested_unit_price_usd: float
    tool_name: Optional[str] = None

    def calculate_som_score(self) -> float:
        """
        SOM = (Demand * WTP) / (Saturation * Complexity * LegalRisk)
        """
        denominator = (self.supply_saturation * self.synthesis_complexity * self.legal_risk_score)
        if denominator == 0:
            return 0.0
        numerator = (self.demand_intensity * self.willingness_to_pay)
        return round(numerator / denominator, 3)

    def is_production_ready(self) -> bool:
        """
        Strict threshold: SOM >= 1.50 and Legal Risk <= 1.20
        """
        return self.calculate_som_score() >= 1.50 and self.legal_risk_score <= 1.20


class OpportunityRanker:
    """
    Ranks market demand signals and selects optimal product opportunities,
    incorporating live 402 -> SETTLED funnel telemetry and empirical demand.
    """

    def rank_opportunities(
        self,
        opportunities: List[ProductOpportunity],
        funnel_telemetry: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        dropoffs = (funnel_telemetry or {}).get("funnel_dropoffs_402_to_settled") or {}
        scored = []
        for opp in opportunities:
            base_score = opp.calculate_som_score()
            tool_slug = opp.tool_name or resolve_canonical_tool_slug(opp.concept_id) or opp.concept_id.lower()
            funnel_info = dropoffs.get(tool_slug) or dropoffs.get(opp.concept_id) or {}
            settled = int(funnel_info.get("settled_count", 0) or 0)
            challenged = int(funnel_info.get("challenged_402_count", 0) or 0)
            free_trials = int(funnel_info.get("free_trial_count", 0) or funnel_info.get("free_trials", 0) or 0)
            dropoff_rate = float(funnel_info.get("dropoff_rate_pct", 0.0) or 0.0)

            if settled == 0 and challenged == 0 and free_trials == 0:
                empirical_demand_score = 0.0
                demand_state = "UNVALIDATED"
            else:
                empirical_demand_score = round((settled * 10.0) + (challenged * 2.0) + (free_trials * 1.0), 3)
                demand_state = "VALIDATED"

            # Reward tools with real settled conversions; penalize severe 402 drop-offs
            telemetry_delta = min(3.0, settled * 0.5) - (0.25 if challenged >= 5 and settled == 0 else 0.0)
            adjusted_score = round(max(0.0, base_score + telemetry_delta), 3)

            scored.append({
                "concept_id": opp.concept_id,
                "tool_name": tool_slug,
                "title": opp.title,
                "target_buyer": opp.target_buyer,
                "som_score": adjusted_score,
                "base_som_score": base_score,
                "empirical_demand_score": empirical_demand_score,
                "demand_state": demand_state,
                "legal_risk": opp.legal_risk_score,
                "is_approved": opp.is_production_ready(),
                "suggested_price": opp.suggested_unit_price_usd,
                "live_settled_count": settled,
                "live_402_challenges": challenged,
                "live_free_trials": free_trials,
                "live_dropoff_rate_pct": dropoff_rate,
            })

        # Sort descending by empirical demand score then SOM score
        scored.sort(key=lambda x: (x["empirical_demand_score"], x["som_score"]), reverse=True)
        return scored
