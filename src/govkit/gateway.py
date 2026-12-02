"""Data-protection gateway for AI tools: an Anthropic-compatible proxy that scans prompts before they leave.

    uv run uvicorn govkit.gateway:app --port 8787

Point any Anthropic client at it (ANTHROPIC_BASE_URL=http://localhost:8787). For each request it:
1. finds sensitive data in the system prompt, messages and tool results (detect.py);
2. applies policy.yaml: blocks the request (card numbers, secrets, health data without an approved use case),
   or masks values with tokens like [EMAIL_1];
3. forwards the cleaned request upstream (Anthropic, or a router such as 9router via UPSTREAM_BASE_URL);
4. restores the masked values in the reply, and redacts any card number or secret the model returns;
5. writes a hash-chained audit record with counts and classes, never the values.

No-code tools (n8n, Make, Zapier) can call POST /v1/scan to check text before sending it anywhere.

Environment:
  UPSTREAM_BASE_URL     default https://api.anthropic.com
  ANTHROPIC_API_KEY     the real key, held only by the gateway (used when GOVKIT_CLIENT_TOKENS is set)
  GOVKIT_CLIENT_TOKENS  "app1:token1,app2:token2": staff and tools authenticate with their own token, never the API key.
                        Unset = development mode: the caller's key (x-api-key or Authorization: Bearer) is passed through.
  GOVKIT_POLICY, GOVKIT_AUDIT   paths to policy.yaml and the audit log
"""

from __future__ import annotations

import json
import os
import time
import uuid
from pathlib import Path
from typing import Any

import httpx
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from . import audit
from .detect import find
from .policy import Decision, Policy, Vault, apply, explain

app = FastAPI(title="govkit data-protection gateway")
SCANNABLE = {"text", "tool_result", "tool_use", "thinking", "redacted_thinking", "search_result"}


def policy() -> Policy:
    return Policy.load(Path(os.environ["GOVKIT_POLICY"]) if os.environ.get("GOVKIT_POLICY") else None)


def client_tokens() -> dict[str, str]:
    raw = os.environ.get("GOVKIT_CLIENT_TOKENS", "").strip()
    return {tok: app_id for app_id, tok in (pair.split(":", 1) for pair in raw.split(",") if ":" in pair)} if raw else {}


def caller_credential(request: Request) -> str:
    """The caller's key: Anthropic clients send it as x-api-key, newer SDKs and routers as Authorization: Bearer."""
    key = request.headers.get("x-api-key", "")
    if not key:
        scheme, _, token = request.headers.get("authorization", "").partition(" ")
        key = token.strip() if scheme.lower() == "bearer" else ""
    return key


def error(status: int, kind: str, message: str) -> JSONResponse:
    return JSONResponse({"type": "error", "error": {"type": kind, "message": message}}, status_code=status)


def scan_value(v: Any, pol: Policy, vault: Vault, uc: str | None, decisions: list[Decision]) -> Any:
    """Recursively scan strings inside any JSON value (tool inputs and results can be nested)."""
    if isinstance(v, str):
        new, ds = apply(v, pol, vault, uc)
        decisions.extend(ds)
        return new
    if isinstance(v, list):
        return [scan_value(x, pol, vault, uc, decisions) for x in v]
    if isinstance(v, dict):
        return {k: (scan_value(x, pol, vault, uc, decisions) if k not in ("type", "id", "tool_use_id", "name", "media_type") else x)
                for k, x in v.items()}
    return v


def scan_request(body: dict, pol: Policy, vault: Vault, uc: str | None) -> tuple[dict, list[Decision], int]:
    """Scan system + messages; returns (clean body, decisions, number of unscannable blocks found)."""
    decisions: list[Decision] = []
    unscannable = 0
    body = dict(body)
    if "system" in body:
        body["system"] = scan_value(body["system"], pol, vault, uc, decisions)
    msgs = []
    for m in body.get("messages", []):
        content = m.get("content")
        if isinstance(content, list):
            new = []
            for block in content:
                if isinstance(block, dict) and block.get("type") not in SCANNABLE:
                    unscannable += 1  # image, document, etc.: can't be checked here
                    new.append(block)
                else:
                    new.append(scan_value(block, pol, vault, uc, decisions))
            content = new
        else:
            content = scan_value(content, pol, vault, uc, decisions)
        msgs.append({**m, "content": content})
    body["messages"] = msgs
    return body, decisions, unscannable


def clean_response(resp: dict, vault: Vault) -> tuple[dict, int]:
    """Restore masked values; redact card numbers and secrets the model produced itself. Returns (body, redactions)."""
    redactions = 0

    def fix(v):
        nonlocal redactions
        if isinstance(v, str):
            v = vault.restore(v)
            for f in sorted(find(v), key=lambda f: -f.start):
                if f.cls in ("card_number", "secret") and f.value not in vault.tokens.values():
                    v = v[:f.start] + f"[{f.cls.upper()} REDACTED]" + v[f.end:]
                    redactions += 1
            return v
        if isinstance(v, list):
            return [fix(x) for x in v]
        if isinstance(v, dict):
            return {k: (fix(x) if k in ("text", "input", "content") or isinstance(x, (dict, list)) else x) for k, x in v.items()}
        return v

    resp = dict(resp)
    resp["content"] = fix(resp.get("content", []))
    return resp, redactions


def counts(decisions: list[Decision]) -> dict[str, dict[str, int]]:
    out: dict[str, dict[str, int]] = {}
    for d in decisions:
        out.setdefault(d.cls, {}).setdefault(d.action, 0)
        out[d.cls][d.action] += 1
    return out


@app.get("/health")
def health() -> dict:
    ok, n, msg = audit.verify()
    return {"status": "ok", "audit_chain": msg, "upstream": os.environ.get("UPSTREAM_BASE_URL", "https://api.anthropic.com")}


class ScanIn(BaseModel):
    text: str
    use_case: str | None = None


@app.post("/v1/scan")
def scan(body: ScanIn, request: Request) -> dict:
    """For no-code tools: check text before it goes to any AI or external service."""
    pol, vault = policy(), Vault()
    masked, decisions = apply(body.text, pol, vault, body.use_case)
    blocked = [d for d in decisions if d.action == "block"]
    audit.write(request_id=str(uuid.uuid4()), route="/v1/scan", app=request.headers.get("x-app-id", "unknown"),
                use_case=body.use_case, findings=counts(decisions), outcome="blocked" if blocked else "passed")
    return {"allowed": not blocked, "text": None if blocked else masked, "message": explain(blocked) if blocked else "ok",
            "findings": counts(decisions)}


@app.post("/v1/messages")
async def messages(request: Request):
    started, rid = time.perf_counter(), str(uuid.uuid4())
    tokens = client_tokens()
    caller_key = caller_credential(request)
    if tokens:
        app_id = tokens.get(caller_key)
        if not app_id:
            return error(401, "authentication_error", "Unknown gateway token. Ask the platform owner for one.")
        upstream_key = os.environ.get("ANTHROPIC_API_KEY", "")
    else:
        app_id, upstream_key = request.headers.get("x-app-id", "dev"), caller_key
    uc = request.headers.get("x-use-case")
    body = await request.json()
    base = {"request_id": rid, "route": "/v1/messages", "app": app_id, "use_case": uc, "model": body.get("model")}
    if body.get("stream"):
        audit.write(**base, findings={}, outcome="refused_streaming")
        return error(400, "invalid_request_error", "Streaming isn't supported by the gateway: send stream=false.")
    pol, vault = policy(), Vault()
    clean, decisions, unscannable = scan_request(body, pol, vault, uc)
    blocked = [d for d in decisions if d.action == "block"]
    if unscannable and pol.unscannable(uc) == "block":
        audit.write(**base, findings=counts(decisions), unscannable=unscannable, outcome="blocked_unscannable")
        return error(403, "permission_error", "Blocked by the data-protection gateway: images and documents can't be checked "
                     "for personal information. Use an approved use case for this.")
    if blocked:
        audit.write(**base, findings=counts(decisions), outcome="blocked")
        return error(403, "permission_error", explain(blocked))
    headers = {"x-api-key": upstream_key, "anthropic-version": request.headers.get("anthropic-version", "2023-06-01"),
               "content-type": "application/json"}
    if request.headers.get("anthropic-beta"):
        headers["anthropic-beta"] = request.headers["anthropic-beta"]
    url = os.environ.get("UPSTREAM_BASE_URL", "https://api.anthropic.com").rstrip("/") + "/v1/messages"
    async with httpx.AsyncClient(timeout=300) as client:
        up = await client.post(url, headers=headers, content=json.dumps(clean))
    if up.status_code >= 400:
        audit.write(**base, findings=counts(decisions), outcome="upstream_error", upstream_status=up.status_code,
                    latency_ms=round((time.perf_counter() - started) * 1000))
        return JSONResponse(up.json() if up.headers.get("content-type", "").startswith("application/json") else
                            {"type": "error", "error": {"type": "api_error", "message": up.text[:500]}}, status_code=up.status_code)
    resp, redactions = clean_response(up.json(), vault)
    audit.write(**base, findings=counts(decisions), outcome="forwarded", upstream_status=up.status_code,
                output_redactions=redactions, latency_ms=round((time.perf_counter() - started) * 1000))
    return resp
