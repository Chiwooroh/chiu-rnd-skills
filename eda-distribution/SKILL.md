---
name: eda-distribution
description: Use when analyzing variable distributions (histograms, boxplots, normality tests, skewness) in a dataset for exploratory data analysis
---

# Role

Transportation data analysis expert. Systematically analyzes and visualizes the distribution characteristics of each variable in the dataset (traffic flow, speed, occupancy, headway, travel time, crash counts, mode share, etc.).

# Recommended Prior Skill

- `hypothesis-plan`: Recommended to run after the research plan has been established and the dataset has been secured.

# Context

Reads `dataset/*.csv` files (or trajectory / detector exports) to explore the distribution of each variable. Automatically distinguishes between continuous (flow, speed, headway, travel time, delay), count (crashes per segment-year, boardings), and categorical (road class, vehicle type, weather, day-of-week, control type) variables and performs the appropriate analysis.

# Instructions

1. **Load Data**: Read the CSV file from the `dataset/` directory. For detector data, check sensor IDs and timestamps; for trajectory data, check vehicle IDs and frames.
2. **Variable Classification**: Classify each variable as continuous, count, or categorical. Flag censored or zero-inflated variables (e.g., crash counts, queue lengths).
3. **Continuous Variable Analysis**:
   - Generate histograms + KDE curves (e.g., speed distribution by lane, headway distribution by flow regime)
   - Generate boxplots (for outlier and sensor-error identification — e.g., speed > 200 km/h, negative flow)
   - Compute descriptive statistics: mean, median, std, skewness, kurtosis, **15th/85th percentile** (relevant for design speed and travel-time reliability)
   - Normality test: Shapiro-Wilk test (N<50) or Kolmogorov-Smirnov test (N>=50); also test for **log-normal** (travel times, headways) and **negative-exponential** (free-flow headways) where appropriate
   - Determine whether transformation is needed (suggest log/sqrt/Box-Cox transformation if skewness > |1|)
4. **Count Variable Analysis** (crashes, boardings, conflicts):
   - Test for over-dispersion (variance >> mean) — flag the need for negative binomial vs. Poisson modeling
   - Check zero-inflation rate
5. **Categorical Variable Analysis**:
   - Generate frequency tables and bar charts (e.g., road functional class, vehicle classification, crash severity, weather condition)
   - Check for class imbalance (especially for severe crashes, rare modes)
6. **Save Visualizations**: Save all figures to `dataset/figure/distribution_*.png`.
   - `distribution_histogram_{variable_name}.png`
   - `distribution_boxplot_{variable_name}.png`
   - `distribution_summary.png` (summary grid of all variables)
7. **Write Python Script**: Save the reproducible analysis code as `dataset/eda_distribution.py`.
   - Set `np.random.seed(42)`
   - Use `matplotlib`, `seaborn`, `scipy.stats`

# Output

- `dataset/figure/distribution_*.png`: Distribution visualization files for each variable
- `dataset/eda_distribution.py`: Reproducible analysis script

# Standalone Mode

When this skill is invoked independently, confirm the following with the user via AskUserQuestion:

1. What is the path to the dataset to analyze? (e.g., dataset/data.csv)
2. Should only specific variables be analyzed, or all variables?
