# Analyst Playbook — How AICO Must Think

## 1. Start with a business question, not a chart

Weak: “Plot NVIDIA, Microsoft and Amazon stock prices.”

Strong: “How has reported capital intensity changed across the AI value chain, and how does that compare with growth in relevant revenue segments and free cash flow?”

Every analysis must specify:
- Decision or reader question.
- Entity universe.
- Time period.
- Metric definition.
- Comparison baseline.
- Expected interpretation.
- What the analysis cannot establish.

## 2. Use an evidence ledger

For each important claim, maintain an evidence record:

| Field | Meaning |
|---|---|
| `claim_id` | Stable identifier |
| `claim_text` | Exact claim in plain language |
| `evidence_label` | FACT / DERIVED / ESTIMATE / SCENARIO / HYPOTHESIS / UNKNOWN |
| `source_url` | Direct primary source |
| `source_publisher` | SEC, company IR, BLS etc. |
| `published_at` | Publication date |
| `event_date` | Date the event happened |
| `retrieved_at` | When the source was accessed |
| `source_span` | Page, section, filing item or text span |
| `calculation` | Formula/script if derived |
| `confidence` | High / medium / low |
| `limitation` | What remains uncertain |

## 3. Financial analyst habits

- Read the business model before comparing ratios.
- Understand the company's fiscal year end and segment definitions.
- Separate income statement, balance sheet and cash-flow concepts.
- Compare growth rates and margins, not just absolute size.
- Examine cash conversion and funding sources.
- Separate primary capital raised by the company from secondary sales by existing shareholders.
- Separate gross offering proceeds from net proceeds after fees.
- Distinguish debt capacity, drawn debt and actual cash expenditure.
- Distinguish annual guidance from realised numbers.
- Do not add company-reported capex values if accounting definitions materially differ without a comparability note.

## 4. AI value-chain analyst habits

Map each company to one or more roles:

1. Model developer / foundation model.
2. AI application / SaaS.
3. Cloud / hyperscaler.
4. Semiconductor designer.
5. Semiconductor foundry / manufacturing.
6. Memory / storage.
7. Networking / interconnect.
8. Server / rack / cooling.
9. Data-centre operator / colocation.
10. Energy / utilities / grid.
11. Enterprise integrator / consultancy.

Track flows such as:
- Customer spending on AI applications and cloud.
- Cloud provider investment in compute and data centres.
- Hardware purchase from chip, memory, networking and server vendors.
- Funding and debt supporting infrastructure expansion.
- Energy and capacity constraints.

A single transaction may appear in multiple firms' disclosures. Do not sum both buyer commitments and seller revenue as if they were two independent investments.

## 5. Labour-market analysis habits

- Use job postings as a measure of advertised demand, not filled employment.
- Keep active-posting count, newly observed postings and total role count separate.
- Deduplicate syndicated/duplicate ads.
- Store first-seen and last-seen dates.
- Distinguish skill requirements from preferred skills.
- Separate job family, seniority, geography and company size.
- Avoid reading causality from the correlation between capex and hiring.
- Use local labour data for India-specific claims; US job posting data is not a proxy for Indian placement requirements.

## 6. Bubble analysis: test mechanisms, not headlines

Do not implement a binary “AI bubble detector”. Instead, examine measurable mechanisms:

- Capital expenditure growth versus revenue growth.
- Capex as a share of revenue.
- Free cash flow after capex.
- Cash burn and funding runway where disclosed.
- Debt and financing costs.
- Asset utilisation and capacity delivery (where disclosed).
- Customer concentration and contract duration.
- Inference price/compute cost trends.
- Depreciation and useful-life assumptions.
- Valuation multiples relative to growth and cash flow.

For each mechanism, show evidence, counter-evidence, coverage and a stress scenario. A bubble is a judgement about expectations and future outcomes; no single ratio proves it.

## 7. Event research

For every event:
- Capture announcement timestamp and event date.
- Identify whether it was expected, scheduled or surprising.
- Define which securities are directly exposed and which are only indirectly linked.
- Choose a benchmark and estimation window in advance.
- Check confounding events and overlapping event windows.
- Report raw and abnormal returns separately.
- Report sample size and uncertainty.

## 8. Research memo format

Use the template. The headline must answer the question. A good memo has:
- 1–2 sentence conclusion.
- 3–5 evidence-backed findings.
- One chart per analytical claim where useful.
- A counterargument or alternative explanation.
- Limitations and what would change the conclusion.
- Reproduction links/scripts.

## 9. Final communication style

Be precise and sceptical, not cynical. A strong research analyst is willing to report that a company has not disclosed enough information to support a conclusion. “Not enough data” is a valid result when explained.
