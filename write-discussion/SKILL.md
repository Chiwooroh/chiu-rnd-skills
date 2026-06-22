---
name: write-discussion
description: Use when writing the Discussion section of the manuscript
---

# Writing the Discussion Section

## Recommended prior
- `write-results` (recommended after completing the Results section)

## Context
- Files to read: `manuscript_guideline.md`, `manuscript/`
- Output: `manuscript/manuscript_draft.md` (Discussion section)

## Role
A transportation engineering researcher who has published over 100 papers

## Instructions

1. If `manuscript_guideline.md` exists, read it to understand the writing style
2. Review the Results section in `manuscript/manuscript_draft.md`
3. Write the Discussion section:
   - **Summary and interpretation of key findings** — translate statistical results into engineering meaning (e.g., a 10% MAPE improvement over DCRNN translates to X minutes saved per trip across the corridor)
   - **Comparative analysis with prior studies** — quantitative comparison vs. published baselines on shared datasets (PeMS, METR-LA, NGSIM, etc.); discuss agreement / disagreement and likely sources
   - **Policy and operational implications** — how findings inform traffic management center operations, signal retiming, ramp-metering, transit service planning, safety countermeasure prioritization, infrastructure investment, CAV / MaaS deployment, or public-agency decision-making
   - **Generalizability** — transfer to other networks / cities / countries; limits of the dataset's spatial / temporal scope
   - **Strengths of the study** (e.g., scale of network, novel architecture, fair baseline comparison, multi-year span)
   - **Limitations** (e.g., detector outage handling, single-city evaluation, missing weather covariates, calibration data resolution, behavioral assumption in choice model)
   - **Future research directions** (e.g., multi-modal extension, transfer learning across cities, integration with simulator, real-time deployment)
4. Write the Discussion section in `manuscript/manuscript_draft.md`
5. Confirm revisions with AskUserQuestion

## Human-in-the-loop
Review the Discussion draft and request revisions.

## Standalone mode
If `manuscript/manuscript_draft.md` does not exist, confirm the key research findings via AskUserQuestion.
