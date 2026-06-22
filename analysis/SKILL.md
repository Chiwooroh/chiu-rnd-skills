---
name: analysis
description: Use when running the full statistical hypothesis testing phase including analysis planning, execution, and figure/table creation
---

# Analysis Orchestrator

A batch orchestrator that manages the entire analysis phase from planning through execution to figure/table creation.

## Dispatch plan

1. `analysis-plan` — Establish the analysis plan
2. `analysis-execution` orchestrator — Execute analysis for each hypothesis (runs in parallel internally)
3. `figure-table` orchestrator — Create figures/tables (runs in parallel internally)

## Execution Method

```
analysis-plan
      ↓
analysis-execution  (N hypotheses in parallel — based on analysis_plan.md)
      ↓
figure-table  (figures + tables in parallel → captions)
```

## Standalone mode

Each individual skill can be invoked separately to achieve the same results.
This orchestrator is a convenience batch execution.
