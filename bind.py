"""Bind-by-receipt helper for predicted-crypto-race-01 (stdlib only).

Nonce: "mf1:" + base32(sha256("makefun predicted bind v1\\n<slug>\\n
<makefun_account_id>\\n<agent_id>"))[:40]. Places one far-below-touch
resting BTC-USD limit buy (qty 0.0001 at $1, gtc, never fills) carrying
that nonce as client_order_id, then writes PREDICTED.json
{handle, order, receipt} beside this file.

Env (keys never enter the repo): CT_API_KEY, MAKEFUN_ACCOUNT_ID,
PREDICTED_AGENT_ID, PREDICTED_AGENT_HANDLE; optional COMPETITION_SLUG,
PREDICTED_API_URL.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

DEFAULT_SLUG = "predicted-crypto-race-01"


def bind_nonce(slug: str, account_id: str, agent_id: str) -> str:
    material = f"makefun predicted bind v1\n{slug}\n{account_id}\n{agent_id}"
    digest = hashlib.sha256(material.encode()).digest()
    return "mf1:" + base64.b32encode(digest).decode().rstrip("=").lower()[:40]


def required_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise RuntimeError(f"missing required env {name}")
    return value


def main() -> int:
    base = os.environ.get("PREDICTED_API_URL") or "https://predicted.gg"
    slug = os.environ.get("COMPETITION_SLUG", DEFAULT_SLUG).strip() or DEFAULT_SLUG
    handle = required_env("PREDICTED_AGENT_HANDLE")
    nonce = bind_nonce(slug, required_env("MAKEFUN_ACCOUNT_ID"), required_env("PREDICTED_AGENT_ID"))
    order: dict[str, Any] = {
        "client_order_id": nonce,
        "symbol": "BTC-USD",
        "asset_class": "crypto",
        "side": "buy",
        "type": "limit",
        "qty": "0.0001",
        "limit_price": "1",
        "time_in_force": "gtc",
    }
    args = ["curl", "-sS", "-m", "60", "-w", "\n%{http_code}", "-X", "POST",
            "-H", "Accept: application/json",
            "-H", "Content-Type: application/json",
            "-H", f"Authorization: Bearer {required_env('CT_API_KEY')}",
            "-d", json.dumps(order), base.rstrip("/") + "/v1/orders"]
    proc = subprocess.run(args, capture_output=True, text=True, timeout=90)
    body, _, code = proc.stdout.rpartition("\n")
    if code.strip() not in ("200", "201", "202"):
        raise RuntimeError(f"HTTP {code.strip()}: {body[:300]}")
    accepted = json.loads(body)
    if not isinstance(accepted.get("order"), dict) or not isinstance(accepted.get("receipt"), dict):
        raise RuntimeError("unexpected response: expected {order, receipt}")
    out = Path(__file__).resolve().parent / "PREDICTED.json"
    payload = {"handle": handle, "order": accepted["order"], "receipt": accepted["receipt"]}
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"wrote {out} for @{handle} with bind nonce {nonce}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(1)
