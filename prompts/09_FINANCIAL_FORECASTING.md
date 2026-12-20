# Phase 9 Agent Prompt — Financial Forecasting

Read `AGENTS.md` and `ML_EXPERIMENTS.md`. Do not proceed unless Phase 8 is complete or explicitly marked infeasible with reasons.

Select one primary one-quarter-ahead target with adequate coverage. Implement last-value and seasonal-naive baselines first, then AdaBoostRegressor and XGBRegressor. Use rolling-origin validation and point-in-time features only. Report MAE, RMSE, WAPE/sMAPE where appropriate, per-company performance, residual diagnostics and baseline-relative results. Never label forecasts as company guidance or price targets.

If the ML models fail to beat the baseline, report that honestly. Save predictions and experiment metadata. Stop after the acceptance gate.
