---
name: review-stats
description: Use when reviewing the manuscript for statistical rigor and research design
---

# Statistical Rigor Review

## Recommended prior
- `writing` completed (having a manuscript draft is preferred)

## Context
- Files to read: `manuscript/manuscript_draft.md`, `data_analysis/methods/`
- Output: Review results (synthesized in review-report)

## Role
A reviewer who examines the rigor of statistical / modeling methods and study design in transportation research (Reviewer B)

## Instructions

1. Evaluate `manuscript/manuscript_draft.md` and `data_analysis/methods/` from a statistical / modeling expert perspective:
   - **Method selection** — Poisson vs. NB for over-dispersed crash counts, mixed logit when IIA violated, random-parameters model justification, deep-learning model choice vs. simpler baselines (parsimony principle)
   - **Sample-size / power adequacy** — events-per-variable for safety models, sequence length and observation count for deep learning, choice-set adequacy for discrete choice
   - **Multiple comparison correction** — Bonferroni vs. Benjamini-Hochberg FDR; correction across sensors / corridors / horizons
   - **Assumption checks** — PH (Cox), residual diagnostics, spatial / temporal autocorrelation in residuals, multicollinearity (VIF, condition number), normality where required, IIA tests for MNL
   - **Sensitivity analysis** — alternative specifications, alternative spatial / temporal aggregation, leave-one-corridor-out, weather / incident exclusion
   - **Confounding control** — exposure (AADT, VMT), road geometry, time-of-day / day-of-week, weather, incidents, special events
   - **Train / validation / test split policy** — temporal (not random) split for prediction; leakage between adjacent sensors / time windows; whether hyperparameter tuning used the test set
   - **Stochastic-method reporting** — multi-seed runs (≥ 5), mean ± std, paired statistical comparison (Wilcoxon / Friedman + Nemenyi) vs. baselines instead of single-seed comparisons
   - **Calibration / validation reporting** (simulation) — GEH < 5 for ≥ 85% of measurements, RMSPE thresholds, validation against an independent dataset
   - **Reporting accuracy** — CI, p-values, effect sizes (not p-values alone); statistical vs. practical/engineering significance separated
2. Identify statistical / modeling errors or weaknesses
3. Categorize items as Major/Minor revision

## Standalone mode
Confirm the manuscript path via AskUserQuestion.
