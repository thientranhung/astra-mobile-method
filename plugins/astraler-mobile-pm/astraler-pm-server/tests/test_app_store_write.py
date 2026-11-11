"""update_app_store_metadata's confirm path against a fake App Store Connect (no network, no real key)."""

import asyncio
import json

import httpx
from fastmcp import Client, FastMCP

from pm_assistant.tools import app_store_write as w

VERSIONS = {"data": [{"id": "v1", "attributes": {"versionString": "1.0", "appStoreState": "READY_FOR_SALE"}}], "links": {}}
LOCS = {"data": [{"id": "loc1", "attributes": {"locale": "en-US", "promotionalText": "old"}}], "links": {}}


def run(tmp_path, monkeypatch, patch_reply, **kw):
    sent = []

    def handler(req: httpx.Request) -> httpx.Response:
        if req.method == "PATCH":
            sent.append(json.loads(req.content))
            return patch_reply(req)
        if req.url.path.endswith("/appStoreVersions"):
            return httpx.Response(200, json=VERSIONS)
        if req.url.path.endswith("/appStoreVersionLocalizations"):
            return httpx.Response(200, json=LOCS)
        return httpx.Response(404, json={})

    real = httpx.Client
    monkeypatch.setattr(w.httpx, "Client", lambda **a: real(transport=httpx.MockTransport(handler)))
    monkeypatch.setattr(w, "_headers", lambda: ({}, "TESTKEY"))
    monkeypatch.setattr(w, "_data_dir", lambda: tmp_path)
    mcp = FastMCP("t")
    w.register_app_store_write_tools(mcp)

    async def call():
        async with Client(mcp) as c:
            args = {"app_id": "1", "locale": "en-US", "version": "1.0", **kw}
            return json.loads((await c.call_tool("update_app_store_metadata", args)).content[0].text)
    return asyncio.run(call()), sent


def echo(value):
    return lambda req: httpx.Response(200, json={"data": {"id": "loc1", "attributes": {"promotionalText": value}}})


def audit(tmp_path):
    f = tmp_path / w.AUDIT_FILE
    return [json.loads(x) for x in f.read_text().splitlines()] if f.exists() else []


def test_preview_sends_nothing(tmp_path, monkeypatch):
    r, sent = run(tmp_path, monkeypatch, echo("new"), promotional_text="new")
    assert "preview" in r and not sent and not audit(tmp_path)


def test_confirmed_write_is_checked_and_audited(tmp_path, monkeypatch):
    r, sent = run(tmp_path, monkeypatch, echo("new"), promotional_text="new", confirm=True)
    assert r["results"][0]["updated"] is True
    assert sent[0]["data"]["attributes"] == {"promotionalText": "new"}
    assert len(audit(tmp_path)) == 1


def test_clear_sends_null_and_flags_apple_ignoring_it(tmp_path, monkeypatch):
    r, sent = run(tmp_path, monkeypatch, echo("old"), clear="promotional_text", confirm=True)
    assert sent[0]["data"]["attributes"] == {"promotionalText": None}
    assert "do not hold the new value" in r["results"][0]["error"]


def test_network_error_mid_write_is_audited(tmp_path, monkeypatch):
    def boom(req):
        raise httpx.ConnectError("down")
    r, _ = run(tmp_path, monkeypatch, boom, promotional_text="new", confirm=True)
    assert "Network error" in r["results"][0]["error"]
    assert len(audit(tmp_path)) == 1


def test_required_field_cannot_be_cleared(tmp_path, monkeypatch):
    r, sent = run(tmp_path, monkeypatch, echo(""), clear="description", confirm=True)
    assert "Cannot clear" in r["error"] and not sent
