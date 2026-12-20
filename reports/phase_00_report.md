# Phase 0 Report — Reconnaissance and research framing

**Date:** 2026-12-21 · **Gate:** PASS (one item carried to Phase 1)

## What changed
- Validated all 13 phases → `reports/phase_validation.md`
- Scaffolded the missing kit pieces: `pyproject.toml`, `Makefile`, `.gitignore`, `src/aico/`, `config/`, `templates/`, `research/`
- Built an evidence-based coverage probe against SEC EDGAR (13 companies × 10 metrics)
- Locked RQ1, chose the V1 universe, documented risks and decisions

## Files created / modified
| File | Purpose |
|---|---|
| `src/aico/settings.py` | Env-based settings; SEC User-Agent from `.env` |
| `src/aico/sources/sec_client.py` | Rate-limited, retrying, caching SEC client with provenance sidecars |
| `src/aico/coverage.py` | Pure coverage logic (duration buckets, dedupe, TTM guard) |
| `scripts/phase0_coverage_probe.py` | Runs the probe, writes CSVs |
| `config/companies.yaml`, `config/metric_tags.yaml` | Candidate universe with rationale; metric → XBRL tags |
| `tests/test_coverage.py`, `tests/test_sec_client.py` | 9 offline tests |
| `reports/research_questions.md`, `reports/source_coverage_plan.md` | Roadmap deliverables |
| `reports/source_coverage_matrix.csv`, `reports/filer_profile.csv` | Probe output |
| `DECISION_LOG.md` | 6 Phase 0 decisions (all Accepted) |
| `.env.example` | + `SEC_USER_AGENT`, `SEC_MAX_REQUESTS_PER_SECOND`, `AICO_DATA_DIR` |
| `templates/*` (3), `research/CURRENT_CONTEXT_2026-12-17.md` | Previously referenced but missing |

## Tests
- `pytest`: 9 passed (offline; HTTP is mocked)
- `ruff check`: clean
- Live probe: 26 SEC requests, ~12 s, all HTTP 200

## Bug found and fixed during the phase
Amazon showed 74 "fiscal years" of capex. Its 10-Q cash-flow statement includes trailing-twelve-month columns, and these are ~365 days long. A period now counts as FY only if it appears in an annual report (10-K/20-F). There is a regression test for this.

## Gate check
| Criterion | Result |
|---|---|
| MVP question measurable | ✅ RQ1 with named formulas, units and period |
| Every company has a rationale | ✅ `config/companies.yaml` |
| A source exists for each required metric | ✅ for all FACT metrics. ⚠️ Segment revenue (the AI exposure proxy) needs dimensional XBRL, not companyfacts; **path to be validated in Phase 1** |
| Scope fits one MVP | ✅ 11-company panel |
| Limitations explicit | ✅ coverage caveats 1–8, risk table |

## Open questions
1. Market-data provider (licensing): decide in Phase 1.
2. Your SEC User-Agent contact in `.env`.
3. ~~Proposed decisions~~ — all approved 2026-12-21.
4. Anthropic IPO arithmetic: $91.6B + $26.0B ≠ $119.5B. Resolve from the 424B4 in Phase 4.
