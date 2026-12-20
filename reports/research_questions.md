# Research Questions — V1

**Status:** Phase 0 · 2026-12-21 · Evidence: `reports/source_coverage_matrix.csv` (SEC companyfacts, retrieved 2026-12-20 UTC)

## Thesis in one paragraph

AI infrastructure spending is visible in company filings right away. Whether that spending earns a return shows up later and is reported unevenly. AICO measures the gap between the two using primary filings. It tracks how fast reported capex grows compared with revenue and operating cash flow, at each layer of the value chain. It also measures how markets reprice companies when new spending information arrives. It does not try to predict prices or to say whether there is a bubble.

## Three candidate questions (all measurable with sources we have verified)

| # | Question | Measures | Unit / period | Data available? |
|---|---|---|---|---|
| **RQ1 (V1 primary)** | How is reported capex evolving relative to revenue, operating cash flow and market expectations across the AI value chain? | `reported_capex_to_revenue`, `capex_to_ocf` (reinvestment rate), project FCF margin, capex YoY vs revenue YoY, event-study CAR around earnings / capex-guidance dates | company-quarter, 2019Q1–2026Q3 (longer where comparable) | **Yes** for 10 of 11 panel companies (CRWV short history); market side needs Phase 1 provider |
| RQ2 | Does hyperscaler capex growth lead revenue growth at chip / memory / networking suppliers? | Cross-correlation of aggregate hyperscaler capex YoY with NVDA/AMD/AVGO/MU revenue YoY at lags 0–4 quarters | layer-quarter | Yes (descriptive only — lead-lag ≠ causation; small n) |
| RQ3 | How is AI-era capex being financed — internally generated cash vs debt, leases and equity — and is the mix shifting? | capex / OCF, change in debt, finance-lease principal payments, equity issuance; focus ORCL, CRWV, META | company-quarter | Partly: debt tags inconsistent for ORCL; leases from 2019 (ASC 842) |

## Selected for V1: RQ1

Why: it is the question the roadmap fixes for V1. Coverage is strongest for it (the "good" cells in the matrix). It also feeds Phases 5 (market expectations), 6 (scenarios) and 9 (forecasting). RQ2 and RQ3 become sub-analyses in Phase 6 and reuse the same warehouse.

### What RQ1 can establish
- The direction and size of capital intensity per company and per layer, with fiscal-period caveats.
- Whether capex growth has outpaced revenue and OCF growth, and over which periods.
- Average abnormal returns around dated events, with stated uncertainty.

### What RQ1 cannot establish
- How much capex is AI-specific. Companies report total capex, and Amazon's includes logistics. Every chart says "reported capex", never "AI capex".
- That capex *caused* any revenue or price movement.
- AI revenue, except where a company explicitly discloses it.

## Comparable window

The default comparable window is **2019Q1 onward**. ASC 842 (lease accounting) took effect for fiscal years starting after 15 Dec 2018. Before that, finance leases were reported differently, and for Amazon and Microsoft that changes what "capex" means. Revenue and cash-capex series go back to ~2008–2010 and can be shown as longer context with a break marker.
