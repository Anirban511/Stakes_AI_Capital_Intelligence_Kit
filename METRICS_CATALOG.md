# Metrics Catalog

All metrics must expose value, unit, period, company, source, formula version and evidence label.

## Financial performance

| Metric | Definition | Caveats |
|---|---|---|
| Revenue | Company-reported revenue for period | Consolidated vs segment; currency; fiscal period |
| Revenue YoY growth | Current period / comparable prior-year period − 1 | Use aligned quarters or full-year periods |
| Operating margin | Operating income / revenue | Accounting classification differs by company |
| R&D intensity | R&D expense / revenue | R&D classifications may differ |
| Reported capex | Company-reported capital expenditure basis | Store each company's exact definition |
| Capex intensity | Reported capex / revenue | Not an AI-specific ratio unless numerator is AI-specific |
| Operating cash flow | Net cash provided by operating activities | May be affected by working-capital timing |
| Free cash flow (project) | Operating cash flow − cash capex | Show any company-defined FCF separately |
| FCF margin | Project FCF / revenue | Interpret alongside investment cycle |
| Depreciation intensity | Depreciation and amortisation / revenue | Useful-life and asset mix matter |
| Net debt | Interest-bearing debt − cash and equivalents | Include/exclude leases explicitly |

## AI monetisation and exposure

| Metric | Definition | Labeling |
|---|---|---|
| Explicit AI revenue | Revenue explicitly disclosed as AI-related | FACT when directly reported |
| AI segment revenue | Disclosed segment where AI is material but not exclusive | Explain segment scope |
| AI exposure proxy | Related cloud/software/backlog/customer metric | Never label as AI revenue |
| AI disclosure intensity | Count/share of relevant disclosures or text mentions | Text-frequency proxy, not revenue |
| AI customer adoption | Company-reported customer/usage measure | Check definition and denominator |

## Capital and financing

| Metric | Definition | Caveats |
|---|---|---|
| Primary equity proceeds | Gross proceeds from newly issued shares sold by issuer | Separate net proceeds and fees |
| Secondary proceeds | Proceeds to selling shareholders | Not issuer funding |
| Debt facility capacity | Maximum committed credit availability | Not equal to drawn debt |
| Debt outstanding | Reported debt balance | Maturity/currency/interest matter |
| Announced capex guidance | Management forward-looking spending estimate | Store range, date and confidence; not actual |
| Capex realised | Reported capex for completed period | Accounting definition required |
| Contract commitment | Disclosed contract value/commitment | Distinguish total contract value from annual revenue or cash paid |
| Private placement | Separately issued private securities | Keep distinct from public IPO shares |

## Market metrics

| Metric | Definition | Caveats |
|---|---|---|
| Daily return | Adjusted price ratio change | Corporate action treatment |
| Realised volatility | Standard deviation of returns over window, annualised | State window and annualisation factor |
| Maximum drawdown | Largest peak-to-trough fall over window | Depends on selected start/end dates |
| Relative return | Security return minus benchmark return | Benchmark selection matters |
| Abnormal return | Return minus model-predicted return | Model-dependent; not causal proof |
| CAR | Sum of abnormal returns in event window | Check overlapping events and multiple testing |
| Market capitalisation | Price × shares outstanding | Share class and diluted/basic basis |
| EV/revenue | Enterprise value / revenue | EV inputs and date must align |

## Workforce metrics

| Metric | Definition | Caveat |
|---|---|---|
| New postings | Distinct first-seen job posting IDs in period | Not actual hires |
| Active postings | Distinct postings active at snapshot | Job-board coverage incomplete |
| Skill share | Postings mentioning skill / total relevant postings | Depends on taxonomy and description coverage |
| Role mix | Share by canonical job family | Classification error must be reviewed |
| Skill co-occurrence | Frequency of two skills appearing in same posting | Not proof skills are used together on the job |
| Posting duration | Last-seen − first-seen | May reflect scraping frequency, not true vacancy duration |

## Scenario metrics

- Downside/base/upside revenue and growth assumptions.
- Capex level and growth assumptions.
- Utilisation / capacity assumptions.
- Average selling price or inference price assumptions.
- Power/energy cost assumptions.
- Financing rate / debt spread assumptions.
- Depreciation / useful life assumptions.
- Resulting FCF, margin, financing need and sensitivity.

All scenario outputs must be labeled `SCENARIO`, never `FACT` or `FORECAST` unless there is a separately validated forecast model.
