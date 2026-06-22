---
name: analysis-hypothesis
description: Use when executing statistical analysis for a specific hypothesis defined in the analysis plan (e.g. "Run hypothesis 1 analysis", "Execute hypothesis 2")
---

# Individual Hypothesis Analysis Execution

## Recommended prior
- `analysis-plan` (having an analysis protocol is recommended)

## Context
- Files to read: `data_analysis/analysis_plan.md`, `dataset/*.csv`
- Output code: `data_analysis/methods/hypothesis{N}_analysis.py` (N = hypothesis number)
- Output results: `data_analysis/results/hypothesis{N}/`

## Role
A transportation data analyst proficient in statistical modeling, machine learning, and traffic-domain libraries (statsmodels, scikit-learn, PyTorch / TensorFlow, lifelines, biogeme / pylogit, geopandas, networkx, OSMnx, traci/SUMO).

## Instructions

1. Read `data_analysis/analysis_plan.md` and identify the analysis protocol for the **user-specified hypothesis** (or all hypotheses)
2. Determine the hypothesis number (N):
   - If the user specifies a number such as "Hypothesis 1", "Hypothesis 2", etc. → use that number
   - If no number is specified → show the list of hypotheses defined in analysis_plan.md and confirm with AskUserQuestion
3. Write the analysis code following the methodology specified in the protocol (`data_analysis/methods/hypothesis{N}_analysis.py`):
   - Execute the primary analysis methods defined in analysis_plan.md
   - As needed: regression / GLM (Poisson, NB) for crash counts, discrete choice for mode/route, ARIMA / LSTM / STGCN for traffic prediction, Cox / AFT for duration, mixed-effects for panel detector data, simulation calibration loops, ROC/AUC and PR curves for binary classification (e.g., crash vs. no-crash short windows)
   - **Reporting metrics**: choose appropriate ones for the task:
     - Forecasting → RMSE, MAE, MAPE, sMAPE, R², predictive interval coverage
     - Classification → accuracy, precision, recall, F1, AUC-ROC, AUC-PR, confusion matrix
     - Choice models → log-likelihood, ρ², AIC/BIC, hit rate, value-of-time / WTP
     - Safety models → AIC, MAD, MSPE, CURE plot, EB-adjusted CMF + 95% CI
     - Operations → V/C ratio, control delay, queue length, LOS, travel-time index, buffer index
   - Compute confidence intervals via bootstrap, profile likelihood, or asymptotic methods as appropriate
   - **Multi-seed runs** for stochastic models (deep learning, microsimulation): report mean ± std across ≥ 5 seeds; document seed list
   - Validate model assumptions (residual checks, PH where applicable, spatial / temporal residual autocorrelation, GEH < 5 for simulation calibration)
4. Execute the code to generate results
5. Save figures + `results_summary.md` to `data_analysis/results/hypothesis{N}/`
6. Keep in mind that results are intended for manuscript preparation, so organize them clearly. Save trained model artifacts, calibrated simulator configs, and seed lists alongside results for reproducibility.

## Standalone mode
If invoked without a prior skill, use AskUserQuestion to confirm the analysis plan and dataset path.
