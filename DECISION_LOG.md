# Decision Log

Record major decisions using this format:

## YYYY-MM-DD — Decision title

- **Status:** Proposed / Accepted / Superseded
- **Context:** What problem prompted the decision?
- **Decision:** What will be done?
- **Alternatives considered:** What else was possible?
- **Consequences:** Trade-offs and implications.
- **Evidence:** Sources, tests or measurements supporting the decision.

## Initial decisions

### 2026-12-17 — Research-led product, not a stock predictor

- **Status:** Accepted
- **Context:** A project about the AI investment cycle can become a generic price-prediction model if not scoped carefully.
- **Decision:** Position AICO as a capital allocation, infrastructure economics, monetisation, market response and workforce intelligence platform.
- **Consequences:** The MVP prioritises financial statements, primary sources, company comparisons and event studies. Exact stock-price prediction is out of scope.

### 2026-12-17 — Separate actual capex from AI-specific investment

- **Status:** Accepted
- **Context:** Many companies disclose total capex, while AI-specific expenditure is not consistently disclosed.
- **Decision:** Store company-reported capex as reported and classify any AI-specific estimate or proxy separately.
- **Consequences:** Cross-company comparisons require metric-basis warnings and may use a smaller comparable cohort.

### 2026-12-17 — Add labour-market analytics as a secondary module

- **Status:** Accepted
- **Context:** The project should connect infrastructure expansion to changes in technical skill demand without asserting unsupported causality.
- **Decision:** Track public job postings and canonical skill families over time; use official labour reports for context.
- **Consequences:** Posting counts represent advertised demand, not hires or employment effects.


## Decision: Add two supervised ML experiments and a hybrid NLP extraction layer

**Decision:** Include financial stress/resilience classification and one-quarter-ahead financial forecasting using Logistic Regression / naive baselines, AdaBoost and XGBoost. Add FinBERT for financial sentiment, sentence-transformer embeddings for semantic matching, and provider-configurable schema-constrained LLM extraction with human approval.

**Rationale:** These methods cover core placement-relevant ML concepts while remaining connected to AICO's research questions. Baselines and leakage-safe validation are mandatory; models are not included merely to increase algorithm count.

**Trade-offs:** Company-level quarterly datasets may be small and labels may be sparse. Deep learning is restricted to pretrained NLP components; training a financial transformer from scratch is out of scope. LLM extraction is not an authoritative source and requires evidence spans plus human review.

## Phase 0 decisions (2026-12-21)

### 2026-12-21 — DuckDB single-file warehouse instead of PostgreSQL + DuckDB
- **Status:** Accepted (owner approved 2026-12-21)
- **Context:** ARCHITECTURE.md lists PostgreSQL and Parquet/DuckDB. The MVP has one writer, megabytes of data and no concurrent app writes.
- **Decision:** Parquet for raw landing, one DuckDB file for silver/gold, and dbt-duckdb in Phase 3. Postgres stays a documented later option.
- **Alternatives considered:** Postgres only (needs a server to run, back up and host); both (two systems to keep in sync).
- **Consequences:** Zero ops, and the SQL skills are the same. Revisit if the dashboard needs concurrent writes or multiple users.
- **Evidence:** `reports/phase_validation.md` A1.

### 2026-12-21 — Separate reporting universe from modelling panel
- **Status:** Accepted (owner approved 2026-12-21)
- **Context:** 11 mega-caps give too few "stress" periods for classification (Phase 8).
- **Decision:** Keep the 11-company reporting panel for dashboards. Build a separate modelling panel of ~100–150 US tech/semi/software filers (by SIC code) for Phases 8–9. Ingestion code must not hard-code the universe.
- **Consequences:** More ingestion volume (still small for SEC). Models describe a broader population than the dashboard.
- **Evidence:** `reports/phase_validation.md` A4.

### 2026-12-21 — V1 universe: 11-company financial panel + 4 event-only entities
- **Status:** Accepted (evidence-based)
- **Decision:** Panel = MSFT, AMZN, GOOGL, META, ORCL, NVDA, AMD, AVGO, MU, CRWV (short_history), EQIX. Event/value-chain only = ANT, TSM, OpenAI, xAI.
- **Alternatives considered:** Including TSM (annual-only IFRS/TWD; not comparable). Including ANT financially (no XBRL facts until its first 10-K).
- **Evidence:** `reports/source_coverage_plan.md` §1–2.

### 2026-12-21 — Comparable window starts 2019Q1
- **Status:** Accepted
- **Context:** ASC 842 lease accounting changes what finance-lease-funded capex looks like from FY2019.
- **Decision:** Headline cross-company comparisons start in 2019Q1. Longer history is shown only with a break marker.

### 2026-12-21 — Tag mapping is per period, not per company
- **Status:** Accepted
- **Evidence:** Alphabet revenue switched tags in 2018 and again in 2025. NVIDIA used an extension tag for capex in FY2013–FY2021.
- **Consequence:** Phase 3 needs a mapping table keyed by (company, metric, valid period) plus reconciliation tests.

### 2026-12-21 — Anthropic IPO: no market-model event study of ANT itself
- **Status:** Accepted (owner approved 2026-12-21)
- **Context:** ANT has traded for ~1 month, so no pre-event estimation window exists.
- **Decision:** Describe ANT's post-listing performance. Event-study the reaction of listed related companies on the IPO pricing date: investors (Alphabet, Amazon), peers/competitors (Meta, Microsoft) and suppliers (NVIDIA, Broadcom). Each one's estimation window is checked for overlapping events (e.g. its own earnings) before it is included.
