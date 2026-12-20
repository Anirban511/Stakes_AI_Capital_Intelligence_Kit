"""Pure functions that turn an SEC companyfacts payload into a coverage summary.

No network, no files: easy to unit-test with tiny hand-built payloads.

Key idea: a single XBRL fact row looks like
    {"start": "2024-07-01", "end": "2024-09-30", "val": 6.5e10, "accn": "...",
     "fy": 2025, "fp": "Q1", "form": "10-Q", "filed": "2024-10-30", "frame": "CY2024Q3"}
The same (start, end) value is repeated in later filings as a prior-year comparative,
so we deduplicate on (start, end) before counting periods.
"""

from __future__ import annotations

from datetime import date

PERIODIC_FORMS = {"10-K", "10-Q", "20-F", "10-K/A", "10-Q/A", "20-F/A"}

# Duration buckets in days. Fiscal calendars (52/53-week years) make exact lengths vary.
_BUCKETS = [("Q", 75, 105), ("H1", 170, 195), ("9M", 260, 285), ("FY", 350, 380)]


def classify_duration(start: str | None, end: str) -> str:
    """Return 'instant', 'Q', 'H1', '9M', 'FY' or 'other' for a fact's period."""
    if not start:
        return "instant"
    days = (date.fromisoformat(end) - date.fromisoformat(start)).days
    for label, lo, hi in _BUCKETS:
        if lo <= days <= hi:
            return label
    return "other"


def summarize_metric(tag_payloads: dict[str, dict], period_type: str) -> dict:
    """Summarise coverage for ONE standard metric across all candidate tags found.

    tag_payloads: {tag_name: companyfacts["facts"][taxonomy][tag_name]} for tags that exist.
    Returns counts plus every tag actually used, with its first/last period end — tag switches
    over time are a Phase 3 mapping problem we want to surface now, not discover later.
    """
    tags_used: list[str] = []
    units: set[str] = set()
    periods: dict[tuple[str | None, str], str] = {}  # (start, end) -> bucket, deduped
    in_annual_report: set[tuple[str | None, str]] = set()

    for tag, payload in tag_payloads.items():
        tag_ends: list[str] = []
        for unit, rows in payload.get("units", {}).items():
            for row in rows:
                form = row.get("form", "")
                if form not in PERIODIC_FORMS:
                    continue  # skip S-1/8-K copies; periodic reports are the system of record
                units.add(unit)
                key = (row.get("start"), row["end"])
                periods.setdefault(key, classify_duration(row.get("start"), row["end"]))
                if form.startswith(("10-K", "20-F")):
                    in_annual_report.add(key)
                tag_ends.append(row["end"])
        if tag_ends:
            tags_used.append(f"{tag} ({min(tag_ends)[:7]}..{max(tag_ends)[:7]})")

    # A ~365-day period is a fiscal year ONLY if an annual report contains it.
    # Otherwise it is a trailing-twelve-month (TTM) column in a 10-Q (Amazon does this),
    # which looks identical by duration but must never be treated as a fiscal year.
    def bucket_of(key: tuple[str | None, str]) -> str:
        b = periods[key]
        if b == "FY" and key not in in_annual_report:
            return "TTM"
        return b

    ends = sorted(end for (_, end) in periods)
    buckets = [bucket_of(k) for k in periods]
    fy_count = buckets.count("FY")
    q_direct = buckets.count("Q")
    if period_type == "instant":
        quarters_available = len({end for (start, end) in periods if start is None})
    else:
        # Upper bound: a quarter-end is "available" if a 3-month value exists or can be
        # derived from YTD values (H1, 9M, FY minus 9M). Phase 3 verifies each derivation.
        quarters_available = len(
            {end for (s, end) in periods if bucket_of((s, end)) in {"Q", "H1", "9M", "FY"}}
        )

    if not periods:
        status = "none"
    elif (period_type == "instant" and quarters_available >= 16) or (
        period_type == "duration" and fy_count >= 5 and quarters_available >= 16
    ):
        status = "good"
    else:
        status = "partial"

    return {
        "status": status,
        "units": ",".join(sorted(units)),
        "fy_count": fy_count,
        "q_direct": q_direct,
        "quarters_available": quarters_available,
        "earliest_end": ends[0] if ends else None,
        "latest_end": ends[-1] if ends else None,
        "tags_used": "; ".join(tags_used),
    }


def find_metric_tags(facts: dict, metric_spec: dict) -> tuple[str | None, dict[str, dict]]:
    """Return (taxonomy, {tag: payload}) for the first taxonomy that has any candidate tag."""
    for taxonomy in ("us-gaap", "ifrs-full"):
        found = {
            tag: facts[taxonomy][tag]
            for tag in metric_spec.get(taxonomy, [])
            if tag in facts.get(taxonomy, {})
        }
        if found:
            return taxonomy, found
    return None, {}
