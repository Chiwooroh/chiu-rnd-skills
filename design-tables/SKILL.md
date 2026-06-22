---
name: design-tables
description: Use when selecting and creating statistical tables for the manuscript
---

# Table Selection and Creation

## Recommended prior
- `analysis-hypothesis` (having analysis results is recommended)

## Context
- Files to read: `hypothesis/hypothesis_validation.md`, `dataset/eda_report.md`, `data_analysis/results/`
- Output: `manuscript/tables/*.md`

## Role
A transportation engineering professor with deep domain expertise and strong awareness of current academic literature

## Instructions

1. Review the analysis results in `data_analysis/results/`
2. Select candidate tables for inclusion in the manuscript:
   - **Table 1: Dataset / study setup statistics** — sensors / detectors / segments count, network size (nodes / links / km), study period, sampling interval, train / validation / test split, weather / incident overlay coverage, sample size per category
   - **Table 2-N: Key analysis results** — model coefficients with std. err. and CI, marginal effects / elasticities (for choice models), CMF estimates with 95% CI (for safety), forecasting metrics (RMSE / MAE / MAPE) per horizon / sensor cluster, simulation calibration statistics (GEH, RMSPE), comparison vs. baselines
   - **Supplementary tables**: ablations, sensitivity analyses, alternative specifications, per-corridor / per-period breakdowns
3. Use AskUserQuestion to confirm the table selection with the user
4. Generate tables in Markdown table format:
   - Continuous variables: use mean ± SD or median (IQR); add 15th/85th percentile where relevant (speeds, travel times)
   - Count variables (crashes, boardings): use mean (variance) and n
   - Categorical variables (road class, weather, vehicle type): use n (%)
   - Model results: coefficient (SE), 95% CI, p-value or t-statistic; for ML models report metric ± std across seeds
   - Include statistical tests for group comparisons (t / Wilcoxon / chi-square / Friedman as appropriate)
5. Save to `manuscript/tables/` (Table1.md, Table2.md, ... TableS1.md, ...)

## Human-in-the-loop
Table selection must be discussed with the user (actively use AskUserQuestion).

## Standalone mode
If invoked without a prior skill, check `data_analysis/results/`; if empty, advise running the analysis first.
