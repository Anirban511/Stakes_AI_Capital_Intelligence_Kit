"""Minimal, polite SEC EDGAR JSON client.

Responsibilities (and nothing more):
  1. Identify ourselves with a User-Agent (SEC fair-access policy).
  2. Rate-limit below SEC's 10 requests/second ceiling.
  3. Retry transient failures (429 / 5xx / network) with exponential backoff.
  4. Cache every raw payload on disk with a provenance sidecar
     (url, retrieved_at UTC, sha256) so later phases can trace a value to its bytes.

Phase 1 hardens this into a full source adapter with data contracts and tests.
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import httpx

RETRYABLE_STATUS = {429, 500, 502, 503, 504}


class SecFetchError(RuntimeError):
    """Structured error: callers can log url/status/attempts instead of a bare traceback."""

    def __init__(self, url: str, status: int | None, attempts: int, detail: str = ""):
        self.url, self.status, self.attempts = url, status, attempts
        super().__init__(f"SEC fetch failed url={url} status={status} attempts={attempts} {detail}")


@dataclass
class FetchResult:
    data: Any
    url: str
    retrieved_at: str  # ISO-8601 UTC
    sha256: str
    from_cache: bool


class SecClient:
    def __init__(
        self,
        user_agent: str,
        cache_dir: Path,
        max_rps: float = 5.0,
        max_attempts: int = 4,
        http: httpx.Client | None = None,
        sleep=time.sleep,
    ):
        self.cache_dir = Path(cache_dir)
        self.min_interval = 1.0 / max_rps
        self.max_attempts = max_attempts
        self._last_request = 0.0
        self._sleep = sleep  # injectable so tests don't actually wait
        self.http = http or httpx.Client(
            headers={"User-Agent": user_agent, "Accept-Encoding": "gzip, deflate"},
            timeout=30.0,
        )

    # ---- public -----------------------------------------------------------
    def get_json(self, url: str, cache_key: str, refresh: bool = False) -> FetchResult:
        body_path = self.cache_dir / f"{cache_key}.json"
        meta_path = self.cache_dir / f"{cache_key}.meta.json"
        if body_path.exists() and meta_path.exists() and not refresh:
            meta = json.loads(meta_path.read_text())
            return FetchResult(
                json.loads(body_path.read_bytes()), url, meta["retrieved_at"], meta["sha256"], True
            )

        raw = self._fetch_with_retry(url)
        retrieved_at = datetime.now(UTC).isoformat(timespec="seconds")
        digest = hashlib.sha256(raw).hexdigest()
        body_path.parent.mkdir(parents=True, exist_ok=True)
        body_path.write_bytes(raw)
        meta_path.write_text(
            json.dumps({"url": url, "retrieved_at": retrieved_at, "sha256": digest}, indent=2)
        )
        return FetchResult(json.loads(raw), url, retrieved_at, digest, False)

    # ---- internals --------------------------------------------------------
    def _throttle(self) -> None:
        wait = self.min_interval - (time.monotonic() - self._last_request)
        if wait > 0:
            self._sleep(wait)
        self._last_request = time.monotonic()

    def _fetch_with_retry(self, url: str) -> bytes:
        status: int | None = None
        for attempt in range(1, self.max_attempts + 1):
            self._throttle()
            try:
                resp = self.http.get(url)
                status = resp.status_code
                if status == 200:
                    return resp.content
                if status not in RETRYABLE_STATUS:
                    # 403 (bad User-Agent) / 404 (no XBRL facts) are not worth retrying.
                    raise SecFetchError(url, status, attempt, "non-retryable")
            except httpx.TransportError as exc:
                status = None
                if attempt == self.max_attempts:
                    raise SecFetchError(url, None, attempt, repr(exc)) from exc
            if attempt < self.max_attempts:
                self._sleep(2 ** (attempt - 1))  # 1s, 2s, 4s ...
        raise SecFetchError(url, status, self.max_attempts, "retries exhausted")


def submissions_url(cik: int) -> str:
    return f"https://data.sec.gov/submissions/CIK{cik:010d}.json"


def companyfacts_url(cik: int) -> str:
    return f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
