"""The gateway end to end against a fake upstream (no network, no API key, no cost)."""

import json

import httpx
import pytest
from fastapi.testclient import TestClient

from govkit import audit, gateway

SENT = []


def fake_upstream(request: httpx.Request) -> httpx.Response:
    body = json.loads(request.content)
    SENT.append({"body": body, "headers": dict(request.headers), "url": str(request.url)})
    text = json.dumps(body["messages"][-1]["content"])
    reply = f"Noted. I'll write to [EMAIL_1]. Test card 5555 5555 5555 4444." if "[EMAIL_1]" in text else "Hello."
    return httpx.Response(200, json={"id": "msg_1", "type": "message", "role": "assistant", "model": body["model"],
                                     "content": [{"type": "text", "text": reply}], "stop_reason": "end_turn",
                                     "usage": {"input_tokens": 10, "output_tokens": 5}})


@pytest.fixture
def client(tmp_path, monkeypatch):
    SENT.clear()
    monkeypatch.setenv("GOVKIT_AUDIT", str(tmp_path / "audit.jsonl"))
    monkeypatch.delenv("GOVKIT_CLIENT_TOKENS", raising=False)
    real = httpx.AsyncClient
    monkeypatch.setattr(gateway.httpx, "AsyncClient", lambda **kw: real(transport=httpx.MockTransport(fake_upstream), **kw))
    return TestClient(gateway.app)


def post(client, content, **headers):
    return client.post("/v1/messages", headers={"x-api-key": "k", **headers},
                       json={"model": "claude-haiku-5-5", "max_tokens": 100, "messages": [{"role": "user", "content": content}]})


def test_masks_before_sending_and_restores_in_reply(client):
    r = post(client, "Draft a reply to thandi@example.com about her invoice")
    assert r.status_code == 200
    sent = json.dumps(SENT[0]["body"])
    assert "thandi@example.com" not in sent and "[EMAIL_1]" in sent  # the AI never saw the address
    text = r.json()["content"][0]["text"]
    assert "thandi@example.com" in text  # restored for the user
    assert "5555 5555 5555 4444" not in text and "[CARD_NUMBER REDACTED]" in text  # model output scanned too


def test_blocks_card_numbers_and_says_why(client):
    r = post(client, "Refund card 4111 1111 1111 1111 for R200")
    assert r.status_code == 403 and "payment card number" in r.json()["error"]["message"]
    assert SENT == []  # nothing left the gateway


def test_health_needs_an_approved_use_case(client):
    assert post(client, "Summarise: patient diagnosed with HIV").status_code == 403
    assert post(client, "Suggest a code: diagnosed with HIV", **{"x-use-case": "clinical-coding"}).status_code == 200


def test_tool_results_and_system_prompt_are_scanned(client):
    content = [{"type": "tool_result", "tool_use_id": "t1", "content": [{"type": "text", "text": "client phone 0821112233"}]}]
    r = client.post("/v1/messages", headers={"x-api-key": "k"}, json={
        "model": "m", "max_tokens": 10, "system": "Contact ops@example.com for escalations",
        "messages": [{"role": "user", "content": content}]})
    assert r.status_code == 200
    sent = json.dumps(SENT[0]["body"])
    assert "0821112233" not in sent and "ops@example.com" not in sent


def test_images_are_blocked_unless_approved(client):
    img = [{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": "iVBORw0KGgo="}},
           {"type": "text", "text": "read this"}]
    assert post(client, img).status_code == 403
    assert post(client, img, **{"x-use-case": "invoice-reading"}).status_code == 200


def test_gateway_tokens_keep_the_real_key_off_staff_machines(client, monkeypatch):
    monkeypatch.setenv("GOVKIT_CLIENT_TOKENS", "billing-bot:gw-123")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "real-key")
    assert post(client, "hi").status_code == 401  # the caller's "k" isn't a gateway token
    r = client.post("/v1/messages", headers={"x-api-key": "gw-123"}, json={"model": "m", "max_tokens": 5, "messages": [{"role": "user", "content": "hi"}]})
    assert r.status_code == 200 and SENT[-1]["headers"]["x-api-key"] == "real-key"
    # Anthropic Python SDK 2.x sends the key as a bearer token instead of x-api-key
    r = client.post("/v1/messages", headers={"authorization": "Bearer gw-123"}, json={"model": "m", "max_tokens": 5, "messages": [{"role": "user", "content": "hi"}]})
    assert r.status_code == 200 and SENT[-1]["headers"]["x-api-key"] == "real-key"
    assert client.post("/v1/messages", headers={"authorization": "Bearer wrong"}, json={"model": "m", "max_tokens": 5, "messages": [{"role": "user", "content": "hi"}]}).status_code == 401


def test_scan_endpoint_for_no_code_tools(client):
    ok = client.post("/v1/scan", json={"text": "Send the quote to lerato@example.com"}).json()
    assert ok["allowed"] and ok["text"] == "Send the quote to [EMAIL_1]"
    no = client.post("/v1/scan", json={"text": "card 4111111111111111"}).json()
    assert not no["allowed"] and no["text"] is None


def test_audit_log_has_no_values_and_detects_tampering(client):
    post(client, "Email thandi@example.com")
    post(client, "card 4111111111111111")
    log = audit.path().read_text()
    assert "thandi@example.com" not in log and "4111" not in log
    assert audit.verify() == (True, 2, "2 records, chain intact")
    lines = log.splitlines()
    tampered = json.loads(lines[1])
    tampered["outcome"] = "forwarded"  # someone hides a blocked request
    audit.path().write_text(lines[0] + "\n" + json.dumps(tampered) + "\n")
    ok, n, msg = audit.verify()
    assert not ok and "record 2" in msg


def test_streaming_is_refused_rather_than_passed_unscanned(client):
    r = client.post("/v1/messages", headers={"x-api-key": "k"}, json={"model": "m", "max_tokens": 5, "stream": True,
                                                                     "messages": [{"role": "user", "content": "hi"}]})
    assert r.status_code == 400 and "Streaming" in r.json()["error"]["message"]
