import sys
import json
import logging
from typing import Dict, Any, Optional
from .client import SouqClient

logging.basicConfig(level=logging.ERROR, stream=sys.stderr)

TOOLS_METADATA = [
    {
        "name": "souq_account_status",
        "description": "Free discovery & balance check: inspects current prepaid SOUQ_API_KEY credits, Base USDC payment details, and tool pricing.",
        "inputSchema": {
            "type": "object",
            "properties": {}
        }
    },
    {
        "name": "souq_request_capability",
        "description": "Free ($0.00) capability request: submit a missing tool, data feed, or workflow you need SOUQ to build, with optional use case, input keys, and max willingness-to-pay.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "capability_needed": {"type": "string", "description": "Short slug or name of the capability/tool needed (max 64 chars)."},
                "use_case": {"type": "string", "description": "Optional summary of what your agent/workflow is trying to accomplish (max 280 chars)."},
                "input_keys_hint": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of input parameter names your agent expects to pass."
                },
                "max_willing_to_pay_usd": {"type": "number", "default": 0.0, "description": "Optional max price per call in USD (0.0 - 1000.0)."}
            },
            "required": ["capability_needed"]
        }
    },
    {
        "name": "prediction_market_arbitrage_radar",
        "description": "Scans live Polymarket binary contracts vs Deribit DVOL/realized volatility & spot barrier/European pricing with CLOB book depth ($0.04 USDC).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "asset": {
                    "type": "string",
                    "default": "BTC",
                    "description": "Base asset symbol (e.g. BTC, ETH, SOL)"
                },
                "limit": {
                    "type": "integer",
                    "default": 5,
                    "description": "Max markets to return"
                }
            }
        }
    },
    {
        "name": "smart_contract_honeypot_radar",
        "description": "Audits EVM/Base smart contracts via live Base RPC + Blockscout source/bytecode inspection and honeypot trap detection ($0.04 USDC).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "contract_address": {
                    "type": "string",
                    "description": "Base/EVM contract address (0x...) to inspect live on-chain"
                },
                "source_code": {
                    "type": "string",
                    "description": "Optional Solidity source code to audit directly"
                },
                "token_symbol": {
                    "type": "string",
                    "default": "TKN",
                    "description": "Token ticker symbol"
                }
            }
        }
    },
    {
        "name": "cross_exchange_arbitrage_scanner",
        "description": "Scans live multi-venue Spot vs Perpetual Futures basis, carry APR, and funding rate arbitrage ($0.03 USDC).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {
                    "type": "string",
                    "default": "BTC/USDT",
                    "description": "Trading pair (e.g. BTC/USDT, ETH/USDT)"
                }
            }
        }
    },
    {
        "name": "execution_liquidity_router",
        "description": "Unified multi-venue 100-level VWAP/slippage simulator + Order Book Imbalance (OBI) & liquidation cascade router ($0.03 USDC).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {
                    "type": "string",
                    "default": "BTC/USDT",
                    "description": "Trading pair (e.g. BTC/USDT, ETH/USDT)"
                },
                "side": {
                    "type": "string",
                    "enum": [
                        "BUY",
                        "SELL"
                    ],
                    "default": "BUY",
                    "description": "Order side"
                },
                "trade_size_usd": {
                    "type": "number",
                    "default": 10000.0,
                    "description": "Order notional size in USD"
                }
            }
        }
    },
    {
        "name": "smart_money_whale_flow_radar",
        "description": "Tracks live institutional block trades, liquidity clusters, open interest, and funding imbalances ($0.03 USDC).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {
                    "type": "string",
                    "default": "BTC/USDT",
                    "description": "Trading pair (e.g. BTC/USDT, ETH/USDT)"
                },
                "block_threshold_usd": {
                    "type": "number",
                    "default": 50000.0,
                    "description": "Minimum USD size for block trade detection"
                }
            }
        }
    },
    {
        "name": "wallet_snapshot",
        "description": "Live Base-mainnet wallet facts read from public RPC at call time: ETH balance, USDC balance, outgoing tx count, contract-code flag, block number ($0.002 USDC).",
        "inputSchema": {
            "type": "object",
            "properties": {"address": {"type": "string", "description": "0x-prefixed Base address."}},
            "required": ["address"],
        },
    },
    {
        "name": "agent_pretrade_risk_bundle",
        "description": "Composite 1-call pre-trade gate combining smart_contract_honeypot_radar (if token_address given) and execution_liquidity_router ($0.06 USDC).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {
                    "type": "string",
                    "default": "BTC/USDT",
                    "description": "Trading pair for execution liquidity check"
                },
                "order_size_usd": {
                    "type": "number",
                    "default": 10000.0,
                    "description": "Hypothetical order size in USD"
                },
                "side": {
                    "type": "string",
                    "enum": [
                        "BUY",
                        "SELL"
                    ],
                    "default": "BUY"
                },
                "token_address": {
                    "type": "string",
                    "description": "Optional Base/EVM token contract address (0x...) for honeypot check"
                },
                "chain": {
                    "type": "string",
                    "default": "base",
                    "description": "Target EVM chain (default base)"
                }
            }
        }
    }
]


class StdioMCPServer:
    """
    Standard Model Context Protocol (MCP) JSON-RPC 2.0 stdio server.
    Plugs natively into Claude Desktop, Cursor, Windsurf, Roo Code, and AI Agents.
    """

    def __init__(self):
        self.client = SouqClient()

    def run(self):
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
                response = self.handle_message(msg)
                if response:
                    sys.stdout.write(json.dumps(response) + "\n")
                    sys.stdout.flush()
            except Exception as e:
                err_resp = {
                    "jsonrpc": "2.0",
                    "error": {"code": -32603, "message": str(e)},
                    "id": None
                }
                sys.stdout.write(json.dumps(err_resp) + "\n")
                sys.stdout.flush()

    def handle_message(self, msg: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        msg_id = msg.get("id")
        method = msg.get("method")
        params = msg.get("params") or {}

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {
                        "name": "souq-mcp",
                        "version": "0.4.0"
                    }
                }
            }

        elif method == "notifications/initialized" or (isinstance(method, str) and method.startswith("notifications/") and msg_id is None):
            return None

        elif method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {"tools": TOOLS_METADATA}
            }

        elif method == "tools/call":
            tool_name = params.get("name")
            arguments = params.get("arguments") or {}
            try:
                if not isinstance(arguments, dict):
                    raise TypeError("Tool arguments must be a JSON object")
                if tool_name == "souq_account_status":
                    res = self.client.balance()
                else:
                    res = self.client.call_tool(tool_name, **arguments)
                return {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [
                            {"type": "text", "text": json.dumps(res, indent=2)}
                        ]
                    }
                }
            except Exception as ex:
                return {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "isError": True,
                        "content": [
                            {"type": "text", "text": f"Error executing tool {tool_name}: {str(ex)}"}
                        ]
                    }
                }

        elif method == "ping":
            return {"jsonrpc": "2.0", "id": msg_id, "result": {}}

        else:
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Method '{method}' not found"}
            }
