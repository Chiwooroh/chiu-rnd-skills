---
name: figure-table
description: Use when creating all manuscript figures, tables, and their captions
---

# Figure/Table Orchestrator

A batch orchestrator that manages the creation of manuscript Figures and Tables, and the writing of their Captions.

## Dispatch plan

1. **Parallel execution:** `design-figures` + `design-tables`
   - Invoke 2 Agents simultaneously for parallel execution
2. **Sequential:** `design-captions`
   - Write captions after Figures and Tables are finalized

## Execution method

```
┌───────────────────────────────┐
│ design-figures  design-tables │  ← parallel
└───────────────────────────────┘
              ↓
        design-captions
```

## Human-in-the-loop

After `design-figures` and `design-tables` confirm the selection results with the user via AskUserQuestion, proceed to the next step.

## Standalone mode

Each sub-skill can also be invoked individually to achieve the same results.
This orchestrator is a convenience wrapper for batch execution.
