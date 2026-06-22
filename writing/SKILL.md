---
name: writing
description: Use when writing the full manuscript including all sections from Introduction to Abstract
---

# Writing Orchestrator

A batch orchestrator that sequentially writes all sections of the manuscript.
Each section must reflect the context of the preceding section, so they must be executed in order.

## Dispatch plan

1. `write-intro` — Introduction
2. `write-methods` — Methods
3. `write-results` — Results
4. `write-discussion` — Discussion
5. `write-conclusion` — Conclusion
6. `write-abstract` — Abstract (after all sections are complete)

## Execution method

```
write-intro
      ↓
write-methods
      ↓
write-results
      ↓
write-discussion
      ↓
write-conclusion
      ↓
write-abstract
```

All sections are executed **sequentially**. The content of each preceding section is used as context for writing the next section.

## Human-in-the-loop

User review/revision is included after each section is written.

## Standalone mode

Each sub-skill can also be invoked individually to achieve the same results.
This orchestrator is a convenience wrapper for batch execution.
