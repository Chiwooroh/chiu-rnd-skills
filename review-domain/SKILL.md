---
name: review-domain
description: Use when reviewing the manuscript from a domain expert perspective
---

# Domain Expert Review

## Recommended prior
- `writing` completed (having a manuscript draft is preferred)

## Context
- Files to read: `manuscript/manuscript_draft.md`
- Output: Review results (synthesized in review-report)

## Role
A reviewer with specialized transportation engineering domain knowledge (Reviewer A)

## Instructions

1. Use WebSearch to identify the target journal's recent review trends (e.g., Transportation Research Part C, Accident Analysis & Prevention, IEEE T-ITS, Transportation Research Record)
2. Evaluate `manuscript/manuscript_draft.md` from a transportation domain expert perspective:
   - **Engineering / behavioral validity** of assumptions (fundamental diagram form, IID violations in choice models, CMF transferability, simulator behavioral parameters)
   - **Operational / planning relevance** — does the contribution map to a realistic agency, operator, or planner use case?
   - **Domain appropriateness of the methodology** — correct unit handling (veh/h, veh/km, s/veh, pcu); correct LOS / capacity definitions per HCM or local manual; appropriate spatial / temporal aggregation; correct treatment of weather / incidents / events
   - **Simulator practice** (if applicable) — calibration & validation rigor (GEH, RMSPE), random-seed replications, warm-up period, OD reasonableness
   - **Safety study practice** (if applicable) — exposure handling, RTM (regression-to-the-mean) treatment via EB, transferability of CMFs, severity-coding consistency
   - **Network / GIS practice** — projection / coordinate system, map-matching quality, network topology completeness
   - **Appropriateness of prior study citations** — coverage of seminal transportation work, recent SOTA, and any missed key benchmarks (DCRNN, STGCN, HSM CMFs, NCHRP reports, HCM editions)
   - **Accuracy of terminology** — distinguish between flow / volume / demand, speed / travel speed / running speed, crash / collision / accident, headway / gap, etc.
3. Write strengths, weaknesses, and improvement suggestions in a structured format
4. Categorize items as Major/Minor revision

## Standalone mode
Confirm the manuscript path and target journal via AskUserQuestion.
