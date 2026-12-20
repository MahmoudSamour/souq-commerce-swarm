import pytest
from scripts.canary_buyer_agent import CanaryBuyerAgent, EXPECTED_RECIPIENT, EXPECTED_NETWORK


def test_canary_agent_config():
    agent = CanaryBuyerAgent(base_url="https://test.souq.run", buyer_id="test_buyer")
    assert agent.base_url == "https://test.souq.run"
    assert agent.api_url == "https://test.souq.run/api/tools/call"
    assert agent.buyer_id == "test_buyer"
    assert EXPECTED_RECIPIENT == "0x20AD2Df115E999336BEb1ac9A3f23396d8011811"
    assert EXPECTED_NETWORK == "Base"
