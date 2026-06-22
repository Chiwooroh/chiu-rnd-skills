---
name: formatting-check
description: Use when performing final manuscript formatting review against collected author guidelines and generating the submission-ready version in manuscript_final/
---

# Formatting Review + Final Version Generation

## Recommended prior
- `formatting-guideline` (author guidelines must be available)

## Context
- Files to read: `manuscript/manuscript_draft.md`, `manuscript/author_guideline.md`
- Output: `manuscript/manuscript_final/`

## Role
Editor (specialist in preventing desk rejection at transportation engineering journals)

## Instructions

1. Convert all rules in `manuscript/author_guideline.md` into a checklist
2. Review `manuscript/manuscript_draft.md` against the rules:
   - Verify word count (and TRR 7,500-word limit if applicable)
   - Verify section structure
   - Check Figure/Table specification compliance (≥ 300 DPI raster or vector EPS/PDF; figure / table count limit)
   - Check reference style consistency (Elsevier / IEEE / ASCE / TRB / APA — match the target journal exactly)
   - Verify abstract format and length, plus **Highlights** and **graphical abstract** if required
   - Check for missing required sections / declarations:
     - Data availability statement
     - Code availability / repository link
     - Declaration of generative AI use
     - CRediT author contribution statement
     - Conflict of interest declaration
     - Funding statement
     - Ethics statement (if human subjects)
   - Verify unit consistency (SI vs. US customary; veh/h vs. veh/min; km/h vs. mph) and significant figures
   - Verify acronyms are defined on first use (AADT, V/C, LOS, OD, GTFS, ITS, CAV, MaaS, MPC, NB, RPNB, etc.)
3. Correct any violations
4. If information is missing, use AskUserQuestion to confirm
5. Generate the final version in the `manuscript/manuscript_final/` directory

## Human-in-the-loop
Confirmation needed for missing information (author details, affiliations, ORCID, CRediT contributions, funding sources, agency data-sharing acknowledgments, conflict of interest declarations, etc.).

## Standalone mode
If `manuscript/author_guideline.md` does not exist, advise running `formatting-guideline` first.
