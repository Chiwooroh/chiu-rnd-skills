---
name: references-intro
description: Use when searching for references needed in the Introduction section
---

# Introduction Reference Search

## Recommended prior
- `write-abstract` (recommended after abstract completion)

## Context
- Files to read: `manuscript/abstract_draft.md`, `manuscript/manuscript_draft.md`
- Output: Introduction reference list (consolidated in references.md)

## Role
Researcher skilled in systematic literature searching across transportation engineering venues

## Instructions

1. Review `manuscript/abstract_draft.md` and the Introduction content.
2. Formulate **3-5 search queries** that cover the Introduction's needs:
   - Background statistics (congestion, fatalities, mode share, freight, KSI, etc.)
   - Seminal prior work on the topic
   - Recent SOTA (last 2-3 years) on the same problem
   - Literature supporting the research gap
3. For each query, run **WebSearch directly** against OpenAlex (`https://api.openalex.org/works?search=...` or `https://openalex.org/works?search=...`), Google Scholar, and the relevant publisher / venue sites. Capture authors, year, title, venue, volume/issue/pages, DOI / arXiv ID for each candidate.
4. **Augment with WebSearch** for sources scholarly indices miss: agency reports (FHWA, USDOT, NHTSA, KOTSA, MOLIT, KOTI, TRB Special Reports, OECD/ITF, EU CARE, WHO Global Status Report on Road Safety), conference proceedings not yet indexed, very recent preprints.
5. Mirror the consolidated list into `manuscript/references.md` for each reference: author, year, title, journal / conference / report series, volume / issue / pages, DOI (and arXiv ID if applicable), and a short note suggesting **citation placement within the Introduction section**.

If the user explicitly wants bulk programmatic import (auto-attaching OA PDFs and creating per-query Zotero collections), point them to the separate `openalex-zotero` skill — do not invoke it implicitly.

## Standalone mode
Use AskUserQuestion to confirm the research topic and Introduction content.
