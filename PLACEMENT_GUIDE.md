# Placement Guide — What This Project Demonstrates

AICO should be developed as a core analytics/data science product, not merely a finance hobby dashboard.

## 1. Data Analyst / Business Analyst mapping

| Hiring competency | Project evidence |
|---|---|
| SQL | Multi-table joins, CTEs, window functions, period aggregation, cohort and event queries |
| Python | API ingestion, cleaning, analysis, automation and reusable functions |
| Excel/BI thinking | KPI definitions, management-ready reporting, reconciliation and clear exports |
| Business understanding | Capex, revenue, margin, FCF, funding sources, customer/partner concentration |
| Statistics | Hypothesis testing, confidence intervals, regression and event-study interpretation |
| Visualisation | Interactive dashboards and drilldowns |
| Communication | Executive summaries and evidence-backed research memos |

## 2. Data Science mapping

- Time-series exploration and forecasting.
- Panel data and regression.
- Event-study methods.
- NLP entity/event/skill extraction.
- Text classification and validation.
- Anomaly detection on financial/market series.
- Scenario and sensitivity modelling.
- Model evaluation and reproducibility.

Do not force a deep learning model into a problem that is better solved with statistics or transparent rules.

## 3. Data Engineering / Analytics Engineering mapping

- API ingestion and incremental updates.
- Raw/curated/analytical data layers.
- Data modelling and dimensional schema.
- SQL transformations and dbt tests.
- Data contracts and provenance.
- Orchestration, retries and backfills.
- Data quality, lineage and monitoring.
- Docker and CI/CD.

## 4. Technologies to learn in priority order

### Essential
1. Advanced SQL: joins, CTEs, window functions, query plans, indexing.
2. Python for data: pandas, NumPy, requests/httpx, typing, testing.
3. Financial statement literacy: income statement, balance sheet, cash flow statement, capex, FCF, debt, equity and dilution.
4. Statistics: distributions, sampling, confidence intervals, hypothesis tests, regression, time series.
5. Visualisation: Plotly/Streamlit; add Power BI or Tableau for analyst-role fit.
6. Git, pytest, Docker and reproducibility.

### Strong differentiators
- SEC XBRL and filing analysis.
- dbt and data warehouse modelling.
- Market/event-study methods.
- NLP and information extraction with evidence spans.
- MLflow or experiment tracking if multiple models are introduced.
- Prefect or Airflow for orchestration.

### Optional later
- Spark, Kafka, Kubernetes, vector databases, LLM research copilot, multi-agent workflows.
- Do not learn all optional tools before shipping the MVP.

## 5. Recommended resume variants

### Data Analyst / Business Analyst resume
Lead with:
- Business question and research output.
- SQL data marts and KPI framework.
- Company comparison, market event analysis and research memo.
- Clear numbers: companies, filings, periods, observations, events, tests and dashboard users.

### Data Scientist resume
Lead with:
- Event-study / regression / scenario methodology.
- Forecasting or NLP model if validated.
- Out-of-sample metrics, robustness and error analysis.
- Number of events, observations, companies and labelled documents.

### Data Engineer resume
Lead with:
- Number of filings and observations ingested.
- Incremental pipeline, deduplication and backfills.
- Data quality checks, data model and SQL/dbt transformations.
- Reliability metrics, run time, failure handling and CI.

## 6. Resume bullet template

Use only after actual results exist:

- Built an AI capital-intelligence platform integrating `[N]` years of company filings, market observations and `[N]` capital/workforce events across `[N]` firms in `[N]` AI value-chain layers.
- Engineered incremental SEC/XBRL ingestion and a tested financial data model covering revenue, capex, operating cash flow, free cash flow and AI exposure disclosures.
- Conducted `[method]` on `[N]` dated events, estimating `[measured result]` with `[benchmark/window/uncertainty]` and documenting confounders.
- Developed a scenario model evaluating the sensitivity of free cash flow and financing needs to utilisation, inference pricing, energy costs and funding conditions.
- Built an interactive dashboard and research memo with source-level drilldowns and explicit actual/estimate/scenario labels.

Never use “increased company revenue”, “saved $X for a company” or “predicted stock movement” unless a real external pilot or valid experiment supports that claim.

## 7. Interview narrative

A strong 60-second story:

“I became interested in the economics behind the AI race, not just the model releases. I built a data platform to track where capital is going across hyperscalers, model developers and infrastructure suppliers. I standardised reported financial data, compared capex against revenue and free cash flow, analysed market reactions around selected events, and created downside scenarios around utilisation, pricing and financing. I also examined how job-posting skill demand is shifting toward infrastructure and agentic systems. The key challenge was preserving comparability and separating disclosed facts from estimates.”

## 8. Interview questions to prepare

### SQL / analytics
- Calculate trailing-12-month capex and FCF by company.
- Rank companies by capex intensity within a comparable cohort.
- Identify quarter-over-quarter changes and detect missing periods.
- Build an event window around earnings announcements.
- Deduplicate job postings and calculate monthly skill share.

### Statistics / DS
- Why is correlation not causation in capex versus revenue analysis?
- How does an event study calculate abnormal return?
- What creates look-ahead bias in financial data?
- How would you validate a short quarterly time series?
- How would you test whether a skill taxonomy classifier is reliable?
- How would you quantify uncertainty in a scenario model?

### Data engineering
- How do you make SEC ingestion idempotent?
- How do you handle amendments and restatements?
- How do you model raw and curated financial facts?
- How do you reconcile fiscal and calendar quarters?
- What tests prevent unit/currency errors?
- How would you monitor stale or incomplete sources?

### Business/finance
- Why can high revenue growth coexist with weak free cash flow?
- Why is capex not identical to AI capex?
- What is the difference between primary and secondary IPO proceeds?
- Why is a credit facility not the same as cash burn or debt drawn?
- Why might lower inference prices increase demand but reduce revenue per token?


## Added Data Science evidence

The ML layer gives candidates demonstrable experience with supervised classification (Logistic Regression, AdaBoost, XGBoost), regression forecasting (AdaBoostRegressor, XGBRegressor), temporal validation, imbalanced-class metrics, feature engineering, model comparison and residual/error analysis. The NLP layer demonstrates pretrained transformer inference (FinBERT), sentence embeddings, schema-constrained LLM extraction, human-in-the-loop validation and extraction evaluation. Resume claims must use actual measured results from the experiment registry.
