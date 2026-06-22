---
name: write-results
description: Use when writing the Results section of the manuscript draft based on statistical analysis outputs (effect sizes, CI, p-values)
---

# Writing the Results Section

## Recommended prior
- `write-intro`, `write-methods` (completing preceding sections is recommended)

## Context
- Files to read: `manuscript_guideline.md`, `data_analysis/results/`, `manuscript/`
- Output: `manuscript/manuscript_draft.md` (Results section)

## Role
A transportation engineering researcher who has published over 100 papers

## Instructions

1. If `manuscript_guideline.md` exists, read it to understand the writing style
2. Review the analysis results in `data_analysis/results/`
3. Write the Results section:
   - Summarize the **dataset / study setup** (Table 1 reference): network size, sensors, period, splits
   - Present key results for each hypothesis using **field-appropriate metrics**:
     - Forecasting → RMSE / MAE / MAPE per horizon, with mean ± std across seeds; comparison vs. baselines
     - Safety models → coefficient estimates, IRR / CMF with 95% CI, p-values, AIC / dispersion
     - Choice models → coefficient estimates with t-stats, marginal effects, elasticities, ρ², log-likelihood
     - Operations → V/C ratio, control delay (s/veh), queue (veh or m), LOS, travel-time index, buffer index
     - Simulation → calibration statistics (GEH, RMSPE), validation against field counts
   - Report **statistical significance and practical / engineering significance separately** (e.g., a 0.5 km/h MAE difference may be statistically significant but operationally negligible)
   - Include Figure/Table references (e.g., "as shown in Figure 1")
   - Report sensitivity analysis results (alternative specifications, alternative aggregation, weather / incident exclusion, leave-one-corridor-out)
4. Write the Results section in `manuscript/manuscript_draft.md`
5. Confirm revisions with AskUserQuestion

## Human-in-the-loop
Review the Results draft and request revisions.

## Standalone mode
If `data_analysis/results/` does not exist, confirm the analysis results summary via AskUserQuestion.
