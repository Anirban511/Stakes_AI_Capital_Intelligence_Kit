# Testing and Validation Strategy

## 1. Software tests

### Unit tests
- Financial metric formulae.
- Fiscal-quarter derivation from year-to-date values.
- Currency/unit conversion functions.
- IPO primary/secondary proceeds calculations.
- Return and drawdown functions.
- Event-window indexing against trading calendars.
- Skill classification rule functions.

### Integration tests
- SEC company submissions -> raw store.
- Company facts -> standardised warehouse.
- Market data adapter -> price table.
- Dashboard query -> curated marts.
- Scenario input -> scenario result and stored run metadata.

### Contract tests
- Required source fields exist.
- Units and currencies are in the allowed set.
- Timestamps parse and period boundaries are valid.
- No unexpected form type or XBRL unit is silently accepted.

### Pipeline tests
- Idempotent rerun.
- Incremental load does not skip newly filed amendments.
- Backfill is deterministic.
- Retry and rate-limit behaviour.
- Failure is visible in run logs.

## 2. Financial reconciliation tests

- Reconcile extracted revenue, operating income, cash flow and capex to the source filing.
- Test that derived FCF equals operating cash flow minus the chosen capex definition.
- Test that primary and secondary IPO proceeds are not mixed.
- Test that facility size is never added to actual debt unless drawn.
- Test that announced capex guidance is not treated as realised spend.
- Test that currency and scale (thousands/millions/billions) are preserved.
- Test that fiscal-period labels are consistent.

## 3. Data quality checks

- Unique source record keys.
- Required identifiers non-null.
- Valid date and period ordering.
- Non-negative share count/volume where relevant.
- Unexpected extreme values flagged, not automatically deleted.
- Duplicate posting IDs and syndicated job listings detected.
- Missing periods reported.
- Company coverage matrix regenerated after each load.

## 4. Statistical and model validation

### Time series
- Use rolling-origin evaluation.
- Compare with naive and seasonal-naive baseline.
- Report out-of-sample MAE/RMSE/WAPE.
- Avoid training on future revisions or future-reported values.

### Regression / panel models
- Define the unit of observation.
- Inspect missingness and outliers.
- Avoid unobserved confounding claims.
- Consider company and time fixed effects if justified.
- Use clustered/robust standard errors where appropriate.
- Report coefficient interpretation and limitations.

### Event studies
- Predefine event and event window.
- Keep benchmark and estimation windows documented.
- Check after-hours events and market calendars.
- Check overlapping events.
- Run alternative windows and benchmark sensitivity.
- Correct for multiple hypothesis tests where relevant.

### NLP / LLM extraction
- Create a human-labelled validation sample.
- Report precision, recall and F1 by event/skill class.
- Store the exact evidence span.
- Require human review for financial amounts, IPO status and event dates.
- Measure citation/source correctness separately from extraction correctness.

### Scenario model
- Unit-test formulae.
- Check boundary conditions and monotonicity where economically expected.
- Sensitivity test each input.
- Preserve input assumptions and model version.
- Compare base case with reported historical values where appropriate.

## 5. Model card requirements

Every predictive or classification model must document:
- Intended use.
- Training/evaluation data and dates.
- Target definition.
- Features and leakage risks.
- Baseline.
- Evaluation metrics.
- Performance by cohort.
- Known limitations.
- Reproducibility instructions.

## 6. CI requirements

A pull request should run:
1. Ruff format/lint.
2. Type checks for the package modules where configured.
3. Unit tests.
4. Integration tests against fixtures/mocks (not live rate-limited APIs).
5. Data contract tests.

Live API checks should be scheduled separately and should not make every pull request depend on a third-party provider's uptime.
