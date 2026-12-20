# Architecture — AI Capital Intelligence Observatory

## 1. Architecture principles

- **Source first:** raw observations must be traceable to a filing, company statement, public dataset or licensed provider.
- **Separate raw, standardised and analytical layers:** never overwrite company-reported values.
- **Financial semantics matter:** keep reporting period, fiscal year, currency, unit, accounting tag and scope.
- **Incremental and reproducible:** ingestion jobs must be idempotent and rerunnable.
- **Analyst-facing:** every output should expose source, definition, period and limitations.
- **Start modular, not distributed:** PostgreSQL/DuckDB and scheduled Python jobs are adequate for the MVP.

## 2. Logical system

```mermaid
flowchart TD
  A[SEC EDGAR / company IR / IPO documents] --> B[Source connectors]
  C[Market data provider] --> B
  D[Research and macro datasets] --> B
  E[Company career pages / job board APIs] --> B
  B --> F[Raw immutable landing]
  F --> G[Validation and standardisation]
  G --> H[(PostgreSQL curated warehouse)]
  G --> I[(Parquet / DuckDB research marts)]
  H --> J[Metrics and analytical models]
  I --> J
  J --> K[Streamlit / Plotly dashboard]
  J --> L[Research memos / exports]
  F --> M[Source provenance and run logs]
  G --> M
  J --> M
```

## 3. Recommended technology stack

| Layer | MVP choice | Later option | Why |
|---|---|---|---|
| Language | Python 3.11+ | Python 3.12+ | Ecosystem for APIs, data and stats |
| Data wrangling | pandas, NumPy | Polars for larger workloads | EDA and transformations |
| Raw/analytical storage | Parquet + DuckDB | Object storage | Cheap, reproducible local analytics |
| Database | PostgreSQL | Managed cloud Postgres / warehouse | Structured facts and app queries |
| Data modelling | SQL + dbt Core | dbt Cloud | Tested analytical transformations |
| Orchestration | Prefect or simple scheduled CLI | Airflow | Begin with one scheduler, not both |
| Financial data | SEC EDGAR + company IR | Licensed vendor | Primary reported facts |
| Macro/energy | FRED, EIA, public IEA releases | Licensed sources | Rates, energy and macro context |
| Market prices | Provider with permitted API use | Polygon / Finnhub / Alpha Vantage etc. | Public-market returns |
| Statistics | SciPy, statsmodels | R where useful | Event studies and regression |
| ML | scikit-learn, XGBoost / LightGBM | PyTorch only if justified | Forecasting, classification and text |
| Visualisation | Plotly + Streamlit | React frontend | Interactive analysis |
| API | FastAPI (optional in V1) | — | Separate API if needed |
| Quality | pytest, Ruff, mypy | Great Expectations if justified | Reliability |
| CI/CD | GitHub Actions | Cloud deployments | Reproducible checks |
| Deployment | Docker | Cloud hosting | Easy demo and portability |

Do not add Kafka, Spark, Kubernetes, vLLM or a GPU just to make the stack look impressive. Add a technology only when a measured requirement justifies it.

## 4. Data layers

### Bronze / raw

Store source payloads or extracted observations close to the original source format. Include:
- `source_id`
- `source_url`
- `retrieved_at`
- `published_at`
- `filing_date`
- `accession_number` where relevant
- `raw_metric_name`
- `raw_value`
- `raw_unit`
- `raw_currency`
- `period_start`
- `period_end`
- `form_type`
- `payload_hash`

Do not place copyrighted or restricted files in the repository. Keep provider payloads locally or in storage only when permitted.

### Silver / standardised

Map raw facts to consistent metric concepts while preserving the original source tag and value. Normalise dates, currencies and units only with recorded conversion metadata. Store fiscal period and calendar period separately.

### Gold / analytical marts

Precomputed tables for:
- Company quarterly/annual financials.
- Capital expenditure and funding events.
- AI-related segment disclosures.
- Market returns and event windows.
- IPO lifecycle and capital raise events.
- Job posting snapshots and skills.
- Scenario assumptions and outputs.

## 5. Core entities and tables

### Dimensions
- `dim_company`: company ID, legal name, ticker, exchange, CIK, domicile, reporting currency, fiscal year end.
- `dim_value_chain`: layer and sub-layer labels.
- `dim_date`: calendar date, month, quarter, year.
- `dim_metric`: standard metric name, definition, unit, sign convention, comparability notes.
- `dim_source`: source name, publisher, URL, source class, license note, reliability tier.
- `dim_event_type`: earnings, capex guidance, IPO, funding, partnership, product launch, regulatory event, workforce event.
- `dim_skill`: canonical skill, aliases, family, evidence rule.

### Facts
- `fact_financial_observation`: company, metric, value, unit, currency, period, form, filing accession, source.
- `fact_capital_event`: event date, announcement date, event type, investor/counterparty, commitment/actual amount, currency, financing instrument, status, source.
- `fact_market_price`: ticker, timestamp, open/high/low/close/adjusted close/volume, provider.
- `fact_event_window_return`: event ID, benchmark, window, raw return, benchmark return, abnormal return, standard error, p-value.
- `fact_job_posting_snapshot`: company, role ID, title, location, department, posted date, first-seen date, last-seen date, status, URL.
- `bridge_job_skill`: posting ID, skill ID, evidence phrase, extraction method, reviewer status.
- `fact_scenario_assumption`: scenario ID, parameter, low/base/high value, rationale, source or analyst-defined flag.
- `fact_scenario_result`: scenario, company, metric, output, sensitivity range, run timestamp.

## 6. Key modules

### Module A — Company and value-chain master

Create a canonical company identity and relationships. Distinguish parent entities, subsidiaries, brands, models/products and public tickers. For example, Claude is a product/model family, not a separate public company. Grok is associated with xAI; record the latest verified corporate relationship instead of assuming a standalone listing.

### Module B — Financial statement standardisation

Ingest XBRL/company-reported facts. Map raw tags to standard metrics. Handle:
- Fiscal versus calendar periods.
- Quarterly versus year-to-date values.
- Restatements and amendments.
- Different capex reporting conventions.
- Segment reporting differences.
- Negative/positive sign conventions for cash flow statements.
- USD versus other currencies.

### Module C — Capital and infrastructure event registry

Store funding, IPO, debt, credit facilities, capex plans, leases, data-centre deals, power contracts, cloud contracts and acquisitions as distinct event types. Each event has a status: `rumoured`, `announced`, `signed`, `approved`, `under_construction`, `operational`, `completed`, `cancelled` or `unknown` where relevant.

### Module D — Market data and event studies

Load licensed daily prices and benchmark indexes. Calculate returns, volatility, drawdowns and event windows. Keep announcement timestamps and market calendars to avoid assigning after-hours announcements to the wrong trading day.

### Module E — Monetisation and unit economics

Track explicitly reported AI-related revenue only when a company discloses it. Otherwise use carefully labelled exposure proxies (cloud segment revenue, AI product subscription/usage disclosures, customer adoption, backlog, etc.). Never call a proxy “AI revenue”.

### Module F — Downside scenario lab

Allow users to adjust capex growth, utilisation, average selling price/inference price, energy costs, depreciation, interest rate and demand growth. Output scenario ranges for free cash flow, capex intensity, margin and financing needs. Clearly state that this is a sensitivity model, not a forecast.

### Module G — Hiring and skill transition

Collect public job posting snapshots from permitted company career APIs/feeds. Classify role families and skill mentions. Track new postings, active postings, role mix and skill composition. A posting is not proof of a hire or an actual headcount change.

### Module H — Research notes and AI-assisted extraction (optional)

Use an LLM to extract candidate event fields or classify job skills only when the output includes a source span and URL. Human verification is mandatory for material financial fields. An LLM must never invent missing figures or citations.

## 7. Deployment topology

MVP:
- Scheduled ingestion jobs run locally or in a small container.
- PostgreSQL stores curated observations and application data.
- Parquet files store larger historical research extracts.
- Streamlit reads analytical marts and exposes filters/drilldowns.
- GitHub Actions runs tests and linting.

Later:
- Separate FastAPI service.
- Object storage for permitted raw data.
- Managed PostgreSQL/warehouse.
- Scheduler with retry and alerting.
- Authentication and role-based access if real users are invited.

## 8. Security and governance

- Keep API keys in environment variables.
- Use least-privilege database accounts.
- Never store personal or confidential HR data.
- Store only public job postings and public company disclosures unless licensed/consented otherwise.
- Do not republish third-party data unless the license allows it.
- Add a `data_license` and `redistribution_allowed` field for every source.
