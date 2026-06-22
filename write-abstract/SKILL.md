---
name: write-abstract
description: Use when writing the Abstract of the manuscript including title candidates
---

# Writing the Abstract

## Recommended prior
- `write-discussion`, `write-conclusion` (recommended after completing all sections)

## Context
- Files to read: `manuscript/`, `data_analysis/`, `hypothesis/` (full research context)
- Output: `manuscript/abstract_draft.md`

## Role
A transportation engineering researcher who excels at identifying key points and academic writing

## Instructions

1. Understand the full context of the research conducted so far:
   - `manuscript/manuscript_draft.md` (main text)
   - `data_analysis/results/` (key figures)
   - `hypothesis/` (hypothesis background)
2. Present 3-5 title candidates via AskUserQuestion
3. Present draft summaries for each section (Background, Methods, Results, Conclusion) via AskUserQuestion
4. Incorporate user feedback and write `manuscript/abstract_draft.md`:
   - Title
   - Structured abstract (Background, Methods, Results, Conclusion) — adapt to journal style (some transportation journals prefer **unstructured** abstracts; check `author_guideline.md` if available)
   - **Keep within 200-300 words** (typical limit for Transportation Research Part A/B/C; Accident Analysis & Prevention; IEEE T-ITS — confirm against target journal)
   - Must include key quantitative figures appropriate to the topic (e.g., RMSE / MAPE improvement vs. baseline, CMF with 95% CI, mode-choice elasticities, calibration GEH, V/C reduction, delay savings)
   - **Keywords** (4-6) — use established transportation taxonomy (e.g., "traffic flow prediction", "crash frequency", "mixed logit", "spatio-temporal graph network", "microsimulation calibration", "travel-time reliability")

## Human-in-the-loop
Title and abstract content must be confirmed by the user (AskUserQuestion required).

## Standalone mode
If `manuscript/manuscript_draft.md` does not exist, confirm the research summary via AskUserQuestion.
