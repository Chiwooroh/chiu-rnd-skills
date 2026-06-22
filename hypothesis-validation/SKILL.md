---
name: hypothesis-validation
description: Use when validating research hypotheses through systematic literature review (WebSearch) and research gap analysis — not statistical testing
---

# Literature-Based Hypothesis Validation

## Recommended prior
- `eda-report` (ideally, hypothesis candidates should already be derived)

## Context
- File to read: hypothesis candidates from `dataset/eda_report.md`
- Output: `hypothesis/hypothesis_validation.md`

## Role
A researcher skilled in systematic literature search

## Instructions

1. Read the list of hypothesis candidates from `dataset/eda_report.md`
2. For each hypothesis, use WebSearch to:
   - Investigate academic interest and the current state of existing research
   - Conduct a research gap analysis (aspects not addressed in existing studies)
   - Perform a systematic search including recent literature (as of the current date)
   - **Cite at least 10 prior studies** (including publications from the last 2 years)
3. Evaluate the academic validity and novelty of each hypothesis
4. Write `hypothesis/hypothesis_validation.md`:
   - Summary of prior research for each hypothesis
   - Clearly state the research gap
   - Recommended hypotheses and rationale
5. Use AskUserQuestion to confirm which hypotheses the user wants to use for final analysis

## Human-in-the-loop
User decision is required on which hypotheses to use for analysis based on the prior research findings.

## Standalone mode
If invoked without prior skills, use AskUserQuestion to confirm the list of hypotheses to validate.
