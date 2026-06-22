---
name: hypothesis-design
description: Use when running the full hypothesis design phase including planning, EDA, and literature validation
---

# Hypothesis Design Orchestrator

A batch orchestrator that executes the entire hypothesis design phase sequentially/in parallel.

## Dispatch plan

1. `hypothesis-plan` — Research topic exploration + dataset selection + initial hypothesis formulation
2. `eda` orchestrator — Full EDA pipeline (runs in parallel internally)
3. `hypothesis-validation` — Literature-based hypothesis validation

## Execution Method

Invoke each skill sequentially using the Skill tool:

```
hypothesis-plan → eda → hypothesis-validation
```

- The dataset must be finalized in `hypothesis-plan` for `eda` to be meaningful
- Hypothesis candidates from `eda` are needed for `hypothesis-validation` to be effective

## Standalone mode

Each individual skill can be invoked separately to achieve the same results.
This orchestrator is a convenience batch execution.
