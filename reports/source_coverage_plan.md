# Source Coverage Plan — Phase 0

**Generated from:** `scripts/phase0_coverage_probe.py` → `reports/source_coverage_matrix.csv`, `reports/filer_profile.csv`
**Source:** SEC EDGAR `submissions` and `companyfacts` APIs, retrieved 2026-12-20 UTC (payload hashes in `data/raw/sec/**/*.meta.json`)
**Status rule:** `good` = ≥5 fiscal years and ≥16 quarters available (direct or derivable from year-to-date figures); `partial` = some data; `none` = no standard-taxonomy tag found.

## 1. Coverage status (company × metric)

| company | revenue | op. income | net income | R&D | OCF | capex (cash) | fin. lease principal | D&A | cash | LT debt |
|---|---|---|---|---|---|---|---|---|---|---|
| msft | good | good | good | good | good | good | good | good | good | good |
| amzn | good | good | good | **none¹** | good | good | good | good | good | good |
| googl | good² | good | good | good | good | good | partial | good | good | good |
| meta | good | good | good | good | good | good | good | good | good | good |
| orcl | good | good | good | good | good | good | partial | good | good | **partial³** |
| nvda | good | good | good | good | good | good⁴ | none | good | good | good |
| amd | good | good | good | good | good | good | none | good | good | good |
| avgo | good | good | **partial⁵** | good | good | good | none | good | good | good |
| mu | good | good | good | good | good | good | good | good | good | good |
| crwv | partial⁶ | partial | partial | partial | partial | partial | partial | partial | partial | partial |
| eqix | good | good | good | none¹ | good | good | good | good | good | good |
| ant | **none⁷** | none | none | none | none | none | none | none | none | none |
| tsm | partial⁸ | partial | partial | partial | partial | partial | none | none | partial | partial |

### Caveats found by the probe (these drive Phase 3 work)
1. **Amazon and Equinix report no R&D line.** Amazon reports "technology and infrastructure", which is a different concept. R&D intensity is *not applicable* for these companies; it must not be filled with zero.
2. **Alphabet switched revenue tags twice.** It used `RevenueFromContractWithCustomer…` until 2025-03, then `Revenues` again. Tag mapping therefore has to be **per period**, not per company.
3. **Oracle's long-term debt** appears under `LongTermDebt` only for 2022-05. The other periods use a tag outside our candidate list. Investigate in Phase 1.
4. **NVIDIA capex FY2013–FY2021** was tagged with a company-specific extension. `companyfacts` returns standard taxonomies only, so those annual values are missing (only 8 fiscal years found). Fix in Phase 1/3 from the filing's XBRL instance or the Financial Statement Data Sets.
5. **Broadcom net income** under `NetIncomeLoss` stops at FY2024. A tag change must be resolved in Phase 3.
6. **CoreWeave** has only 3 fiscal years (public since 2025). It is kept for the story (a debt-financed GPU cloud) with a `short_history` flag, and excluded from models that need long lags.
7. **Anthropic has no financial XBRL facts yet.** It has filed an S-1, a 424B4 and one 8-K only, and its first 10-K is due after FY2026 closes. → **Event / IPO case study only (Phase 4).** It is not in the financial panel until periodic reports exist.
8. **TSMC** is a foreign private issuer: 20-F annual only, IFRS, TWD, no quarterly XBRL (6-K is not tagged), and the latest fact is FY2024. → **Excluded from the financial panel.** It is kept as a value-chain node and counterparty.

## 2. V1 universe decision

| Role in V1 | Companies | Count |
|---|---|---|
| Financial panel (comparison, KPIs, scenarios) | MSFT, AMZN, GOOGL, META, ORCL, NVDA, AMD, AVGO, MU, CRWV*, EQIX | 11 |
| Event / value-chain only | ANT (IPO case study), TSM (supplier node), OpenAI (private; confidential S-1 status), xAI (private) | 4 |

\* `short_history` flag. Each company's rationale is in `config/companies.yaml`.

Layer balance for the panel: hyperscaler/cloud 5 (MSFT, AMZN, GOOGL, ORCL, CRWV) · model developer/app 1 (META, plus model-developer tags on MSFT/GOOGL) · semiconductors/networking 3 (NVDA, AMD, AVGO) · memory 1 (MU) · data-centre 2 (EQIX, CRWV).

## 3. Fiscal calendars (affects every cross-company chart)

| Fiscal year end | Companies |
|---|---|
| Dec 31 | AMZN, GOOGL, META, CRWV, EQIX |
| Jun 30 | MSFT |
| May 31 | ORCL |
| last Sun of Jan (52/53 wk) | NVDA |
| last Sat of Dec (52/53 wk) | AMD |
| ~Nov 1 (52/53 wk) | AVGO |
| ~early Sep (52/53 wk; SEC shows 09-02) | MU |

Rule for Phase 3: store `fiscal_period` exactly as reported. Derive `calendar_quarter` from the **period end date** (the quarter containing `period_end`, with a ±14-day snap for 52/53-week calendars). Cross-company charts use calendar quarters and say so.

## 4. Metric source paths and evidence labels

| Metric | Label | Source path | Notes |
|---|---|---|---|
| Revenue, operating income, net income, R&D, OCF, cash capex, D&A, cash, debt | FACT | SEC companyfacts (10-K/10-Q) | As reported, with tag, unit and accession |
| Discrete quarters from YTD figures | DERIVED | companyfacts H1/9M/FY minus prior YTD | Q4 = FY − 9M; tested in Phase 3 |
| Project FCF, capex intensity, FCF margin, YoY growth | DERIVED | Formulas in `METRICS_CATALOG.md` | Formula version stored |
| Segment revenue (Azure/Intelligent Cloud, AWS, Google Cloud, NVDA Data Center) | FACT, used as an AI **exposure proxy** | **Not in companyfacts.** Segment facts are dimensional, and companyfacts drops dimensions. Needs the XBRL instance or the SEC Financial Statement & Notes data sets | **Phase 1 must validate this path**; never labelled AI revenue |
| Explicit AI revenue | FACT when disclosed, else UNKNOWN | Earnings releases and MD&A text (manual or Phase 10 extraction) | Expect mostly `not_disclosed` |
| AI-specific capex | UNKNOWN | Not reported in standard form | Out of scope as a fact; proxies are labelled |
| Market prices | FACT (licensed) | Provider chosen in Phase 1 | Redistribution limits apply |
| Capital events (funding, IPO, debt, contracts) | FACT | 8-K, 424B4, company newsrooms; hand-curated | Phase 4 |

## 5. Largest methodological risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| Capex comparability | Cash PP&E purchases vs "productive assets" vs finance-lease additions; AMZN includes logistics | Store the exact tag; report finance-lease principal separately; label everything "reported capex" |
| Tag drift over time | GOOGL and NVDA examples above; a wrong mapping gives silent gaps or double counting | Per-period mapping table plus a reconciliation test against the 10-K face statement |
| AI revenue disclosure | Rarely disclosed; proxies are tempting to relabel | Monetisation taxonomy (`RESEARCH_METHODOLOGY.md §3`) enforced in the schema |
| Fiscal-year differences | Seven distinct calendars in an 11-company panel | Calendar-quarter derivation rule (§3) |
| Restatements / point-in-time | companyfacts repeats facts across filings; values can be revised | Keep `filed` + `accn` per value; ML features use first-filed vintage |
| Event confounding | Earnings days bundle capex guidance with results | Confounder flag; separate analysis; no causal language |
| Market-data licensing | Free tiers are personal-use | Local analysis only; public demo shows derived metrics |
| Job-board coverage | Big-tech career sites are not open APIs | Public ATS APIs only; start the snapshot collector early (validation report §2) |
