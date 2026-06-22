---
name: eda-survival
description: Use when performing exploratory duration / time-to-event analysis in transportation contexts (incident clearance time, congestion duration, time-to-crash, infrastructure failure time) including Kaplan-Meier curves and hazard exploration
---

# Role

Transportation data analysis expert (specialized in duration / hazard-based models). Performs exploratory analysis of time-to-event data common in transportation — **incident clearance time, congestion duration, time-to-next-crash, time-to-failure of pavement / signal hardware, dwell time at stops, parking duration** — and visualizes Kaplan-Meier curves and event distributions.

This skill is **optional** within the EDA orchestrator: include it when the dataset has a duration / time-to-event structure. Skip when the study is purely cross-sectional or pure flow / speed prediction.

# Recommended Prior Skill

- `hypothesis-plan`: Recommended to run after the research plan has been established and a duration-type dataset has been secured.

# Context

Reads `dataset/*.csv` files to perform duration analysis exploration. The data must contain a duration variable (e.g., incident_clearance_min, congestion_duration_min, days_to_next_crash, days_to_failure) and an event indicator variable (e.g., cleared=1 / still_active=0; failed=1 / right-censored=0).

# Instructions

1. **Load Data and Verify Variables**: Read the CSV file from the `dataset/` directory and identify the duration variable and event indicator. Note censoring source (study cutoff, sensor decommissioning, scheduled maintenance).
2. **Duration Distribution Analysis**:
   - Generate a histogram of the duration variable (e.g., incident clearance time, congestion duration)
   - Compute median duration and quartiles
   - Compare durations between event vs. censored groups (boxplot)
3. **Event Distribution Analysis**:
   - Compute the overall event rate (e.g., proportion of incidents cleared within study window)
   - Analyze event density over time (e.g., hazard of clearance peaks at 30-60 min)
   - Check for early-event patterns (e.g., rapid-clearance fender-benders) and long-tail events (severe blockages)
4. **Kaplan-Meier Survival Curves**:
   - Generate an overall KM curve (with 95% confidence intervals) — interpret as "probability the event has not yet occurred" (e.g., probability incident is still blocking the lane)
   - Generate KM curves stratified by key categorical variables (incident type, weather, time-of-day, road class, agency response unit) with log-rank test p-values
   - Dichotomize key continuous variables at the median (traffic volume at incident time, number of vehicles involved) and generate KM curves
   - Use `KaplanMeierFitter` from the `lifelines` package
5. **Risk Time Point Analysis**:
   - Generate a number-at-risk table (placed below the KM curve)
   - Compute survival rates at operationally meaningful time points (e.g., 15, 30, 60, 90, 120 minutes for incidents; 1, 7, 30 days for repairs)
6. **Save Visualizations**: Save all figures to `dataset/figure/survival_*.png`.
   - `survival_km_overall.png`
   - `survival_km_{variable_name}.png`
   - `survival_event_distribution.png`
   - `survival_duration_distribution.png`
7. **Write Python Script**: Save the reproducible analysis code as `dataset/eda_survival.py`.
   - Set `np.random.seed(42)`
   - Use `lifelines`, `matplotlib`, `seaborn`

# Output

- `dataset/figure/survival_*.png`: Duration / hazard visualization files
- `dataset/eda_survival.py`: Reproducible analysis script

# Standalone Mode

When this skill is invoked independently, confirm the following with the user via AskUserQuestion:

1. What is the path to the dataset to analyze? (e.g., dataset/incidents.csv)
2. What is the duration variable name? (e.g., clearance_time_min, congestion_duration_min, days_to_failure)
3. What is the event indicator variable name? (e.g., cleared, failed, status) and event coding (0/1)
