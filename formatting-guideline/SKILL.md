---
name: formatting-guideline
description: Use when collecting author guidelines and submission requirements for a target journal
---

# Author Guideline Collection

## Recommended prior
- `select-journal` (after target journal selection)

## Context
- Input: Selected journal name
- Output: `manuscript/author_guideline.md`

## Role
Submission preparation specialist for transportation engineering journals

## Instructions

1. Use WebSearch to collect the target journal's author guidelines:
   - Manuscript format (word count, section structure, single vs. double column, line numbering)
   - **Submission template** (LaTeX template such as Elsevier `elsarticle`, IEEE `IEEEtran`, ASCE template, TRB TRR template; Word template if provided)
   - Figure/Table specifications (resolution ≥ 300 DPI, vector EPS / PDF preferred for line art, file size, color vs. grayscale rules, figure-in-text vs. end-of-manuscript)
   - Reference style (Elsevier numeric / Harvard, IEEE numeric, APA 7, ASCE author-date, TRB style)
   - Abstract format (structured / unstructured, word limit — typical 200-300 words)
   - **Highlights** (Elsevier journals require 3-5 short bullet highlights)
   - **Graphical abstract** (some journals require / accept)
   - Cover letter requirements
   - **Ethics & data governance**: IRB / informed consent (only if human subjects — surveys, naturalistic driving); data availability statement; **declaration of generative AI use** (most publishers now require); CRediT author contribution taxonomy; conflict of interest; funding declaration
   - **Reproducibility / data & code availability** (e.g., Transportation Research Part C and IEEE T-ITS increasingly request code / dataset DOIs)
   - Supplementary materials guidelines (size limits, allowed formats)
   - **TRB-specific** (if TRR): paper number, peer-review track vs. presentation-only, length limit (typically 7,500 words including references), strict figure / table count
2. Organize all rules in `manuscript/author_guideline.md`
3. Create a checklist of items that the author must verify personally

## Standalone mode
Use AskUserQuestion to confirm the target journal name.
