"""Runtime settings read from environment / .env. Secrets never live in code."""

from __future__ import annotations

import os
import warnings
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Used only when the user has not configured their own contact. SEC asks automated
# clients to identify themselves; set SEC_USER_AGENT in .env before running real ingestion.
_FALLBACK_SEC_UA = "AICO-research-kit admin@example.com"


@dataclass(frozen=True)
class Settings:
    sec_user_agent: str
    sec_max_rps: float
    data_dir: Path


def load_settings() -> Settings:
    load_dotenv(PROJECT_ROOT / ".env")
    ua = os.getenv("SEC_USER_AGENT", "").strip().strip('"')
    if not ua or "your-email" in ua:
        warnings.warn(
            "SEC_USER_AGENT not configured in .env; using a generic fallback. "
            "Set your own contact before running scheduled ingestion.",
            stacklevel=2,
        )
        ua = _FALLBACK_SEC_UA
    data_dir = Path(os.getenv("AICO_DATA_DIR", "data"))
    if not data_dir.is_absolute():
        data_dir = PROJECT_ROOT / data_dir
    return Settings(
        sec_user_agent=ua,
        sec_max_rps=float(os.getenv("SEC_MAX_REQUESTS_PER_SECOND", "5")),
        data_dir=data_dir,
    )
