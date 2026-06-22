---
name: write-conclusion
description: Use when writing the Conclusion section of the manuscript
---

# Writing the Conclusion Section

## Recommended prior
- `write-results` (recommended after completing the Results section)

## Context
- Files to read: `manuscript_guideline.md`, `manuscript/`
- Output: `manuscript/manuscript_draft.md` (Conclusion section)

## Role
A transportation engineering researcher who has published over 100 papers

## Instructions

1. If `manuscript_guideline.md` exists, read it to understand the writing style
2. Review the full content of `manuscript/manuscript_draft.md`
3. Write the Conclusion section:
   - Concisely summarize the core conclusions (mentioning results of all hypotheses without omission), restated in transportation-engineering terms (predictive accuracy, safety effect, operational performance, policy lever)
   - **Policy / operational implications** — single-paragraph statement of what an agency, MPO, operator, or system designer should take away
   - Suggest future research directions (multi-city transfer, multi-modal, real-time deployment, integration with simulator, CAV / connected-infrastructure extensions)
   - Draw conclusions strictly within the spatial / temporal scope of the dataset; avoid over-generalization beyond tested networks / periods
4. Write the Conclusion section in `manuscript/manuscript_draft.md`
5. Confirm revisions with AskUserQuestion

## Human-in-the-loop
Review the Conclusion draft and request revisions.

## Standalone mode
If `manuscript/manuscript_draft.md` does not exist, confirm the research summary via AskUserQuestion.
