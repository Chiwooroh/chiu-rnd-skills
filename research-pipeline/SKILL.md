---
name: research-pipeline
description: Use when running the entire end-to-end research pipeline from initial hypothesis design through analysis, writing, and journal submission
---

# Research Pipeline Orchestrator (L0)

End-to-end research pipeline from hypothesis design to journal submission.
Dispatches work to L1 agents — never executes analysis or writing directly.

## Agent Architecture

```
L0 (this orchestrator)
│
├── professor         — Supervisor: plans, reviews, verifies, delegates
├── research-designer — Hypothesis formulation, literature search, EDA
├── data-analyst      — EDA + statistical hypothesis testing
├── visual-designer   — Publication figures, tables, captions
├── manuscript-writer — All manuscript sections (intro → abstract)
├── peer-reviewer     — Domain/stats/novelty review + synthesis
└── publisher         — References, journal selection, formatting, submission
```

L2 skills are shared — agents invoke whichever skills they need, not restricted to exclusive ownership.

## Pipeline Flow

```
research-designer (hypothesis-plan → eda → hypothesis-validation)
      ↓
data-analyst (analysis-plan → analysis-execution)
      ↓
visual-designer (design-figures + design-tables → design-captions)
      ↓
manuscript-writer (intro → methods → results → discussion → conclusion → abstract)
      ↓
peer-reviewer (domain + stats + novelty → report)
      ↓
publisher (references → citation → select-journal → formatting → submission)
```

## Dispatch Method

Use the Agent tool to invoke each L1 agent by `subagent_type`:

```
Agent(subagent_type="research-designer", prompt="...")
Agent(subagent_type="data-analyst", prompt="...")
Agent(subagent_type="visual-designer", prompt="...")
...
```

The `professor` agent can be invoked at any stage for planning, review, or verification.

## Parallelization Opportunities

- `design-figures` + `design-tables` (within visual-designer)
- `review-domain` + `review-stats` + `review-novelty` (within peer-reviewer)
- `references-intro` + `references-methods` + `references-discussion` (within publisher)
- `peer-reviewer` and `publisher` can run in parallel after manuscript is complete

## Human-in-the-loop Checkpoints

- After hypothesis design: confirm final hypotheses
- After analysis: review results and decide additional analyses
- After figure/table selection: approve main text vs. supplement
- After each manuscript section: revise before next section
- After peer review: prioritize revisions
- After journal selection: confirm target
- After formatting: final sign-off before submission

## Standalone Mode

Each agent and each L2 skill can be invoked independently.
This orchestrator provides the full pipeline sequence for convenience.
