"""
SOUQ // Canonical Tool Catalog Manifest (Single Source of Truth)
Defines the exact 6 live MCP/x402 tools matching TOOL_ECONOMICS in scripts/koyeb_server.py.
"""

import re
from typing import Any, Dict, List, Optional


CANONICAL_TOOLS: Dict[str, Dict[str, Any]] = {
    "prediction_market_arbitrage_radar": {
        "tool_name": "prediction_market_arbitrage_radar",
        "concept_id": "PREDICTION_MARKET_ARBITRAGE",
        "title": "Black-Scholes vs. Polymarket Prediction Probability Arbitrage Radar",
        "price_usdc": 0.04,
        "category": "PREDICTION_MARKETS",
        "target_buyer": "A2A_AGENT",
        "source_file": "agents/production/mcp_tool_builder.py",
        "aeo_keywords": [
            "polymarket binary probability api",
            "prediction market arbitrage radar mcp",
            "deribit dvol implied probability",
        ],
    },
    "smart_contract_honeypot_radar": {
        "tool_name": "smart_contract_honeypot_radar",
        "concept_id": "SMART_CONTRACT_HONEYPOT_RADAR",
        "title": "Live Base EVM Smart Contract Honeypot & Reentrancy Radar",
        "price_usdc": 0.04,
        "category": "DEFI_SECURITY",
        "target_buyer": "A2A_AGENT",
        "source_file": "agents/production/cyber_defense_vault.py",
        "aeo_keywords": [
            "solidity honeypot detector api",
            "base evm token security scanner mcp",
            "smart contract tax trap audit",
        ],
    },
    "cross_exchange_arbitrage_scanner": {
        "tool_name": "cross_exchange_arbitrage_scanner",
        "concept_id": "CROSS_EXCHANGE_ARBITRAGE",
        "title": "Spot vs. Perp Basis Spread & Funding Rate APR Arbitrage Scanner",
        "price_usdc": 0.03,
        "category": "MARKET_MICROSTRUCTURE",
        "target_buyer": "A2A_AGENT",
        "source_file": "agents/production/mcp_tool_builder.py",
        "aeo_keywords": [
            "spot perpetual basis spread scanner",
            "funding rate apr arbitrage mcp",
            "cross exchange crypto arbitrage api",
        ],
    },
    "execution_liquidity_router": {
        "tool_name": "execution_liquidity_router",
        "concept_id": "EXECUTION_LIQUIDITY_ROUTER",
        "title": "Real-Time Order-Book Depth Slippage & Execution Liquidity Router",
        "price_usdc": 0.03,
        "category": "EXECUTION_ROUTING",
        "target_buyer": "A2A_AGENT",
        "source_file": "agents/production/mcp_tool_builder.py",
        "aeo_keywords": [
            "order book slippage simulator api",
            "crypto execution liquidity router mcp",
            "cex orderbook depth imbalance",
        ],
    },
    "smart_money_whale_flow_radar": {
        "tool_name": "smart_money_whale_flow_radar",
        "concept_id": "SMART_MONEY_WHALE_RADAR",
        "title": "Smart Money & Whale Block Flow Accumulation Radar",
        "price_usdc": 0.03,
        "category": "ONCHAIN_FLOW",
        "target_buyer": "A2A_AGENT",
        "source_file": "agents/production/mcp_tool_builder.py",
        "aeo_keywords": [
            "whale flow accumulation radar api",
            "smart money order flow mcp",
            "crypto block trade telemetry",
        ],
    },
    "wallet_snapshot": {
        "tool_name": "wallet_snapshot",
        "concept_id": "WALLET_SNAPSHOT",
        "title": "Live Base Wallet Snapshot (ETH, USDC, nonce, code flag)",
        "price_usdc": 0.002,
        "category": "ONCHAIN_DATA",
        "target_buyer": "A2A_AGENT",
        "source_file": "agents/production/wallet_snapshot.py",
        "aeo_keywords": ["base wallet balance api", "usdc balance base mcp", "onchain wallet snapshot x402"],
    },
    "agent_pretrade_risk_bundle": {
        "tool_name": "agent_pretrade_risk_bundle",
        "concept_id": "AGENT_PRETRADE_RISK_BUNDLE",
        "title": "Composite Agent Pre-Trade Risk & Contract Security Bundle",
        "price_usdc": 0.06,
        "category": "PRETRADE_RISK",
        "target_buyer": "A2A_AGENT",
        "source_file": "agents/production/mcp_tool_builder.py",
        "aeo_keywords": [
            "agent pretrade risk bundle api",
            "defi pretrade security and liquidity check mcp",
            "composite crypto risk assessment",
        ],
    },
}

_CONCEPT_TO_SLUG: Dict[str, str] = {}
for _slug, _spec in CANONICAL_TOOLS.items():
    _CONCEPT_TO_SLUG[_slug.lower()] = _slug
    _CONCEPT_TO_SLUG[_spec["concept_id"].lower()] = _slug


def resolve_canonical_tool_slug(name_or_concept: str) -> Optional[str]:
    """Maps either a concept_id or tool_name (case-insensitive) to the canonical tool_name."""
    raw = str(name_or_concept or "").strip()
    if not raw:
        return None
    norm = re.sub(r"[^a-z0-9]+", "_", raw.lower()).strip("_")
    if norm in _CONCEPT_TO_SLUG:
        return _CONCEPT_TO_SLUG[norm]
    if raw.lower() in _CONCEPT_TO_SLUG:
        return _CONCEPT_TO_SLUG[raw.lower()]
    return None
