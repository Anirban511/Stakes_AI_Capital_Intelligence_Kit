# Dashboard Specification

## Design principle

The dashboard should resemble a compact research terminal, not a generic collection of KPI cards. Every chart should answer a question and support drilldown to the underlying evidence.

## Global navigation

1. Executive overview
2. AI value-chain map
3. Company fundamentals
4. Capital flows and IPO tracker
5. Market reaction lab
6. Monetisation and infrastructure economics
7. Bubble / stress-scenario lab
8. Hiring and skills monitor
9. Sources and methodology

## Global filters

- Reporting cut-off date.
- Company / company group.
- Value-chain layer.
- Country/region where supported.
- Fiscal year / calendar quarter.
- Currency.
- Event type.
- Evidence label.
- Source confidence.

## Page 1 — Executive overview

Purpose: answer “What has changed in the AI investment cycle?”

Components:
- Latest reporting cut-off and data freshness.
- Aggregate capex trend for the selected comparable company cohort (with comparability warning).
- Revenue / FCF / capex-intensity comparison.
- Recent financing, IPO, capex and infrastructure events timeline.
- Top 3 evidence-backed findings.
- Coverage gaps and unresolved questions.

## Page 2 — AI value-chain map

Purpose: show who supplies whom and where capital is concentrated.

Components:
- Company nodes grouped by layer.
- Directed relationships: customer, supplier, investor, partner, cloud provider, capacity buyer.
- Contract/deal value displayed with amount-basis label.
- Filter by event date, status and relationship type.
- Click-through to primary source.

Do not draw a flow as actual cash unless the disclosed source supports the cash-flow interpretation. Use dashed or differently styled links for announced future commitments.

## Page 3 — Company fundamentals

Purpose: compare corporate financial performance.

Charts:
- Revenue and revenue growth.
- Reported capex and capex intensity.
- Operating cash flow and project FCF.
- Operating margin and R&D intensity.
- Depreciation and debt/lease indicators where available.

Rules:
- Display fiscal period and reported currency.
- Show actuals separately from company guidance.
- Include metric definition and raw filing link.
- Flag missing or non-comparable observations.

## Page 4 — Capital flows and IPO tracker

Purpose: understand how AI companies finance expansion.

Components:
- Funding/IPO/debt/credit facility/capex announcement timeline.
- Primary vs secondary share proceeds.
- Credit facility capacity vs drawn amount.
- Announced vs completed investment status.
- IPO state machine and lock-up timeline.
- Anthropic as a public IPO case study; OpenAI as a confidential S-1 submission / private-company status case study, updated only from verified filings.

## Page 5 — Market reaction lab

Purpose: inspect how securities responded around defined events.

Components:
- Security and benchmark selector.
- Event selector and timestamp.
- Price/volume chart with event markers.
- Event window and estimation window controls.
- Raw returns, benchmark returns, abnormal returns and CAR.
- Robustness panel and confounder warnings.

Never show a single abnormal return as definitive proof that an event caused a move.

## Page 6 — Monetisation and infrastructure economics

Purpose: compare investment with the evidence of monetisation.

Components:
- Explicit AI revenue only where disclosed.
- Cloud/software segment revenue as separately labelled proxy.
- Customer adoption, usage, backlog or contract indicators.
- Capex/FCF trends and depreciation.
- Data-centre/energy context with source and scope.

## Page 7 — Bubble / stress-scenario lab

Purpose: allow a reader to test plausible stress mechanisms.

Inputs:
- Revenue growth reduction.
- Utilisation decline.
- Inference price compression.
- Power cost change.
- Capex delay / reduction.
- Financing rate / credit spread change.
- Depreciation assumptions.

Outputs:
- Revenue / margin / FCF range.
- Financing need / liquidity sensitivity where data permit.
- Sensitivity tornado chart.
- Company/value-chain exposure comparison.

Display “scenario, not forecast” prominently. Defaults must have rationale and be editable.

## Page 8 — Hiring and skills monitor

Purpose: track the skill composition of public job postings.

Components:
- New/active postings by month.
- Role-family mix.
- Skills by company and value-chain layer.
- Geographic distribution.
- Skills co-occurrence.
- Data coverage and snapshot count.

Add a visible note: job postings are an indicator of advertised demand, not actual hires or headcount.

## Page 9 — Sources and methodology

Purpose: make the platform auditable.

Components:
- Source registry and license note.
- Metric definitions.
- Reporting-period and currency conventions.
- Data coverage matrix.
- Model/method cards.
- Data quality warnings.
- Export and reproduction instructions.
