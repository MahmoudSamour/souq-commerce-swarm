"""One-shot x402 v2 CANARY payment against live Souq. Self-payment: never a sale.

Key is read from ~/.secrets/canary_buyer_key.json and never printed.
Refuses to pay if the quoted payTo/network/amount differ from the expected values.
"""
import base64, json, os, sys
import requests
from eth_account import Account
from x402 import x402ClientSync
from x402.http.clients.requests import wrapRequestsWithPayment
from x402.mechanisms.evm.exact.register import register_exact_evm_client
from x402.mechanisms.evm.signers import EthAccountSigner

URL = "https://api.souqswarm.tech/api/tools/call"
BODY = {"tool": "wallet_snapshot", "address": "0x20AD2Df115E999336BEb1ac9A3f23396d8011811"}
PAY_TO = "0x20AD2Df115E999336BEb1ac9A3f23396d8011811"
MAX_ATOMIC = 3000  # 0.003 USDC hard cap

pre = requests.post(URL, json=BODY, timeout=30)
assert pre.status_code == 402, pre.status_code
req = json.loads(base64.b64decode(pre.headers["payment-required"] + "=="))
acc = req["accepts"][0]
assert req["x402Version"] == 2 and acc["network"] == "eip155:8453", acc
assert acc["payTo"].lower() == PAY_TO.lower() and int(acc["amount"]) <= MAX_ATOMIC, acc
print("preflight ok:", acc["amount"], "atomic ->", acc["payTo"])

key = json.load(open(os.path.expanduser("~/.secrets/canary_buyer_key.json")))["privateKey"]
signer = EthAccountSigner(Account.from_key(key))
client = x402ClientSync()
register_exact_evm_client(client, signer)
s = wrapRequestsWithPayment(requests.Session(), client)
r = s.post(URL, json=BODY, timeout=90)
print("status:", r.status_code)
for h in ("x-souq-billing", "payment-response", "x-payment-response"):
    if h in r.headers:
        print(h + ":", r.headers[h][:400])
print(r.text[:600])
