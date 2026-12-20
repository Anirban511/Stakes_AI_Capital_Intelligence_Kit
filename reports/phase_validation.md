# Phase Validation Report — feasibility and required changes

**Date:** 2026-12-21 · **Scope:** all 13 phases in `ROADMAP.md` (0–11 core, 12 optional) · **Method:** read all 22 kit documents, checked the local environment, probed SEC EDGAR live.

Verdict key: **GO** = buildable as written · **GO with changes** = buildable after the listed change · **AT RISK** = depends on something outside our control; fallback defined.

## 0. Kit-level gaps (found before any phase)

| # | Gap | Evidence | Fix |
|---|---|---|---|
| K1 | Files the README references do not exist: `config/`, `templates/`, `src/`, `research/CURRENT_CONTEXT_2026-12-17.md`, `pyproject.toml`, `Makefile` | directory listing | Create them in Phase 0 (scaffold) — templates and context file now, `src/` grows phase by phase |
| K2 | Phase prompts exist only for 0, 8, 9, 10 | `prompts/` listing | Roadmap tasks are detailed enough; I write the missing prompts as each phase starts |
| K3 | README says `pip install -e ".[dev]"` and `make check` — neither works without `pyproject.toml`/`Makefile` | same | Add both; `make` is available on this machine (winget) |
| K4 | The README's "current-event hook" facts point to a context file that is missing | K1 | Create the file as a *copy of the kit's claims marked UNVERIFIED*; Phase 4 re-verifies each claim from the primary source |
| K5 | `.env.example` has no SEC User-Agent setting, but SEC fair-access requires a contact in the User-Agent | SEC policy, `DATA_SOURCES.md §1` | Add `SEC_USER_AGENT`; you fill in your own contact locally (never committed) |
| K6 | "12 phases" is really 13 (0–12); Phase 12 is marked optional | `ROADMAP.md` | Treat 0–11 as required, 12 as stretch |

## 1. Architecture-level changes

| # | Kit says | Problem | Proposed change |
|---|---|---|---|
| A1 | PostgreSQL warehouse **and** Parquet + DuckDB marts | Two databases for one person's MVP; Postgres adds a server to run, back up and deploy, with no requirement that needs it (data is ~MBs, single writer) | **DuckDB as the single warehouse file + Parquet for raw landing.** Keep a Postgres path as a documented "later" option. Same SQL skills, zero ops. |
| A2 | dbt Core "or equivalent" | dbt is a strong analytics-engineering resume signal | Use **dbt-duckdb** in Phase 3 (models + tests), not earlier |
| A3 | Prefect *or* scheduled CLI | Orchestrator before any pipeline exists = overengineering | A single `python -m aico <command>` CLI + Windows Task Scheduler/cron; Prefect only if Phase 11 needs retries/alerting |
| A4 | ML training universe = the 8–12 dashboard companies | 12 mega-caps × ~60 quarters ≈ 700 rows with almost no "stress" periods → classification is infeasible (the kit itself warns about this) | **Separate the reporting universe (12) from a modelling panel (~100–150 US-listed tech/semi/software filers, chosen by SIC code)**. Same pipeline, larger table. Decided in Phase 8, but Phase 2 ingestion must be universe-agnostic so this is cheap. |

## 2. Phase-by-phase verdicts

| Phase | Verdict | What is feasible | What must change / risk |
|---|---|---|---|
| **0 Framing** | GO | Research questions, universe, coverage matrix | Make the coverage matrix **evidence-based**: query SEC companyfacts per company instead of guessing which metrics exist |
| **1 Source validation & contracts** | GO with changes | SEC EDGAR verified reachable (HTTP 200, 2026-12-21). XBRL `companyfacts` carries `filed` date + accession per fact → point-in-time is possible | Market-data provider choice is a **licensing decision** (see §3). Energy/macro (FRED/EIA) deferred until a named analysis needs it, per the kit's own rule |
| **2 Raw ingestion & DQ** | GO | Idempotent loads keyed on (cik, tag, unit, start, end, accession) | Design for N companies, not 12 (enables A4) |
| **3 Standardisation & SQL** | GO with changes | Tag mapping, YTD→discrete quarters, fiscal vs calendar periods | Fiscal-year diversity is real: NVDA (late Jan), ORCL (May), MU (~Sep), AVGO (~Nov), MSFT (Jun). Calendar alignment rule must be explicit. **TSMC files 20-F/6-K under IFRS** — not comparable with US-GAAP quarterly facts; likely excluded from V1 (Phase 0 probe will confirm) |
| **4 Capital events & value-chain** | GO with changes | Event schema, state machine, relationship graph | Events are curated **by hand from primary sources** (that *is* the analyst work); ~40–80 events is realistic. The 424B4 link in `DATA_SOURCES.md` is a CloudFront mirror — replace with the sec.gov EDGAR filing index |
| **5 Market data & event studies** | GO with changes | Returns, volatility, drawdown, market-model AR/CAR | **Anthropic (ANT) has ~1 month of trading history** → no `[-250,-30]` estimation window exists, so a market-model event study *of the ANT IPO itself is impossible*. Change: treat ANT post-listing performance descriptively, and event-study the **reaction of already-listed related companies** (e.g. AMZN, GOOGL as investors; NVDA as supplier) to the IPO pricing date, plus earnings/capex-guidance events for the 12 |
| **6 Monetisation & scenarios** | GO | Capex intensity, FCF conversion, deterministic scenario model, tornado sensitivity | Explicit AI revenue is rarely disclosed → most rows will be `ai_exposure_proxy` or `not_disclosed`. That is a finding, not a failure |
| **7 Workforce & skills** | AT RISK → GO with changes | Public ATS job-board APIs (Greenhouse/Lever/Ashby-style) used by AI labs and some infra firms | (1) Big-tech career sites generally prohibit scraping → limit to companies with **public job-board APIs**. (2) The phase needs history, and history only accrues from the day collection starts → **start a daily snapshot collector right after Phase 2**, months before Phase 7 analysis |
| **8 Stress classification** | AT RISK → GO with changes | LR / AdaBoost / XGBoost on chronological folds | Needs the expanded panel (A4) to get enough positive labels. Gate keeps the honest exit: if positives are still too few → publish a feasibility report |
| **9 Forecasting** | GO | One-quarter-ahead revenue or capex; seasonal-naive baseline is strong for quarterly financials | Pooled model across the panel; expect the baseline to be hard to beat — report honestly |
| **10 NLP / LLM extraction** | GO with changes | FinBERT and MiniLM run fine on CPU; schema-constrained LLM extraction | A **gold set of 100–200 paragraphs needs human labels — yours**. I can pre-label, but a gold set labelled by the model being evaluated is not gold. Needs an LLM API key (provider configurable; costs are small at this volume) |
| **11 Dashboard & deployment** | GO with changes | Streamlit + Plotly, Docker, GitHub Actions, Streamlit Community Cloud | SEC data is public-domain → redistributable demo dataset. **Raw price series likely not redistributable** on free plans → public demo ships derived outputs (returns, CARs) or omits prices, per provider terms |
| **12 Research copilot (optional)** | GO | Retrieval over filings + cited answers | Only after 11; must beat plain search on a defined eval set |

## 3. Decisions that are yours (asked at the relevant phase)

1. **Market data provider (Phase 1/5):** free tiers (Alpha Vantage, Tiingo, Stooq, yfinance) are "personal use" — fine for local research, not for republishing prices. Recommendation: one free provider for local analysis, public demo shows only derived metrics.
2. **SEC User-Agent contact (Phase 1):** your name/email goes in your local `.env` only.
3. **LLM provider (Phase 10):** OpenAI (kit default) or Anthropic Claude; both support structured output.
4. **Gold-set labelling time (Phase 10):** ~3–5 hours of your annotation.

## 4. Revised execution order (no phase skipped)

`0 → 1 → 2 → (start job-snapshot collector in background) → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → (12)`

The only change in order is that Phase 7's *collector* starts early; its *analysis* stays in sequence.
