# Research Methodology

This document defines the core quantitative methods. Each method must be implemented with a transparent baseline and tests.

## 1. Financial statement and company comparison

### Key measures

- Revenue growth (YoY and QoQ where appropriate).
- Gross / operating margin where consistently disclosed.
- R&D as a percentage of revenue.
- Capex as a percentage of revenue.
- Operating cash flow.
- Free cash flow (company definition and project definition shown separately if they differ).
- Net debt / EBITDA only when meaningful and comparable.
- Depreciation and amortisation.
- Return on invested capital only with carefully documented adjustments.

### Standardisation cautions

- SEC XBRL concepts can vary by issuer. Maintain an explicit tag mapping.
- Quarterly values may be reported as year-to-date; derive discrete quarters by subtracting the prior YTD value only when fiscal-period alignment is correct.
- Company fiscal quarters may not match calendar quarters.
- Capex may be cash purchases of property and equipment, purchases net of incentives, finance-lease additions, or another company-specific basis.
- Keep reported capex and any analyst AI-capex estimate separate.

## 2. Capex and capital-intensity analysis

Suggested metrics:

`capex_to_revenue = capex / revenue`

`capex_yoy_growth = capex_t / capex_t_minus_4_quarters - 1`

`free_cash_flow = operating_cash_flow - capex_cash_outflow`

`fcf_margin = free_cash_flow / revenue`

`cash_conversion = operating_cash_flow / net_income` (only when denominator is meaningful and positive; explain distortions)

Do not call `capex_to_revenue` an AI capex ratio unless both numerator and denominator are explicitly AI-related. Prefer `reported_capex_to_revenue` and separately show the AI-exposure evidence.

## 3. AI monetisation taxonomy

Classify each revenue/monetisation observation:

- `explicit_ai_revenue`: explicitly disclosed AI product or service revenue.
- `ai_segment_revenue`: a segment where AI is central but not the only revenue driver; describe scope.
- `ai_exposure_proxy`: cloud or software segment, backlog, customer count or usage signal that may include AI but is not AI revenue.
- `management_commentary`: qualitative evidence only.
- `not_disclosed`: no usable disclosure located.

Never blend these categories in a single total without prominent labeling and a defensible method.

## 4. Capital and financing flows

Keep these event types distinct:

- Primary equity issuance (cash to issuer, before fees).
- Secondary share sale (cash to selling shareholders, not issuer).
- Private placement (separate issuance; record instrument and recipient).
- Debt facility capacity (available credit, not necessarily drawn).
- Drawn debt / bond issue.
- Operating lease and finance lease commitments.
- Purchase commitments and cloud capacity contracts.
- Announced capex plan / guidance.
- Actual capex reported in financial statements.
- M&A consideration.
- Strategic investment / minority stake.

For each event, record status and avoid double-counting flows between counterparties.

## 5. IPO and private-to-public transition analysis

Track lifecycle states:

`rumour -> confidential_draft_submitted -> public_registration_filed -> amended -> registration_effective -> priced -> first_trade -> offering_closed -> lockup_expiry_events`

Not every issuer follows every public state in a visible sequence. A confidential submission may not be publicly inspectable. Never move an issuer to `public_registration_filed` based only on a press report that a confidential draft was submitted.

Capture:
- Ticker and exchange.
- Offer price and pricing date.
- First trading date.
- Primary shares and proceeds to issuer.
- Secondary shares and proceeds to selling holders.
- Gross and net proceeds (when available).
- Concurrent private placement or other financing, separately.
- Underwriters.
- Lock-up terms and dates.
- Post-listing returns and volatility.

## 6. Stock returns and event studies

Daily simple return:

`r_t = P_t / P_(t-1) - 1`

Log return:

`log_r_t = ln(P_t / P_(t-1))`

Market model estimated over a pre-event estimation window:

`r_i,t = alpha_i + beta_i * r_m,t + epsilon_i,t`

Abnormal return:

`AR_i,t = r_i,t - (alpha_hat_i + beta_hat_i * r_m,t)`

Cumulative abnormal return:

`CAR_i,[a,b] = sum(AR_i,t for t in [a,b])`

Suggested event windows: `[-1,+1]`, `[-3,+3]`, `[-5,+5]` trading days. Choose windows before seeing the result and state why.

Suggested estimation window: e.g. `[-250,-30]` trading days, adapted to data availability and event frequency. Do not use overlapping event windows without flagging them.

Robustness:
- Compare market-model results with a simple benchmark-adjusted return.
- Try alternative event windows.
- Remove events with obvious confounders or analyse them separately.
- Adjust p-values for multiple event tests when appropriate.
- Report confidence intervals and sample sizes.
- Consider market-wide sector movements and macro announcements.

An event study measures association around a dated event; it does not automatically establish that the event caused the price movement.

## 7. Valuation and market analysis

Potential metrics:
- Market capitalisation.
- Enterprise value where inputs are available and definitions align.
- Price-to-sales or EV/revenue.
- EV/EBITDA where meaningful.
- FCF yield where FCF is positive and comparable.
- Historical drawdown and realised volatility.

Use valuation as a descriptive lens, not as a buy/sell recommendation. Include date, share class, diluted shares basis, currency and data provider.

## 8. AI bubble / stress-scenario framework

Use scenarios, not a “bubble prediction” classifier.

Recommended stress levers:
- AI/Cloud revenue growth deceleration.
- Compute utilisation below plan.
- Average inference price decline.
- GPU/server depreciation or useful-life assumption change.
- Delayed data-centre energisation.
- Higher power prices.
- Higher interest rates / credit spreads.
- Lower customer renewal or backlog conversion.
- Higher competition and lower gross margin.

For each company, estimate a scenario impact on:
- Revenue growth.
- Operating margin.
- Capex.
- Depreciation.
- Free cash flow.
- Net debt / financing requirement, where data allow.

Use three scenarios (`downside`, `base`, `upside`) and sensitivity bands. Clearly label assumptions as analyst-defined unless directly sourced. Do not pretend this simplified model is a full discounted cash flow valuation.

## 9. Labour and skill-demand analysis

### Data structure

Store job posting snapshots with company, job family, title, geography, posted date, first-seen date, last-seen date, status, experience level and canonical skill tags.

### Measures

- New postings per month.
- Active posting count (deduplicated).
- Posting share by skill family.
- Posting mix by company/value-chain layer.
- Skill co-occurrence.
- Role seniority mix.
- Location mix.
- Time-to-expiry where observable.

A job posting is an advertisement, not a filled job, headcount increase or proof of hiring. Company career pages often omit closed/filled roles and historical postings. Use a repeated snapshot panel and state its coverage.

### Skill taxonomy

- Core data: SQL, Python, data modelling, ETL, dbt, orchestration, data quality.
- AI/ML: ML, deep learning, LLM, RAG, evaluation, inference, fine-tuning.
- Agent systems: tool use, agent orchestration, LangGraph, MCP, workflow automation, multi-agent systems.
- Infrastructure: GPUs, CUDA, distributed systems, networking, storage, cloud, Kubernetes.
- Data centre/power: electrical engineering, power systems, cooling, construction, operations.
- Product/business: analytics, experimentation, product metrics, financial modelling, strategy.
- Trust/safety: security, privacy, governance, red teaming, model risk.

Use exact skills when stated; do not infer a skill from a vague job title alone.

## 10. NLP / information extraction

Use NLP or an LLM for candidate extraction of:
- company and counterparty names;
- event type;
- amount and currency;
- event date and expected completion date;
- project / infrastructure location;
- status;
- source sentence.

The system must store the source text span and extraction model/version. High-impact financial fields require human confirmation. Measure precision and recall on a manually labelled sample.

## 11. Forecasting

Use forecasting only when the data history and purpose justify it.

Start with naive and seasonal-naive baselines. Consider ETS/ARIMA or tree-based models with time features. Avoid overfitting a short quarterly series. Use rolling-origin evaluation. Report MAE, RMSE, MAPE only when the denominator is safe, and WAPE when appropriate.

## 12. Statistical reporting

Every inferential result should state:
- null and alternative hypothesis;
- sample definition and size;
- test/model specification;
- effect size;
- uncertainty / confidence interval;
- p-value where relevant;
- multiple-testing treatment;
- assumptions and limitations.

A statistically significant association may still be economically small or confounded. Report both statistical and economic significance.
