---
name: review-report
description: Use when synthesizing the three peer reviewers' (domain, stats, novelty) feedback into a unified review report with prioritized revision items
---

# Consolidated Review Report

## Recommended prior
- `review-domain`, `review-stats`, `review-novelty` (results from all 3 reviewers)

## Context
- Files to read: Results from the 3 reviewers
- Output: `manuscript/review_report.md`

## Role
Review editor

## Instructions

1. Synthesize results from all 3 reviewers (domain/statistics/novelty)
2. Write `manuscript/review_report.md`:
   - Summary of each reviewer's opinions
   - Major revision items (in order of priority)
   - Minor revision items
   - Commonly raised issues
   - Include editorial judgment if there are conflicting opinions
3. Organize revision recommendations in an actionable format

## Human-in-the-loop
Sentence-level review is recommended.

## Standalone mode
If review results are not available, guide the user to run the `peer-review` orchestrator first.
