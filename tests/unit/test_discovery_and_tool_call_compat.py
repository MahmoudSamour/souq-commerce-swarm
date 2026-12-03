"""Regression tests for SOUQ discovery endpoints and /api/tools/call agent compatibility."""

from starlette.testclient import TestClient

from scripts.koyeb_server import app


def test_discovery_endpoints_return_200():
    client = TestClient(app)
    for path in (
        "/.well-known/x402",
        "/.well-known/x402.json",
        "/.well-known/oauth-protected-resource",
        "/pricing",
        "/.well-known/ai-plugin.json",
        "/.well-known/agents.json",
    ):
        resp = client.get(path)
        assert resp.status_code == 200, f"{path} returned {resp.status_code}"


def test_api_tools_call_get_returns_usage_schema():
    client = TestClient(app)
    resp = client.get("/api/tools/call")
    assert resp.status_code == 200
    data = resp.json()
    assert data["method"] == "POST"
    assert "token_context_compressor" in data["available_tools"]


def test_api_tools_call_accepts_mcp_name_and_arguments_payload():
    client = TestClient(app)
    resp = client.post(
        "/api/tools/call",
        json={
            "name": "token_context_compressor",
            "arguments": {"raw_content": "Repeat token context compression payload. " * 15},
        },
        headers={"X-Forwarded-For": "203.0.113.77"},
    )
    assert resp.status_code in (200, 402), f"Unexpected {resp.status_code}: {resp.text}"
    assert resp.status_code != 404
