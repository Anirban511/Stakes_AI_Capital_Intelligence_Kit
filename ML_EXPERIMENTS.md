# ML Experiment Specification — Financial Health and Forecasting

## Purpose

Add two defensible, placement-relevant ML experiments to AICO. These are research tools, not investment signals. Do not train a model merely to decorate the dashboard. Each experiment must have a defined target, point-in-time features, a baseline, a leakage-safe split, metrics, error analysis and a business interpretation.

## Experiment 1 — Financial stress / resilience classification

### Research question
Can observable company-period financial indicators distinguish historically resilient periods from periods of subsequently observable financial stress, and which indicators contribute most to the model's classification?

### Critical label design
Do not label a company as distressed simply because capex rises or free cash flow falls in one quarter. Before modelling, define an observable, reproducible target using a documented combination of outcomes, such as a sustained deterioration in operating cash-flow margin, consecutive negative free cash flow, a material credit-rating downgrade (only if a licensed reliable source is available), or a disclosed going-concern / liquidity warning. Prefer a transparent binary label with a clear horizon (e.g. stress observed within the next 2–4 quarters). If the available company universe is too small or labels too sparse, do not force classification; report that limitation and use the experiment as a research prototype or expand the panel.

Keep the label date separate from feature dates. Every feature must have been publicly available before the prediction timestamp. Exclude future filing values and revised facts that were not available at the time.

### Candidate features
- Revenue growth and operating margin trend.
- Operating cash flow / revenue and free cash flow / revenue.
- Reported capex / revenue and capex growth.
- R&D / revenue.
- Cash and short-term investments, debt and interest expense where consistently available.
- Depreciation and amortisation trend.
- Company/value-chain category and fiscal-period indicators.

Do not treat company-wide capex as AI-specific capex. Include AI exposure only as a separately sourced, explicitly qualified feature.

### Models and baselines
1. Majority-class / prevalence baseline.
2. Logistic Regression with standardised numeric features and class weighting where appropriate.
3. AdaBoostClassifier (shallow decision-tree base estimator; tune conservatively).
4. XGBClassifier (regularisation, shallow trees, early stopping where supported).

Compare models using identical folds and feature sets. Tune only inside training folds. If the panel is small, favour simpler models and report uncertainty rather than claiming a winner.

### Validation
- Use chronological, expanding-window validation.
- Keep all observations from a company grouped when constructing validation folds where feasible; add a company-held-out robustness test if sample size allows.
- Prevent overlapping target horizons from leaking across folds.
- Fit imputers, scalers, encoders and feature selection only on training data.
- Handle class imbalance using class weights or training-fold resampling only; never resample before splitting.

### Metrics
Primary: PR-AUC (if positive class is rare), recall at a preselected precision, precision, F1 and confusion matrix. Secondary: ROC-AUC, balanced accuracy, calibration curve / Brier score. Report prevalence and the chosen decision threshold. Do not report accuracy alone.

### Interpretation
Use permutation importance and SHAP only if implementation is reliable and appropriate. Explain that feature importance is associational, not causal. Show errors by company and time period. Do not publish a company “risk score” as an investment recommendation.

## Experiment 2 — AI investment and financial trend forecasting

### Research question
Can historical financial and infrastructure indicators improve forecasts of company-level revenue, reported capex or free cash flow compared with simple time-series baselines?

### Forecast targets
Choose one primary target for V1 (recommended: next-quarter revenue or reported capex for a company). Treat revenue, capex and FCF as separate targets; do not combine them into a synthetic target. Forecast only metrics with adequate historical coverage and consistent definitions.

### Candidate features
- Lagged target values (1, 2, 4 quarters where available).
- Trailing growth rates and rolling means.
- Lagged operating cash flow, margins, R&D and capex intensity.
- Publicly available macro/energy indicators only where justified.
- Calendar/fiscal quarter and company identity / value-chain category.
- Announced guidance only if the guidance publication timestamp precedes the forecast origin and its definition is retained.

Never use same-quarter or later filings to predict a value that was not yet known. Do not use future actuals as features. For multi-company panels, ensure each feature is aligned to the date it became public.

### Models and baselines
1. Last-value / seasonal-naive baseline.
2. Historical mean or drift baseline where appropriate.
3. AdaBoostRegressor with shallow trees.
4. XGBRegressor with regularisation and early stopping where supported.
5. Optional ARIMA/SARIMAX only if the individual series has enough observations and diagnostics justify it.

XGBoost and AdaBoost are not automatically superior to naive baselines. The project must report when the simple baseline wins.

### Validation
- Rolling-origin / expanding-window backtesting.
- Keep forecast horizons explicit (one-quarter ahead for V1).
- Report results per company and pooled; do not let large companies dominate without disclosure.
- Fit all transformations inside each training window.
- Use only point-in-time available observations and retain restatement/vintage caveats.

### Metrics
MAE and RMSE in original units; MAPE only when target values are safely away from zero; WAPE or sMAPE for cross-company comparison with caveats. Report baseline-relative error reduction and prediction intervals / empirical error bands where feasible.

### Business interpretation
Translate forecasts into ranges and operational questions, not precise price targets. Example: “Under the historical model and current data coverage, the next-quarter reported capex estimate is X–Y; uncertainty is high because only N comparable quarters are available.” Never label a forecast as company guidance.

## Experiment tracking and reproducibility

For every run, persist:
- `experiment_id`, target, prediction horizon, company universe, data cut-off.
- Feature list and point-in-time rules.
- Model class, hyperparameters, random seed and package versions.
- Train/validation/test date ranges and fold definitions.
- Baseline and model metrics, per-company errors and confusion matrix where applicable.
- Model artefact path, code commit and run timestamp.

Use a simple CSV/JSON registry or MLflow if it materially helps. Do not add a tracking platform before a working baseline exists.

## Acceptance criteria
- Both experiments have a written target/label definition and data coverage report.
- Baselines are implemented before boosted models.
- Chronological leakage-safe validation is demonstrated in tests.
- XGBoost and AdaBoost are compared on identical folds.
- Results include per-company diagnostics and honest limitations.
- Dashboard distinguishes historical actuals, model predictions and scenarios.
