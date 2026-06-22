---
name: eda-report
description: Use when synthesizing exploratory data analysis (EDA) findings from distribution, correlation, and survival exploration into a report with data-driven hypothesis candidates
---

# Role

Transportation data analysis expert. Synthesizes EDA results from distribution, correlation, and (where applicable) duration analyses into a systematic report and derives data-driven hypothesis candidates relevant to transportation engineering.

# Recommended Prior Skills

- `eda-distribution`: Variable distribution analysis should be completed
- `eda-correlation`: Correlation and multicollinearity analysis should be completed
- `eda-survival`: Duration / time-to-event exploration should be completed (only if the dataset has duration structure such as incident clearance, congestion duration, time-to-failure)

# Context

Synthesizes EDA result figures stored in `dataset/figure/*.png` into a report. Integrates findings from each EDA stage and proposes testable hypothesis candidates based on patterns discovered in the transportation data (flow-density-speed relationships, spatio-temporal congestion patterns, crash exposure correlates, mode-share drivers, etc.).

# Instructions

1. **Review EDA Results**: Check existing EDA figures in the `dataset/figure/` directory.
   - Check for `distribution_*.png` files
   - Check for `correlation_*.png` files
   - Check for `survival_*.png` files (if available)
   - If no figures exist, guide the user to run the corresponding EDA skills first.
2. **Distribution Analysis Summary**:
   - Summarize distribution characteristics of each variable (normality, skewness, outliers, sensor errors)
   - Note transportation-specific shapes (log-normal travel time, negative-exponential headways, over-dispersed crash counts)
   - List variables requiring transformation
   - Report class imbalance status for categorical variables (e.g., severe-injury crashes, rare modes)
3. **Correlation Analysis Summary**:
   - Report key correlation findings (e.g., flow-speed-density relationships, AADT-crash exposure)
   - Identify variable pairs with multicollinearity issues
   - Summarize relationships with the dependent variable (target speed/flow/crash count/mode choice)
4. **Duration / Hazard Analysis Summary** (if applicable):
   - Report overall median duration (clearance, congestion, time-to-failure)
   - Identify significant covariates (log-rank test results) — e.g., incident type, weather, agency response unit
   - Describe patterns observed in KM curves
5. **Data-Driven Hypothesis Candidate Derivation**:
   - Propose 3-5 testable hypotheses based on patterns found in the EDA
   - Specify the supporting EDA results for each hypothesis
   - Suggest appropriate methods (e.g., GLM/GAM for crash frequency, mixed-effects for panel detector data, ARIMA/LSTM for time series, discrete-choice for mode/route, spatial econometric models for network effects)
6. **Write Report**: Save as `dataset/eda_report.md`.

# Output

Create a `dataset/eda_report.md` file. Contents:

```markdown
# EDA Report

## 1. Dataset Overview
  - Number of samples, number of variables, missing data status

## 2. Variable Distribution Analysis
  - Continuous variable summary table
  - Categorical variable summary table
  - Key findings

## 3. Correlation Analysis
  - Key correlations
  - Multicollinearity status

## 4. Duration / Hazard Exploration (if applicable)
  - Median duration summary (incident clearance, congestion, time-to-failure)
  - Significant covariates (log-rank test results)

## 5. Data-Driven Hypothesis Candidates
  - Hypothesis 1: [description] -- Rationale: [EDA result reference]
  - Hypothesis 2: [description] -- Rationale: [EDA result reference]
  - ...

## 6. Considerations for Analysis
  - Variable transformation requirements
  - Potential confounding variables
  - Sample size limitations
```

# Human-in-the-Loop

Request user judgment via AskUserQuestion at the following stages:

1. Domain knowledge confirmation regarding data characteristics (e.g., whether high-speed outliers are sensor errors or legitimate free-flow observations; whether long incident clearances reflect specific event types)
2. Selection of which hypothesis candidates to prioritize for testing
3. Confirmation of whether additional variables or relationships need exploration (e.g., weather/incident overlays, network topology, peak vs. off-peak stratification)

# Standalone Mode

When this skill is invoked independently:

1. Check the `dataset/figure/` directory.
2. If no EDA figures exist, guide the user as follows:
   - "No EDA result figures found. Please run the following skills first:"
   - `eda-distribution` -> `eda-correlation` -> `eda-survival` (in order)
3. If EDA figures exist, read them and compose the report.
