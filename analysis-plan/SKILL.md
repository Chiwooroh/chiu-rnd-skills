---
name: analysis-plan
description: Use when designing statistical methods and analysis protocols (e.g. regression, survival analysis, sensitivity analysis) for validated research hypotheses
---

# Establishing the Analysis Plan

## Recommended prior
- `hypothesis-validation` (having a validated hypothesis is recommended)

## Context
- Files to read: `hypothesis/hypothesis_validation.md`
- Output: `data_analysis/analysis_plan.md`

## Role
A statistics / data science / transportation modeling expert with deep methodological expertise across traffic flow, safety, demand, and operations.

## Instructions

1. Read the target hypotheses from `hypothesis/hypothesis_validation.md`
2. Design the analysis methodology for each hypothesis using the appropriate transportation-engineering toolbox:
   - **Traffic flow / state estimation**: fundamental diagram fits (Greenshields/Greenberg/Underwood/Newell), shockwave analysis, cell transmission model, METANET, Kalman / extended Kalman filtering
   - **Short-term traffic prediction**: ARIMA / SARIMA / VAR, state-space models, machine learning (XGBoost, Random Forest), deep learning (LSTM, GRU, Transformer, Temporal Fusion Transformer), spatio-temporal graph networks (DCRNN, STGCN, Graph WaveNet, ASTGCN, T-GCN)
   - **Demand / mode-route choice**: discrete choice models (MNL, Nested Logit, Mixed Logit, Cross-Nested Logit, Latent Class), 4-step model components, activity-based models
   - **Crash frequency / severity (safety)**: Poisson / Negative Binomial / Zero-Inflated regression, random-parameters / random-effects safety performance functions, Empirical Bayes (EB) method, full Bayesian hierarchical models, ordered probit / logit, multinomial logit for severity, crash modification factor (CMF) estimation
   - **Network / spatial analysis**: spatial econometric models (SAR, SEM, SDM), conditional autoregressive (CAR) models, Moran's I / LISA, network-constrained kernel density
   - **Microsimulation studies**: VISSIM / SUMO / AIMSUN / TransModeler experimental design, calibration (GEH statistic, RMSPE), validation against field measurements, Monte Carlo replications
   - **Panel / longitudinal detector data**: linear / generalized linear mixed-effects models, GEE, fixed vs. random effects tests (Hausman)
   - **Reliability / duration**: Cox proportional hazards, accelerated failure time (AFT) models, parametric hazard (Weibull, log-normal, log-logistic), competing risks
   - **Multiple comparison correction**: Bonferroni or **Benjamini-Hochberg FDR** (default to FDR when many hypotheses)
   - **Sensitivity analysis plan**: alternative model specifications, alternative spatial/temporal aggregation, leave-one-corridor-out, weather/incident exclusion
   - **Sample-size / power adequacy**: events-per-variable for safety models, sequence length adequacy for deep-learning models, observation count per OD pair for choice models
   - **Assumption checks**: PH assumption (when Cox is used), residual diagnostics, spatial / temporal autocorrelation in residuals, multicollinearity (VIF, condition number)
3. Write the analysis protocol to `data_analysis/analysis_plan.md`:
   - Analysis steps for each hypothesis
   - Statistical / modeling methods to be used and their rationale
   - Baseline models and SOTA comparators (for prediction studies)
   - Significance level and correction methods
   - Reproducibility setup (random seed, software/version, hardware if relevant)
   - List of deliverables (figures, tables, trained models, calibrated simulator files)
4. Use AskUserQuestion to confirm the analysis plan is free of errors

## Human-in-the-loop
The user reviews the analysis plan for errors.

## Standalone mode
If invoked without a prior skill, use AskUserQuestion to confirm the hypotheses to validate and dataset information.
