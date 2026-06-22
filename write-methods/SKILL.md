---
name: write-methods
description: Use when writing the Methods section of the manuscript
---

# Writing the Methods

## Recommended prior
- `design-captions` (recommended after Figures/Tables are finalized)

## Context
- Files to read: `manuscript_guideline.md`, `data_analysis/methods/`, `manuscript/`
- Output: `manuscript/manuscript_draft.md` (Methods section)

## Role
A transportation engineering researcher who has published over 100 papers

## Instructions

1. If `manuscript_guideline.md` exists, read it to understand the writing style
2. Read the analysis code in `data_analysis/methods/` to understand the methodologies used
3. Write the Methods:
   - **Study design and study area** — describe the corridor / network / metropolitan area, study period, peak vs. off-peak windows, weather / incident filters
   - **Data source and variables** — detector / probe / GTFS / crash / network sources; sampling interval; preprocessing (imputation of missing detector data, outlier removal thresholds, smoothing); train / validation / test split policy (temporal split is standard for traffic prediction); coordinate / projection system used
   - **Modeling approach** — formal description of each model (functional form, link function, loss function, hyperparameters); for deep models: architecture diagram reference, optimizer, batch size, epochs, early-stopping criterion; for choice models: utility specification, IID assumption tests; for safety: NB / RPNB / Bayesian formulation, prior choice; for simulation: calibration variables and target measures
   - **Baselines and evaluation protocol** — list of baselines, hyperparameter tuning fairness, evaluation metrics, multiple seeds (≥ 5 for stochastic methods), statistical comparison test (paired Wilcoxon / Friedman + Nemenyi)
   - **Ethics and data governance** — for any data involving human subjects (stated-preference surveys, naturalistic driving, mobile probe linked to identity) describe IRB approval and informed consent. For purely public detector / crash / GTFS data, describe license, attribution, and any anonymization applied. Note conflicts of interest, funding, and data-sharing agreements with agencies (e.g., DOT, transit authority, KOTSA, KTDB).
   - **Software and reproducibility** — software versions (Python, R, key packages: statsmodels, scikit-learn, PyTorch, lifelines, biogeme, SUMO/VISSIM build), random seeds, hardware (GPU model, RAM, training time), code repository link / DOI for camera-ready submission
4. Write the Methods section in `manuscript/manuscript_draft.md`
5. Use AskUserQuestion to confirm any revisions

## Human-in-the-loop
Review and request revisions on the Methods draft.

## Standalone mode
If `data_analysis/methods/` does not exist, use AskUserQuestion to confirm the methodologies used.
