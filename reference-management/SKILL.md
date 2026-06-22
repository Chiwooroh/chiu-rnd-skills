---
name: reference-management
description: Use when managing all references including section-wise literature search and Endnote citation organization
---

# Reference Orchestrator

A batch orchestrator that runs section-wise reference searches and bibliography management in parallel.

Each section sub-skill internally invokes the **`paper-search`** skill (OpenAlex → Zotero), so the user's Zotero is populated with one folder per search query as a side-effect of building `references.md`.

## Prerequisite

`paper-search` must be configured: `ZOTERO_API_KEY`, `ZOTERO_USER_ID` env vars set, and `pyzotero` + `requests` installed. See `paper-search/SKILL.md`.

## Dispatch plan

1. **Parallel execution:** `references-intro` + `references-methods` + `references-discussion`
   - Invoke 3 Agents simultaneously to search references for each section
   - Each agent calls `paper-search` for its 3-5 queries, then augments via WebSearch
2. **Consolidation:** `citation-manage`
   - Organize all references into BibTeX + RIS / ENW format

## Execution flow

```
┌────────────────────────────────────────────────────┐
│ references-intro  references-methods  references-discussion │  ← parallel
└────────────────────────────────────────────────────┘
                          ↓
                    citation-manage
```

## Standalone mode

Each sub-skill can be invoked individually to achieve the same result.
This orchestrator is a convenience batch execution.
