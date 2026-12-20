# Data Dictionary (MVP)

This is the logical data model. The implementation may split or combine tables, but field semantics must be preserved.

## `dim_company`

| Field | Type | Meaning |
|---|---|---|
| company_id | UUID/string | Stable internal key |
| legal_name | string | Legal issuer/entity name |
| common_name | string | Display name |
| ticker | string/null | Current ticker if publicly listed |
| exchange | string/null | Listing exchange |
| cik | string/null | SEC Central Index Key |
| domicile | string | Legal domicile |
| reporting_currency | string | Reported financial currency |
| fiscal_year_end | string/null | Fiscal year end descriptor |
| value_chain_tags | array | One or more value-chain categories |
| entity_status | enum | public/private/subsidiary/acquired/unknown |
| valid_from / valid_to | date | Slowly changing record validity |

## `fact_financial_observation`

| Field | Type | Meaning |
|---|---|---|
| observation_id | UUID | Record key |
| company_id | FK | Company |
| metric_id | FK | Standard metric |
| raw_tag | string | Original XBRL tag or source label |
| raw_value | decimal | Original value |
| raw_unit | string | Original unit |
| raw_currency | string/null | Original currency |
| standard_value | decimal/null | Normalised value |
| standard_unit | string/null | Normalised unit |
| period_start / period_end | date | Reporting period |
| fiscal_period | string | FY/Q1/Q2 etc. |
| calendar_period | string/null | Derived calendar period |
| form_type | string | 10-K/10-Q/etc. |
| filing_date | date | Filing date |
| accession_number | string/null | SEC accession |
| source_id | FK | Source registry |
| source_url | string | Direct URL |
| retrieved_at | timestamp | Retrieval time |
| evidence_label | enum | FACT/DERIVED/etc. |

## `fact_capital_event`

Fields: `event_id`, `company_id`, `event_type`, `event_title`, `announcement_date`, `event_date`, `expected_completion_date`, `counterparty_company_id`, `amount`, `currency`, `amount_basis`, `instrument_type`, `event_status`, `primary_or_secondary`, `source_url`, `source_id`, `retrieved_at`, `evidence_label`, `confidence`, `notes`.

`amount_basis` examples: `gross_issuer_proceeds`, `net_issuer_proceeds`, `secondary_seller_proceeds`, `facility_capacity`, `drawn_debt`, `contract_total_value`, `annual_commitment`, `capex_guidance`, `realised_capex`, `purchase_price`, `private_placement`.

## `fact_market_price`

Fields: `price_id`, `ticker`, `exchange`, `timestamp_utc`, `open`, `high`, `low`, `close`, `adjusted_close`, `volume`, `currency`, `provider`, `source_url`, `retrieved_at`, `corporate_action_adjusted`, `license_note`.

## `fact_market_event`

Fields: `market_event_id`, `company_id`, `event_type`, `event_title`, `announcement_timestamp_utc`, `event_date`, `source_url`, `source_id`, `event_surprise_notes`, `confounder_flag`, `evidence_label`.

## `fact_event_window_return`

Fields: `event_window_id`, `market_event_id`, `ticker`, `benchmark_ticker`, `estimation_start`, `estimation_end`, `event_window_start`, `event_window_end`, `raw_return`, `benchmark_return`, `abnormal_return`, `car`, `standard_error`, `p_value`, `n_observations`, `model_specification`, `method_version`.

## `fact_job_posting_snapshot`

Fields: `posting_snapshot_id`, `company_id`, `external_posting_id`, `job_title`, `job_family`, `seniority`, `location`, `department`, `description_hash`, `posting_url`, `posted_at`, `first_seen_at`, `last_seen_at`, `status`, `source_id`, `retrieved_at`.

## `bridge_job_skill`

Fields: `posting_snapshot_id`, `skill_id`, `skill_phrase`, `evidence_span`, `is_required`, `extraction_method`, `model_version`, `review_status`, `reviewer_notes`.

## `fact_scenario_assumption` and `fact_scenario_result`

Store scenario ID, run ID, assumptions, units, range, rationale, source/analyst-defined label, run time, model version and resulting financial metrics. Preserve the full input JSON used for each run.

## Provenance convention

Every curated record must be traceable to one or more source records. Derived records must include a method version or transformation ID. If a record is corrected, preserve the earlier version and record the correction rather than silently replacing history.
