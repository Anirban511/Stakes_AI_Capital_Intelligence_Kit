"""Offline tests for SecClient using httpx.MockTransport (no real SEC calls)."""

import json

import httpx
import pytest

from aico.sources.sec_client import SecClient, SecFetchError


def make_client(tmp_path, handler, max_attempts=4):
    http = httpx.Client(transport=httpx.MockTransport(handler))
    return SecClient(
        "test-agent test@example.com",
        tmp_path,
        max_rps=1000,
        max_attempts=max_attempts,
        http=http,
        sleep=lambda s: None,
    )


def test_caches_payload_with_provenance(tmp_path):
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"ok": True})

    client = make_client(tmp_path, handler)
    first = client.get_json("https://example.test/a", "k/a")
    second = client.get_json("https://example.test/a", "k/a")
    assert first.data == {"ok": True} and not first.from_cache
    assert second.from_cache and len(calls) == 1  # second call served from disk
    meta = json.loads((tmp_path / "k/a.meta.json").read_text())
    assert meta["sha256"] == first.sha256 and meta["url"] == "https://example.test/a"


def test_retries_transient_errors_then_succeeds(tmp_path):
    responses = iter([httpx.Response(503), httpx.Response(429), httpx.Response(200, json=[1])])
    client = make_client(tmp_path, lambda r: next(responses))
    assert client.get_json("https://example.test/b", "b").data == [1]


def test_non_retryable_error_fails_fast(tmp_path):
    calls = []

    def handler(request):
        calls.append(1)
        return httpx.Response(404)

    client = make_client(tmp_path, handler)
    with pytest.raises(SecFetchError) as err:
        client.get_json("https://example.test/c", "c")
    assert err.value.status == 404 and len(calls) == 1


def test_sends_user_agent(tmp_path):
    seen = {}

    def handler(request):
        seen["ua"] = request.headers.get("user-agent")
        return httpx.Response(200, json={})

    # The User-Agent is set on the client the SecClient builds, so build it for real here.
    client = SecClient("my-agent me@example.com", tmp_path, max_rps=1000, sleep=lambda s: None)
    client.http = httpx.Client(transport=httpx.MockTransport(handler), headers=client.http.headers)
    client.get_json("https://example.test/d", "d")
    assert seen["ua"] == "my-agent me@example.com"
