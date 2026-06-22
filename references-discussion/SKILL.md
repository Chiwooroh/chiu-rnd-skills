---
name: references-discussion
description: Use when searching for references needed in the Discussion section
---

# Discussion Reference Search

## Recommended prior
- `write-abstract` (recommended after abstract completion)

## Context
- Files to read: `manuscript/abstract_draft.md`, `manuscript/manuscript_draft.md`
- Output: Discussion reference list (consolidated in references.md)

## Role
Researcher skilled in systematic literature searching across transportation engineering venues

## Instructions

1. Review the Discussion content in `manuscript/manuscript_draft.md`.
2. Formulate **3-5 search queries** that cover the Discussion's needs:
   - Comparative studies on the same dataset / benchmark (e.g., "PeMS METR-LA RMSE traffic prediction comparison")
   - Studies reporting agreeing / contradictory results
   - Methodological-limitation literature (e.g., "regression to the mean safety evaluation", "IIA mixed logit", "transferability crash modification factor")
3. For each query, run **WebSearch directly** against OpenAlex (`https://api.openalex.org/works?search=...` or `https://openalex.org/works?search=...`), Google Scholar, and the relevant publisher / venue sites. Capture authors, year, title, venue, volume/issue/pages, DOI / arXiv ID for each candidate.
4. **Augment with WebSearch** for sources scholarly indices miss: agency reports (FHWA, AASHTO, NCHRP, KOTI, MOLIT) that contextualize policy / operational implications, very recent preprints, and conference proceedings not yet indexed.
5. Mirror the consolidated list into `manuscript/references.md` for each reference: author, year, title, journal / conference / report, volume / issue / pages, DOI (and arXiv ID if applicable), and a short note suggesting **citation placement within the Discussion section**.

If the user explicitly wants bulk programmatic import (auto-attaching OA PDFs and creating per-query Zotero collections), point them to the separate `openalex-zotero` skill — do not invoke it implicitly.

## Standalone mode
Use AskUserQuestion to confirm the key discussion points.
