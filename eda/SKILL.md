---
name: eda
description: Use when running the full exploratory data analysis (EDA) pipeline — distribution, correlation, and survival exploration before hypothesis testing
---

# EDA Orchestrator

A batch orchestrator that runs the full exploratory data analysis (EDA) for transportation data in parallel.

## Dispatch plan

1. **Parallel execution:** `eda-distribution` + `eda-correlation` + `eda-survival` (optional)
   - Always invoke `eda-distribution` and `eda-correlation`
   - Invoke `eda-survival` **only when the dataset has a duration / time-to-event structure** (incident clearance, congestion duration, time-to-next-crash, time-to-failure). Skip for purely cross-sectional or pure flow / speed prediction datasets.
2. **Synthesis:** `eda-report`
   - Synthesize the results from the above skills into a report + hypothesis candidates

## Execution Method

```
┌──────────────────────────────────────┐
│ eda-distribution  eda-correlation  eda-survival │  ← parallel
└──────────────────────────────────────┘
                    ↓
              eda-report
```

Use the Agent tool to invoke the 3 L2 skills in parallel, then invoke `eda-report` after completion.

## Standalone mode

Each individual skill can be invoked separately to achieve the same results.
This orchestrator is a convenience batch execution.
