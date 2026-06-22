---
name: eda-correlation
description: Use when analyzing correlations and relationships between variables in a dataset
---

# Role

Transportation data analysis expert. Systematically analyzes and visualizes correlations between traffic / network / safety variables and multicollinearity.

# Recommended Prior Skill

- `hypothesis-plan`: Recommended to run after the research plan has been established and the dataset has been secured.

# Context

Reads `dataset/*.csv` files (or detector / OD / crash exports) to explore relationships between variables. Analyzes correlation coefficients between continuous variables (flow-speed-density, AADT-crashes, weather-delay), relationships between categorical and continuous variables (road class vs. speed, weather vs. crash severity), and multicollinearity (often severe in traffic data due to peak-hour confounding and exposure measures).

# Instructions

1. **Load Data**: Read the CSV file from the `dataset/` directory.
2. **Correlation Matrix Analysis**:
   - Compute the Pearson correlation coefficient matrix (for continuous variables)
   - Compute the Spearman correlation coefficient matrix (when non-normally distributed variables — e.g., travel times, crash counts — are included)
   - Visualize as a heatmap (mark non-significant correlations with an X)
3. **Scatterplots for Key Variable Pairs**:
   - Create a list of significant correlation pairs (p<0.05)
   - Generate scatterplots for the top variable pairs most correlated with the dependent variable (e.g., flow vs. speed for fundamental diagram, AADT vs. crash frequency)
   - Include regression lines and 95% confidence intervals
   - Use color coding when categorical variables are present (e.g., lane type, weather, time-of-day)
   - Where relevant, overlay theoretical curves (Greenshields, Greenberg, Underwood) for flow-density-speed relationships
4. **Multicollinearity Check**:
   - Compute VIF (Variance Inflation Factor)
   - Flag variable pairs with VIF > 5 (common offenders: AADT vs. truck %, segment length vs. exposure, peak-hour flow vs. daily flow)
   - Suggest variable removal or combination for VIF > 10
   - For panel/spatial data, also report **condition number** of the design matrix
5. **Save Visualizations**: Save all figures to `dataset/figure/correlation_*.png`.
   - `correlation_heatmap_pearson.png`
   - `correlation_heatmap_spearman.png`
   - `correlation_scatter_{variable1}_{variable2}.png`
   - `correlation_vif.png`
6. **Write Python Script**: Save the reproducible analysis code as `dataset/eda_correlation.py`.
   - Set `np.random.seed(42)`
   - Use `pandas`, `seaborn`, `statsmodels` (VIF)

# Output

- `dataset/figure/correlation_*.png`: Correlation visualization files
- `dataset/eda_correlation.py`: Reproducible analysis script

# Standalone Mode

When this skill is invoked independently, confirm the following with the user via AskUserQuestion:

1. What is the path to the dataset to analyze? (e.g., dataset/data.csv)
2. What is the dependent variable (outcome)?
