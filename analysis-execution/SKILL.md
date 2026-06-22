---
name: analysis-execution
description: Use when executing pre-planned statistical hypothesis tests for all hypotheses in parallel
---

# Analysis Execution Orchestrator

A batch orchestrator that executes statistical analyses in parallel for all hypotheses defined in `analysis_plan.md`.

## Dispatch plan

1. Read `data_analysis/analysis_plan.md` and identify the list of defined hypotheses
2. **Invoke the `analysis-hypothesis` skill in parallel for each of the N hypotheses**
   - Specify the hypothesis number (N) for each Agent invocation
   - Example: if there are 3 hypotheses, invoke 3 Agents simultaneously

## Execution method

```
Identify hypothesis list from analysis_plan.md
          ↓
┌──────────────────────────────────────────────────────┐
│ analysis-hypothesis(1)  ...  analysis-hypothesis(N)  │  ← parallel
└──────────────────────────────────────────────────────┘
```

Use the Agent tool to invoke N `analysis-hypothesis` skills in parallel.
For each Agent invocation, specify in the prompt: "Analyze hypothesis {N}".

## Output locations

- `data_analysis/methods/hypothesis{N}_analysis.py` (N = 1, 2, ...)
- `data_analysis/results/hypothesis{N}/` (N = 1, 2, ...)

## Standalone mode

Each hypothesis can also be invoked individually via the `analysis-hypothesis` skill to achieve the same results.
This orchestrator is a convenience wrapper for batch execution.
