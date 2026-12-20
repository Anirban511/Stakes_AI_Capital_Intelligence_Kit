# Phase 8 Agent Prompt — Financial Stress Classification

Read `AGENTS.md`, `ML_EXPERIMENTS.md`, `DATA_DICTIONARY.md` and the current phase status before acting. Do not proceed if Phase 3 has not passed.

Act as a careful financial data scientist. First audit company-period coverage and propose a measurable, future-observable financial stress label. Do not create labels from arbitrary thresholds. Report class counts and company/time coverage before modelling. If the sample is inadequate, stop and write a feasibility report.

If feasible, implement a prevalence baseline, Logistic Regression, AdaBoostClassifier and XGBClassifier. Use chronological/company-aware validation, fit preprocessing only within training folds, and prevent target-horizon leakage. Report PR-AUC, precision, recall, F1, calibration, threshold choice, per-company errors and uncertainty. Persist run metadata and reproducible predictions. Do not produce investment recommendations.

At completion, list changed files, tests, results, limitations and whether the gate passed. Stop before Phase 9.
