# Data Sources and Access Strategy

**Rule:** Confirm each provider's current endpoint, authentication, terms, rate limits and redistribution policy before implementation. A URL in this file is a starting point, not blanket permission to collect or republish data.

## 1. Regulatory and company financial disclosures — primary sources

### SEC EDGAR
- [SEC EDGAR APIs](https://www.sec.gov/edgar/sec-api-documentation)
- [Company submissions and company facts](https://www.sec.gov/edgar/sec-api-documentation)
- Forms to prioritise: 10-K, 10-Q, 8-K, S-1, S-1/A, 424B4 and relevant exhibits.
- Use the SEC's fair-access policy, identify your application with a descriptive User-Agent and contact details, cache responses and respect rate limits.
- Capture filing accession, accepted timestamp, form, period of report, filing date and XBRL context.

### Company investor relations
Use official quarterly/annual results, earnings releases, presentations, 10-K/10-Q links, earnings-call webcasts and prepared remarks. Do not scrape or republish paid/proprietary earnings transcripts. Where a transcript provider has a license, comply with that license.

Suggested initial companies:
- [Microsoft Investor Relations](https://www.microsoft.com/en-us/Investor/)
- [Amazon Investor Relations](https://ir.aboutamazon.com/)
- [Alphabet Investor Relations](https://abc.xyz/investor/)
- [Meta Investor Relations](https://investor.atmeta.com/)
- [Oracle Investor Relations](https://investor.oracle.com/)
- [NVIDIA Investor Relations](https://investor.nvidia.com/)
- [AMD Investor Relations](https://ir.amd.com/)
- [Broadcom Investor Relations](https://investors.broadcom.com/)
- [Micron Investor Relations](https://investors.micron.com/)
- [CoreWeave Investor Relations](https://ir.coreweave.com/)
- [Anthropic News](https://www.anthropic.com/news)
- [OpenAI News](https://openai.com/news/)

## 2. IPO and capital-markets case study sources

### Anthropic IPO
- [Anthropic announcement of IPO closing (20 Nov 2026)](https://www.anthropic.com/news/ipo-close)
- [SEC Form 8-K related to IPO (19 Nov 2026)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm)
- [Final prospectus filing (424B4)](https://d18rn0p25nwr6d.cloudfront.net/CIK-0002130357/fc74bbe5-3795-4e9a-84b0-c1a6da5e9e0a.html)
- Capture primary vs secondary shares, offer price, issuer proceeds, selling-holder proceeds, concurrent private placement, lock-up terms and first trading date separately.

### OpenAI IPO-preparation status
- [OpenAI announcement of confidential draft S-1 submission (8 Jun 2026)](https://openai.com/index/openai-submits-confidential-s-1/)
- A confidential draft submission does not mean the company has publicly listed, publicly filed an effective registration statement or started trading.
- Track future state changes only from official filings and company statements.

## 3. AI industry spending and infrastructure context

- [Gartner: worldwide AI spending forecast for 2026](https://www.gartner.com/en/newsroom/press-releases/2026-09-16-gartner-forecasts-worldwide-ai-spending-to-grow-49-point-5-percent-in-2026)
- [Gartner: AI infrastructure spending forecast for 2027](https://www.gartner.com/en/newsroom/press-releases/2026-11-12-gartner-forecasts-artificial-intelligence-infrastructure-spending-to-represent-59-percent-of-total-global-artificial-intelligence-spending-in-2027)
- [IDC: Q2 2026 AI infrastructure spending and full-year outlook](https://www.idc.com/resource-center/blog/ai-infrastructure-spending-jumps-to-121-billion-in-q2-2026/)
- [Stanford HAI AI Index 2026 — Economy chapter](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_4_economy.pdf)
- [IEA Energy and AI](https://www.iea.org/reports/energy-and-ai)

Important: Gartner and IDC use different market definitions. Keep their series separate. Use their public press releases for context; do not attempt to recreate proprietary underlying datasets from press summaries.

## 4. Market prices and benchmarks

Select one provider after evaluating:
- API access and historical coverage.
- Adjusted/unadjusted price definitions.
- Corporate actions and delisted securities.
- Intraday/after-hours coverage if needed.
- Rate limits, exchange fees and redistribution rights.
- Cost at the expected query volume.

Possible providers to evaluate (not endorsements):
- [Alpha Vantage](https://www.alphavantage.co/documentation/)
- [Finnhub](https://finnhub.io/docs/api)
- [Polygon.io / Massive](https://massive.com/docs)
- [Nasdaq Data Link](https://docs.data.nasdaq.com/)

Do not assume a free plan permits a public-facing redistribution of market data. Yahoo Finance wrappers such as `yfinance` are convenient for personal exploration but are not a substitute for a contracted, documented production data feed. Verify the applicable terms before use.

## 5. Macro, rates and energy

- [FRED API](https://fred.stlouisfed.org/docs/api/fred/): policy rates, Treasury yields, credit-related macro series and economic context.
- [EIA Open Data API](https://www.eia.gov/opendata/): electricity, energy prices, generation and related data.
- [IEA](https://www.iea.org/): energy and data-centre research; check report access and reuse terms.
- [Eurostat](https://ec.europa.eu/eurostat/web/main/data/database): relevant European energy/economic statistics.

## 6. Workforce and skills demand

### Public aggregate sources
- [Stanford HAI AI Index 2026 — Economy chapter](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_4_economy.pdf): includes AI job posting and skills analysis using Lightcast data. Use as a published benchmark, not as your own raw dataset.
- [World Economic Forum Future of Jobs Report 2027 — Skills outlook](https://www.weforum.org/publications/the-future-of-jobs-report-2027/3-skills-outlook): employer-reported skills and hiring difficulty context.
- [BLS Occupational Employment and Wage Statistics](https://www.bls.gov/oes/): US occupation employment/wage context.
- [BLS Job Openings and Labor Turnover Survey](https://www.bls.gov/jlt/): aggregate openings, hires and separations.
- [O*NET](https://www.onetonline.org/): occupation and skill taxonomy.

### Company career posting snapshots

Prefer official company job board APIs/feeds when available (e.g., Greenhouse or Lever public job board interfaces) and check the applicable terms. Otherwise use a permitted feed/provider. Build a snapshot system rather than relying on one-time scraping.

Capture title, job ID, department, location, description, posted/first-seen/last-seen dates, URL and status. Deduplicate postings. Do not store applicant data. A job posting is not an actual hire.

## 7. News and event discovery

News can help discover events, but the source of record should be the original company statement or filing. Candidate discovery sources include:
- [GDELT](https://www.gdeltproject.org/)
- Company press/newsroom pages.
- Reputable financial news services under their access and reuse terms.

Do not republish full copyrighted articles or use news summaries as substitutes for filings.

## 8. Source registry fields

Every source entry must contain:

- `source_id`
- `publisher`
- `source_type`
- `base_url`
- `access_method`
- `authentication_required`
- `rate_limit`
- `license_or_terms_url`
- `commercial_use_status`
- `redistribution_status`
- `update_frequency`
- `coverage_start`
- `reliability_tier`
- `notes`

## 9. Initial current-context facts (research cut-off 17 Dec 2026)

| Claim | Label | Primary/source reference | Interpretation note |
|---|---|---|---|
| Anthropic began Nasdaq trading on 19 Nov 2026 under ANT | FACT | Anthropic IPO close announcement; SEC 8-K | Public-market case study |
| Anthropic IPO price was $83; company said it received approx. $91.6B from its shares sold | FACT | Anthropic announcement | Gross proceeds before fees; issuer proceeds differ from total offering |
| IPO plus separate concurrent private placement totalled approx. $119.5B gross | FACT | Anthropic announcement | Includes approx. $26B private placement; do not describe as IPO proceeds alone |
| OpenAI announced confidential S-1 submission on 8 Jun 2026 and said timing undecided | FACT | OpenAI official announcement | Not a public listing |
| Gartner forecast AI infrastructure spending approx. $2.4T in 2027 | FACT (forecast) | Gartner 12 Nov 2026 | Forecast, not actual spending |
| IDC estimated AI infrastructure spending at $121.4B in Q2 2026 and forecast $521B for 2026 | FACT (estimate/forecast) | IDC 6 Nov 2026 | Different scope/taxonomy from Gartner |
| Stanford AI Index reported 16,541 US 2025 job postings mentioning agentic AI vs 151 in 2024 | FACT (published dataset summary) | Stanford HAI / Lightcast | US, posting data; not India or realised employment |

## 10. Source freshness

- SEC and company filings: check after each earnings release, financing or IPO event.
- Market data: daily or provider-specific schedule.
- Job postings: daily/weekly snapshots, depending on source terms.
- Macro/energy: monthly/weekly or provider schedule.
- Research forecasts: update when a new report is issued; never silently overwrite previous forecast vintages.
