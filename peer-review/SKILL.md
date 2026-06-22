---
name: peer-review
description: Use when conducting AI peer review of the manuscript with domain, statistics, and novelty reviewers
---

# Review Orchestrator

A batch orchestrator that evaluates the manuscript by calling 3 AI reviewers in parallel.

## Dispatch plan

1. **Parallel execution:** `review-domain` + `review-stats` + `review-novelty`
   - Call 3 Agents simultaneously for parallel execution
   - Each reviewer identifies the target journal's review trends via WebSearch
2. **Synthesis:** `review-report`
   - Synthesize the results from all 3 reviewers into a review report

## Execution flow

```
┌──────────────────────────────────────────┐
│ review-domain  review-stats  review-novelty │  ← parallel
└──────────────────────────────────────────┘
                    ↓
              review-report
```

## Human-in-the-loop

Sentence-level review is recommended in `review-report`.

## Standalone mode

Each individual skill can be called separately to achieve the same results.
This orchestrator is a convenience batch execution.
