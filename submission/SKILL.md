---
name: submission
description: Use when preparing manuscript for journal submission including journal selection, guidelines, and formatting
---

# Submission Orchestrator

A batch orchestrator that manages the entire submission preparation process from journal selection through formatting review to final version generation.

## Dispatch plan

1. `select-journal` — Target journal selection
2. `formatting-guideline` — Author guideline collection
3. `formatting-check` — Formatting review + final version generation

## Execution flow

```
select-journal
      ↓
formatting-guideline
      ↓
formatting-check
```

Sequential execution (each step depends on the results of the previous step).

## Human-in-the-loop

- `select-journal`: Journal selection AskUserQuestion
- `formatting-check`: Missing information confirmation AskUserQuestion

## Standalone mode

Each sub-skill can be invoked individually to achieve the same result.
This orchestrator is a convenience batch execution.
