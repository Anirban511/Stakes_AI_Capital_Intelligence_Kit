# AI Capital Intelligence Observatory (AICO)

**Project thesis:** Follow the money behind the AI buildout. Measure who is financing compute, where the infrastructure spend is going, whether monetisation and cash generation are keeping pace, how public markets are repricing the sector, and how the demand for AI-related skills is changing.

**Product type:** Research-led data analytics and data science platform with a public interactive dashboard.

**Primary portfolio audience:** Data Analyst, Business Analyst, Product/Strategy Analyst, Data Scientist, Financial Data Analyst and Data Engineer roles at product companies, AI companies, technology firms, investment research teams and consulting organisations.

> This repository is a project kit and execution specification. It is not an investment recommendation, a valuation opinion, or a claim that an AI bubble will or will not burst.

## Why this project exists

The AI buildout is no longer just a story about model launches. It is a connected economic system involving model developers, cloud providers, semiconductor vendors, networking suppliers, data-centre operators, power infrastructure, investors, enterprise customers and skilled workers.

A compelling project should not merely chart AI company stock prices. It should answer a sequence of research questions:

1. **Capital formation:** Who is investing, raising capital, issuing debt, entering partnerships or preparing IPOs?
2. **Infrastructure:** How are capital expenditure, compute commitments, data-centre capacity and energy requirements evolving?
3. **Monetisation:** Are disclosed AI-related products and cloud businesses growing? Are margins, cash flows and capital intensity changing?
4. **Market response:** How do public markets react to earnings, investment announcements, IPO events and changes in expectations?
5. **Downside scenarios:** What happens under slower adoption, lower utilisation, price compression, delayed capacity, higher financing costs or weaker enterprise demand?
6. **Workforce transition:** Which skills and role families are appearing in AI-related job postings, and how does this differ between model labs, hyperscalers, infrastructure firms and traditional technology companies?

## Current-event hook (verified 17 December 2026)

- Anthropic's Class A shares began trading on Nasdaq on **19 November 2026** under ticker `ANT`. Anthropic announced that its IPO closed on 20 November at **$83 per share**. The company said it received approximately **$91.6 billion** from the shares it sold. A separate concurrent private placement of approximately **$26.0 billion** brought the combined gross proceeds of the IPO and placement to approximately **$119.5 billion**. Do not label the $119.5 billion figure as IPO proceeds received by Anthropic.
- OpenAI announced on **8 June 2026** that it had confidentially submitted a draft S-1 to the SEC and explicitly said that it had not decided on timing. A confidential draft submission is not a public listing or an effective registration statement. As of this kit's research cut-off, OpenAI was not publicly listed.
- Gartner forecast worldwide AI spending at approximately **$2.7 trillion in 2026** and AI infrastructure spending at approximately **$2.4 trillion in 2027**. IDC separately reported AI infrastructure spending of **$121.4 billion in Q2 2026** and raised its full-year 2026 forecast to **$521 billion**. These estimates use different taxonomies and scopes; never combine them as if they were the same measure.
- Stanford's 2026 AI Index, using Lightcast US job-posting data, reported 16,541 US AI job postings mentioning “Agentic AI” in 2025 versus 151 in 2024. This is a US job-posting signal, not an India hiring count, not a measure of filled jobs, and not proof that AI capex caused hiring changes.

See [`research/CURRENT_CONTEXT_2026-12-17.md`](research/CURRENT_CONTEXT_2026-12-17.md) and [`DATA_SOURCES.md`](DATA_SOURCES.md) for details and source links.

## Data Science and NLP research layer

AICO includes two mandatory ML experiments and one NLP/LLM extraction layer:

1. **Financial stress/resilience classification:** Logistic Regression baseline versus AdaBoostClassifier and XGBClassifier, with a defensible future-outcome label and chronological validation.
2. **Financial trend forecasting:** naive/seasonal-naive baselines versus AdaBoostRegressor and XGBRegressor, using rolling-origin backtesting for a selected one-quarter-ahead target.
3. **NLP and structured extraction:** FinBERT for financial sentiment, sentence-transformer embeddings for semantic matching, and provider-configurable schema-constrained LLM extraction for capital events with source evidence spans and mandatory human review for material facts.

See [`ML_EXPERIMENTS.md`](ML_EXPERIMENTS.md), [`NLP_EXTRACTION.md`](NLP_EXTRACTION.md) and the sequential phase gates in [`ROADMAP.md`](ROADMAP.md). The ML layer must be omitted or reported as infeasible if sample size, label quality or data coverage is inadequate. AICO does not manufacture labels or promise predictive superiority.

## Product positioning

AICO is an analyst workstation, not a stock-picking bot. It combines a curated company universe, an AI value-chain map, standardised financial facts, capital-flow events, market data, event studies, job-posting signals and transparent scenario models.

### Primary users

- **Business / Data Analysts:** Need clear metrics, comparable company performance, trends, dashboards and defensible business conclusions.
- **Data Scientists:** Need time-series analysis, regression, event studies, NLP classification, anomaly detection, scenario modelling and rigorous evaluation.
- **Data Engineers / Analytics Engineers:** Need reliable ingestion, incremental pipelines, data contracts, dimensional modelling, lineage, tests and reproducible transformations.
- **Technology / Investment Research readers:** Need to understand the relationship between AI investment, infrastructure capacity, monetisation and financial risk.

## Recommended first release

Build a strong minimum viable research product before attempting a sophisticated prediction system.

1. 8–12 carefully selected companies across the AI value chain.
2. 5–8 years of available quarterly/annual financial history where comparable.
3. Standardised revenue, capex, operating income, operating cash flow, free cash flow, R&D, depreciation and balance-sheet measures.
4. A source-backed event database: funding, IPO, partnership, contract, capex guidance, product launch and regulatory events.
5. Daily or weekly public-market price history from a permitted data provider.
6. A first dashboard covering company comparison, capex/cash-flow trends, AI value-chain map and event timeline.
7. One research memo with 3–5 evidence-backed findings and a limitations section.

Do not begin with a large language model agent, a complex forecasting model or a large scraping operation. First establish a trustworthy analytical dataset.

## Repository guide

| File | Purpose |
|---|---|
| `AGENTS.md` | Instructions for any coding/research agent working on this repository |
| `PROJECT_BRIEF.md` | Product mission, scope, audience and research questions |
| `ARCHITECTURE.md` | Data architecture, modules, pipeline and proposed schema |
| `ROADMAP.md` | Sequential phases, gates and acceptance criteria |
| `ANALYST_PLAYBOOK.md` | Required analyst behaviour, research standards and source hierarchy |
| `RESEARCH_METHODOLOGY.md` | Financial analysis, event studies, scenarios, labour analysis and ML methods |
| `METRICS_CATALOG.md` | Metric definitions, formulas and caveats |
| `DATA_SOURCES.md` | Primary data providers, terms and recommended usage |
| `DATA_DICTIONARY.md` | Core table and field definitions |
| `DASHBOARD_SPEC.md` | Dashboard pages, filters, charts and interactions |
| `TESTING_AND_VALIDATION.md` | Data, software, statistical and model test strategy |
| `PLACEMENT_GUIDE.md` | How the project demonstrates DA, DS and DE skills |
| `DECISION_LOG.md` | Record of architectural and analytical decisions |
| `config/` | Company universe and source configuration |
| `prompts/` | Phase-specific instructions to give a coding agent |
| `templates/` | Templates for analyst notes and experiment reports |
| `src/` | Python package starter structure |

## How to start

1. Read `AGENTS.md` fully.
2. Read `PROJECT_BRIEF.md`, `ANALYST_PLAYBOOK.md` and `ROADMAP.md`.
3. Run the Phase 0 prompt in `prompts/00_BOOTSTRAP.md`.
4. Do not let the agent jump to model building or dashboard polish before the data definitions and source-quality gates pass.
5. Use the phase prompts sequentially.

## Local setup

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env  # On Windows, copy .env.example .env
```

Then:

```bash
make check
make test
```

The initial package contains scaffolding only. It does not yet fetch provider data or make investment conclusions.

## Definition of done

The project is portfolio-ready only when it has:

- A reproducible, documented data pipeline.
- Source-level provenance and data-quality checks.
- Explicit definitions for all headline KPIs.
- Comparable financial time series with accounting-period caveats.
- At least one rigorous statistical analysis and one validated ML or scenario model.
- A deployed interactive application or reproducible local demo.
- Tests, a data dictionary, a model/method card and a clear README.
- A concise research memo with findings, limitations and no unsupported causal claims.

## License and usage

No data-provider license is granted by this repository. Respect each provider's terms, rate limits, attribution requirements and commercial-use restrictions. Do not commit API keys, paid datasets, proprietary reports, licensed price feeds or raw data that cannot legally be redistributed.
