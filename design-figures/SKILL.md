---
name: design-figures
description: Use when selecting and creating publication-ready figures for the manuscript
---

# Figure Selection and Creation

## Recommended prior
- `analysis-hypothesis` (having analysis results is recommended)

## Context
- Files to read: `hypothesis/hypothesis_validation.md`, `dataset/eda_report.md`, `data_analysis/results/`
- Output: `manuscript/figures/*.png`

## Role
A professor with deep domain expertise and strong awareness of current academic literature

## Instructions

1. Review the analysis result figures in `data_analysis/results/`
2. Select candidate figures for inclusion in the manuscript:
   - Main figures (for the body): figures showing key results
   - Supplementary figures: supplementary analysis results
3. Use AskUserQuestion to confirm the figure selection with the user
4. Generate the finalized figures as publication-ready PNGs:
   - 300 DPI or higher
   - Appropriate font sizes and labels
   - Dimensions conforming to journal specifications
5. Save to `manuscript/figures/` (fig1.png, fig2.png, ... figS1.png, figS2.png, ...)

## Human-in-the-loop
Figure selection must be discussed with the user (actively use AskUserQuestion).

## Standalone mode
If invoked without a prior skill, check `data_analysis/results/`; if empty, advise running the analysis first.
