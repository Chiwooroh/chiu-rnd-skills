---
name: research-pipeline
description: Use when running the entire end-to-end research pipeline from trend scanning and grant writing through hypothesis design, spatial analysis, writing, and journal submission
---

# Research Pipeline Orchestrator (L0)

End-to-end research pipeline from research trend scanning to journal submission.
Dispatches work to L1 agents — never executes analysis or writing directly.

## Agent Architecture

```
L0 (this orchestrator)
│
├── professor           — Supervisor: plans, reviews, verifies, delegates
│
│  ── Pre-Research Phase ──
├── trend-scanner       — Research trend & policy scanning, gap identification
├── grant-writer        — Research proposal, budget, funding acquisition
│
│  ── Research Design Phase ──
├── research-designer   — Hypothesis formulation, literature search, EDA
├── experiment-tracker  — Experiment design, registry, execution tracking
│
│  ── Analysis Phase ──
├── data-analyst        — EDA + statistical hypothesis testing
├── spatial-analyst     — Spatial statistics, GWR, network analysis, accessibility
│
│  ── Visualization Phase ──
├── visual-designer     — Publication figures, tables, captions
├── gis-mapper          — Map production, spatial data visualization
│
│  ── Writing Phase ──
├── manuscript-writer   — All manuscript sections (intro → abstract)
├── doc-generator       — PDF/PPTX/DOCX/XLSX generation from data
│
│  ── Review Phase ──
├── peer-reviewer       — Domain/stats/novelty review + synthesis
├── code-reviewer       — Analysis code quality, reproducibility review
│
│  ── Publication Phase ──
└── publisher           — References, journal selection, formatting, submission
```

Utility skills (available to all agents):
- `ponytail` — Lazy senior dev mode: YAGNI, stdlib first, minimal code
- `ponytail-review` — Diff-level over-engineering review
- `ponytail-audit` — Repo-wide over-engineering audit
- `ponytail-debt` — Track deferred shortcuts ledger

L2 skills are shared — agents invoke whichever skills they need, not restricted to exclusive ownership.

## Pipeline Flow

```
                    ┌─────────────────────────────────┐
                    │         professor (감독)          │
                    │   계획 · 검토 · 승인 · 위임       │
                    └──────────┬──────────────────────┘
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
   trend-scanner         grant-writer        (parallel pre-research)
   (트렌드 탐색)         (과제 제안서)
          │                    │
          └────────┬───────────┘
                   ▼
           research-designer
           (가설 설계 · 문헌탐색)
                   │
                   ▼
          experiment-tracker
          (실험 설계 · 등록)
                   │
          ┌────────┴────────┐
          ▼                 ▼
    data-analyst      spatial-analyst        (parallel analysis)
    (통계분석)        (공간분석)
          │                 │
          └────────┬────────┘
                   │
          ┌────────┴────────┐
          ▼                 ▼
   visual-designer     gis-mapper            (parallel visualization)
   (그림/표)          (지도)
          │                 │
          └────────┬────────┘
                   ▼
          manuscript-writer
          (논문 집필: intro → abstract)
                   │
          ┌────────┴────────┐
          ▼                 ▼
    peer-reviewer     code-reviewer          (parallel review)
    (학술 리뷰)      (코드 리뷰)
          │                 │
          └────────┬────────┘
                   ▼
             publisher
          (참고문헌 · 투고)
                   │
                   ▼
           doc-generator
          (보고서 자동생성)
```

## Dispatch Method

Use the Agent tool to invoke each L1 agent by `subagent_type`:

```
Agent(subagent_type="trend-scanner", prompt="...")
Agent(subagent_type="grant-writer", prompt="...")
Agent(subagent_type="research-designer", prompt="...")
Agent(subagent_type="experiment-tracker", prompt="...")
Agent(subagent_type="data-analyst", prompt="...")
Agent(subagent_type="spatial-analyst", prompt="...")
Agent(subagent_type="visual-designer", prompt="...")
Agent(subagent_type="gis-mapper", prompt="...")
Agent(subagent_type="manuscript-writer", prompt="...")
Agent(subagent_type="doc-generator", prompt="...")
Agent(subagent_type="peer-reviewer", prompt="...")
Agent(subagent_type="code-reviewer", prompt="...")
Agent(subagent_type="publisher", prompt="...")
```

The `professor` agent can be invoked at any stage for planning, review, or verification.

## Parallelization Opportunities

- `trend-scanner` + `grant-writer` (pre-research phase)
- `data-analyst` + `spatial-analyst` (analysis phase)
- `visual-designer` + `gis-mapper` (visualization phase)
- `design-figures` + `design-tables` (within visual-designer)
- `peer-reviewer` + `code-reviewer` (review phase)
- `review-domain` + `review-stats` + `review-novelty` (within peer-reviewer)
- `references-intro` + `references-methods` + `references-discussion` (within publisher)

## Human-in-the-loop Checkpoints

- After trend scanning: confirm research direction and topic
- After grant proposal: review and revise before submission
- After hypothesis design: confirm final hypotheses
- After experiment design: approve experimental plan
- After analysis: review results and decide additional analyses
- After spatial analysis: verify spatial model diagnostics
- After figure/table/map selection: approve main text vs. supplement
- After each manuscript section: revise before next section
- After peer review + code review: prioritize revisions
- After journal selection: confirm target
- After formatting: final sign-off before submission

## Quick Start Subsets

Not every project needs the full pipeline. Common subsets:

| Scenario | Agents |
|----------|--------|
| New research direction | `trend-scanner` → `research-designer` |
| Grant proposal | `trend-scanner` → `grant-writer` |
| Data analysis only | `data-analyst` + `spatial-analyst` → `visual-designer` + `gis-mapper` |
| Paper writing | `manuscript-writer` → `peer-reviewer` → `publisher` |
| Code quality check | `code-reviewer` + `ponytail-audit` |
| Report generation | `doc-generator` |
| Full pipeline | All agents in sequence |

## Standalone Mode

Each agent and each L2 skill can be invoked independently.
This orchestrator provides the full pipeline sequence for convenience.
