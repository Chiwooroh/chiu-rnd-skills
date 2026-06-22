---
name: review-submission
description: Use when running the full review and submission phase including peer review, references, and journal submission
---

# Review/Submission Orchestrator

A batch orchestrator that manages the entire manuscript review, reference management, and submission preparation process.

## Dispatch plan

1. `peer-review` orchestrator — Parallel evaluation by 3 AI reviewers + consolidated report
2. `reference-management` orchestrator — Section-wise reference search + bibliography organization
3. `submission` orchestrator — Journal selection + guidelines + formatting

## Execution flow

```
peer-review  (domain + stats + novelty in parallel → report)
      ↓
reference-management  (intro + methods + discussion in parallel → citation)
      ↓
submission  (select → guideline → check)
```

`peer-review` and `reference-management` are mutually independent, so parallel execution is also possible.

## Standalone mode

Each individual skill can be called separately to achieve the same results.
This orchestrator is a convenience batch execution.
