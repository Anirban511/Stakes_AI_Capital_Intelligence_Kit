# Project Brief — AI Capital Intelligence Observatory

## 1. One-line description

A research and analytics platform tracking the AI investment cycle: capital formation, infrastructure buildout, monetisation, financial performance, public-market reactions and workforce skill demand.

## 2. The story

The AI competition is often framed as a race to release the strongest model. That is only one layer. The broader competition requires capital, compute, chips, cloud capacity, data centres, electricity, talent, enterprise distribution and recurring customer revenue.

The central analytical tension is that infrastructure investment is visible and often large, while the eventual return on that investment can be uncertain, delayed or unevenly disclosed. Public markets must form expectations before all the economic outcomes are observable.

AICO investigates that tension with public evidence and transparent models.

## 3. Primary research question

**How is capital moving through the AI value chain, and what evidence exists that infrastructure investment is converting into monetisation, cash generation and sustainable returns?**

## 4. Supporting research questions

### Capital and infrastructure
- How have capex, R&D and disclosed AI-related investment changed across hyperscalers, model developers and infrastructure suppliers?
- How much of the spending is funded by operating cash flow versus debt, equity, leases, partnerships or other arrangements?
- Which companies depend on a small number of counterparties, customers or suppliers?
- How do company guidance and actual reported spending differ?

### Monetisation and financial performance
- Are cloud, software, advertising or other relevant segments growing alongside investment?
- How are operating margins, free cash flow, depreciation, financing costs and returns on invested capital changing?
- What is disclosed explicitly as AI revenue, and what is only a proxy for AI exposure?
- Which business models have different economics: model API, subscription software, cloud infrastructure, semiconductors, networking and data-centre operations?

### Public markets and capital markets
- How do public stocks react around earnings, capex guidance, AI product announcements, IPO events and major financing announcements?
- How have valuation multiples and market expectations changed?
- What can be learned from Anthropic's 2026 IPO and the public/private transition of AI firms?
- How do credit conditions and financing costs affect capital-intensive companies?

### Downside and upside scenarios
- What if enterprise AI adoption is slower than expected?
- What if inference prices compress faster than volume grows?
- What if data-centre utilisation is lower than forecast?
- What if financing costs remain elevated?
- What if chip supply, grid connections or power costs delay capacity?
- Which companies and value-chain layers appear more exposed under each scenario?

### Hiring and skills
- Are AI infrastructure firms hiring for power, networking, data-centre operations and systems engineering?
- Are model companies hiring for research, inference optimisation, evaluation, safety, product engineering and enterprise deployment?
- Are AI job postings shifting from prompt/chatbot skills toward agents, orchestration, data engineering and deployment skills?
- Which analytical and engineering capabilities are most visible in the company's current job descriptions?

## 5. Primary users and decisions supported

| User | Decision supported |
|---|---|
| Data/business analyst | Explain financial/operational movements and produce reliable KPI reporting |
| Data scientist | Test whether observed patterns are statistically meaningful and build scenario/forecast models |
| Data engineer | Deliver validated, auditable financial and event datasets |
| Technology strategist | Understand competitive positioning and infrastructure dependencies |
| Equity/industry researcher | Compare company economics and interpret market responses without personalised advice |
| Recruiter/interviewer | See evidence of SQL, Python, statistics, finance literacy, ML, data modelling and communication |

## 6. Company universe and value-chain layers

Start with a manageable universe. Expand only after the first group is working.

### A. Hyperscalers / platform companies
- Microsoft
- Amazon
- Alphabet / Google
- Meta
- Oracle

### B. Semiconductors / hardware / networking
- NVIDIA
- AMD
- Broadcom
- Micron
- TSMC (consider reporting jurisdiction and data availability)
- Selected networking and server vendors only if source coverage is adequate

### C. Model developers / AI applications
- Anthropic (publicly listed in November 2026; ticker ANT)
- OpenAI (confidential draft S-1 submission announced in June 2026; not publicly listed as of this kit's cut-off)
- xAI / Grok (track corporate structure and ownership carefully; don't assume a standalone ticker)
- Other model/application firms only when sufficiently disclosed

### D. Data-centre / AI infrastructure operators
- CoreWeave
- Oracle
- Selected publicly listed colocation or data-centre operators, subject to clear classification

A company may operate in more than one layer. Store multiple value-chain tags rather than force a simplistic single category.

## 7. Scope: first release

### Must have
- Company master and value-chain map.
- SEC/company financial ingestion for selected US-listed firms.
- Financial metric standardisation and comparability notes.
- Capex, cash-flow and revenue trend analysis.
- AI-related deal/event timeline.
- Market-price dataset from a permitted source.
- Basic event-study engine for selected dated events.
- IPO/capital raise tracker with state definitions.
- Research memo and source citations.
- Interactive Streamlit dashboard.

### Should have
- AI monetisation disclosure tracker.
- Job-posting/skills snapshot pipeline for selected company career boards.
- Energy/power data context.
- Scenario lab for capex, utilisation, pricing and financing assumptions.
- NLP extraction of event/skill mentions with human review.

### Could have later
- Supplier/customer network graph.
- Credit spread and debt-market monitor.
- Geographic data-centre capacity map.
- Agent-assisted research workflow with retrieval and evidence links.
- India-specific workforce and data-centre analysis.

### Explicit non-goals
- Predicting exact future stock prices.
- Giving personalised buy/sell recommendations.
- Declaring that the AI bubble has definitely burst or will definitely burst.
- Estimating undisclosed AI revenue as if it were a company-reported fact.
- Treating all capex as AI capex.
- Treating every press-release investment commitment as cash spent.
- Scraping paywalled research, licensed job-posting data or restricted market data.
- Building a foundation model or training an LLM.

## 8. Primary product outputs

1. AI value-chain map and capital-flow explorer.
2. Company financial comparison dashboard.
3. Capex, cash flow and monetisation tracker.
4. AI funding and IPO timeline.
5. Public-market event-study explorer.
6. AI bubble / stress-scenario laboratory.
7. Hiring and skills transition dashboard.
8. Downloadable company research notes.

## 9. Success criteria

The first public release is successful when:
- At least 8 companies are covered with documented source coverage.
- At least 5 years of historical annual data and available quarterly data are loaded where feasible.
- All key financial metrics reconcile to the corresponding filing or company release within documented tolerance.
- Every dashboard metric has an explicit definition and provenance.
- At least one event study and one scenario analysis are reproducible.
- The dashboard explains the difference between actuals, estimates, management guidance and scenarios.
- The project includes a clear research conclusion that is not simply a restatement of headlines.
- Tests and a reproducible setup are available to another developer.
