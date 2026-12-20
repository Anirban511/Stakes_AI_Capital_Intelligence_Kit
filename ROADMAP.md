# Sequential Roadmap and Phase Gates

The agent must execute these phases in order. Each phase has a gate. If a gate fails, fix it before moving on.

## Phase 0 — Repository reconnaissance and research framing

**Goal:** Understand the product and lock the first analytical question before coding.

Tasks:
1. Read all root-level project documents and `AGENTS.md`.
2. Confirm runtime, environment and repository state.
3. Create `reports/research_questions.md` with 3 candidate research questions.
4. Select one primary question for V1: `How is AI-related capital expenditure evolving relative to monetisation proxies, operating cash flow and market expectations across the AI value chain?`
5. Define the company universe (start with 8–12 companies) and each company's value-chain tags.
6. Create a source coverage matrix: company × filing type × reporting period × available metric.
7. Record open questions and decisions.

**Gate:** The scope is small enough to build in one MVP, every company has a rationale, and a source exists for each required metric. Do not build a dashboard yet.

## Phase 1 — Source validation and data contracts

**Goal:** Prove that the data can be collected legally and consistently.

Tasks:
1. Validate SEC EDGAR access and identify company CIKs/tickers.
2. Validate investor-relations sources and filing coverage.
3. Select one market data provider and verify its API plan, terms, historical coverage and redistribution rules.
4. Select energy/macro sources only for metrics needed by a named analysis.
5. Define field-level contracts and source metadata.
6. Create source adapters with rate limits, retries, caching and structured errors.
7. Create source cards using `templates/DATA_SOURCE_CARD_TEMPLATE.md`.

**Gate:** At least 3 companies can be ingested end-to-end from primary filings; data terms are documented; source fields map to a reviewed data dictionary.

## Phase 2 — Raw ingestion and data quality

**Goal:** Build an auditable raw layer.

Tasks:
1. Implement company master and SEC filing discovery.
2. Download/query permitted company facts and filings.
3. Store raw facts with accession, form, filing date, reporting period, unit and source URL.
4. Add idempotent incremental loads and backfill support.
5. Add tests for duplicate records, missing identifiers, invalid periods, unexpected units and source payload changes.
6. Generate ingestion run logs and a data coverage report.

**Gate:** Re-running ingestion produces no duplicate observations; raw data can be traced back to a source; at least 3 filings per company are represented where available.

## Phase 3 — Financial standardisation and SQL analytics

**Goal:** Create a comparable, explainable analytical warehouse.

Tasks:
1. Build curated company-period financial facts.
2. Standardise revenue, capex, operating income, operating cash flow, free cash flow, R&D, depreciation and debt/lease measures.
3. Keep raw tag, source value and normalised value side by side.
4. Convert YTD quarterly facts to discrete quarters only with a documented calculation.
5. Preserve fiscal period and calendar period.
6. Create SQL marts and dbt tests (or equivalent SQL/Python tests).
7. Generate company coverage and comparability reports.

**Gate:** Key derived metrics reconcile with filing values and formula checks. Cross-company charts mark non-comparable items or exclude them.

## Phase 4 — Capital events and AI value-chain map

**Goal:** Explain who is funding and building the AI stack.

Tasks:
1. Create event schema for capex guidance, funding, IPOs, debt, credit facilities, partnerships, purchase commitments, leases, acquisitions and data-centre/power projects.
2. Distinguish announced, committed, funded, spent and operational states.
3. Add primary source links and announcement dates.
4. Create company/counterparty relationships.
5. Build value-chain graph and capital-event timeline.
6. Add the Anthropic IPO case study and OpenAI confidential S-1 status with correct status labels as of the data cut-off.

**Gate:** Every event in the initial timeline has a source, event date, publication date, amount basis and status. No duplicate capital is counted in two categories without an explicit relationship.

## Phase 5 — Market data and event-study research

**Goal:** Move from financial statement trends to market expectations.

Tasks:
1. Integrate market data from the selected permitted provider.
2. Load suitable benchmarks and trading calendars.
3. Calculate daily returns, rolling volatility, drawdowns and relative returns.
4. Define a pre-registered event list: earnings, capex guidance, IPO pricing/first trade, major financing, product launches or regulatory shocks.
5. Specify estimation and event windows before calculating results.
6. Calculate market-model abnormal returns and cumulative abnormal returns.
7. Add robustness checks and overlapping-event warnings.

**Gate:** Event-study output is reproducible, includes benchmark and window definitions, and clearly states that abnormal returns are not proof of causation.

## Phase 6 — Monetisation, productivity and scenario modelling

**Goal:** Assess whether spending has a plausible path to economic return.

Tasks:
1. Separate disclosed AI revenue from cloud/software segment proxies and management commentary.
2. Calculate capex intensity, FCF conversion, operating margin trends and selected return metrics.
3. Build a scenario model for slower demand, lower utilisation, inference price compression, increased power costs and higher financing rates.
4. Add low/base/high assumptions with a source or explicit analyst rationale.
5. Run sensitivity analysis and identify key drivers.
6. Compare model results with historical ranges and disclose limitations.

**Gate:** Scenario results can be recreated from assumptions; no hidden estimates are described as facts; sensitivity charts show which assumptions drive the outcome.

## Phase 7 — Workforce and technology adoption intelligence

**Goal:** Examine how the AI buildout is reflected in skills and hiring demand.

Tasks:
1. Choose a small group of companies and approved career-posting sources.
2. Record snapshots over time rather than only current listings.
3. Build canonical skill taxonomy: data engineering, ML, inference, distributed systems, GPU/CUDA, cloud, networking, data centre, power/electrical, agent frameworks, evaluation, safety, security and product analytics.
4. Classify roles and skills using transparent rules or an NLP model with human review.
5. Compare posting mix across company/value-chain groups.
6. Add official labor-market context (BLS/O*NET/WEF/Stanford AI Index) without treating US data as India data.
7. Test relationships with capex and company announcements descriptively; do not claim causation.

**Gate:** Each job posting is deduplicated and time-stamped; classification precision is reviewed; no posting is presented as an actual hire.

## Phase 8 — Supervised ML: financial stress classification

**Goal:** Build a leakage-safe classification experiment using XGBoost and AdaBoost, with transparent baselines.

Tasks:
1. Read `ML_EXPERIMENTS.md` fully and create `reports/ml_classification_plan.md`.
2. Audit the available company-period panel and define an observable future financial-stress label. If labels or sample size are inadequate, document the limitation and do not fabricate labels.
3. Construct point-in-time features; preserve filing/publication timestamps and exclude unavailable-at-prediction-time data.
4. Implement prevalence and Logistic Regression baselines.
5. Train AdaBoostClassifier and XGBClassifier on identical chronological folds.
6. Tune only within training folds; handle imbalance only within training folds.
7. Report PR-AUC, precision, recall, F1, calibration, confusion matrix, threshold choice and per-company errors.
8. Record model configuration, feature list, data cut-off and run metrics.

**Gate:** A defensible label exists, leakage tests pass, baselines and both boosted models are compared fairly, and limitations are documented. If the dataset is too small, publish a feasibility report instead of a misleading model.

## Phase 9 — Forecasting: investment and financial trends

**Goal:** Forecast a selected financial metric and test whether ML improves on simple baselines.

Tasks:
1. Read `ML_EXPERIMENTS.md` and define one primary one-quarter-ahead target (revenue or reported capex recommended).
2. Build last-value and seasonal-naive baselines.
3. Create lagged and rolling features using only data available at each forecast origin.
4. Train AdaBoostRegressor and XGBRegressor on rolling-origin folds.
5. Compare MAE, RMSE and WAPE/sMAPE where appropriate, including per-company results.
6. Analyse residuals, forecast bias and uncertainty; compare with naive baselines.
7. Save experiment metadata and reproducible predictions.

**Gate:** No look-ahead leakage; the ML model is compared with baselines; the forecast is labelled as a model estimate, never company guidance. If ML does not outperform the baseline, report that result honestly.

## Phase 10 — NLP and LLM-assisted extraction

**Goal:** Extract and classify AI investment, financial and workforce signals from permitted unstructured documents.

Tasks:
1. Read `NLP_EXTRACTION.md` and define a manually labelled gold dataset.
2. Implement FinBERT financial sentiment inference and evaluate against human labels.
3. Implement sentence-embedding-assisted semantic matching for job skills and document retrieval.
4. Implement provider-configurable LLM structured extraction with schema-constrained JSON and exact evidence spans.
5. Add deterministic validation, duplicate detection, entity resolution and human-review queues.
6. Compare rule-based, LLM and hybrid extraction on held-out documents.
7. Store model/prompt versions, source spans, confidence and review status.

**Gate:** Extraction metrics and evidence-span correctness are reported; high-impact financial facts require human approval; no model-generated value enters curated financial tables without review.

## Phase 11 — Dashboard, research report and deployment

**Goal:** Turn the analytical system into a usable portfolio product.

Tasks:
1. Implement dashboard pages in `DASHBOARD_SPEC.md`.
2. Add filters, source drilldowns, methodology tooltips and data freshness indicators.
3. Add data export where terms allow.
4. Write 2–3 research notes using `templates/RESEARCH_NOTE_TEMPLATE.md`.
5. Add installation instructions, sample screenshots and a demo dataset that is legally redistributable.
6. Add Docker and CI checks.
7. Deploy a public read-only demo.
8. Prepare an analyst presentation and placement-ready resume bullets based only on actual results.

**Gate:** A new user can run the project or access the demo, understand the core thesis in 2 minutes, inspect sources and reproduce the key analysis.

## Phase 12 — Optional AI research copilot

Only after the analytical product works.

Tasks:
1. Add retrieval over public filings, company releases and internal research notes.
2. Support source-grounded question answering with citations and quoted source spans.
3. Add assisted extraction of financial events and job skills.
4. Require human approval for material financial facts.
5. Measure extraction precision/recall and citation correctness.
6. Add trace logging and prompt/model versioning.

**Gate:** The copilot is demonstrably more useful than search/filtering alone and does not introduce unverified facts.
