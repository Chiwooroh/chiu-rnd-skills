---
name: references-methods
description: Use when searching for references needed in the Methods section
---

# Methods Reference Search

## Recommended prior
- `write-abstract` (recommended after abstract completion)

## Context
- Files to read: `manuscript/abstract_draft.md`, `manuscript/manuscript_draft.md`
- Output: Methods reference list (consolidated in references.md)

## Role
Researcher skilled in systematic literature searching across transportation engineering venues

## Instructions

1. Review the Methods content in `manuscript/manuscript_draft.md`.
2. Formulate **3-5 search queries** that cover the Methods' needs:
   - Original methodological papers (e.g., "fundamental diagram traffic flow", "mixed logit discrete choice", "spatio-temporal graph network traffic prediction", "negative binomial crash frequency safety performance function")
   - Dataset / benchmark papers (e.g., "PeMS dataset benchmark", "NGSIM trajectory data", "HighD trajectory dataset", "METR-LA traffic prediction")
   - Simulator papers (e.g., "SUMO microscopic traffic simulation", "VISSIM calibration validation")
3. For each query, run **WebSearch directly** against OpenAlex (`https://api.openalex.org/works?search=...` or `https://openalex.org/works?search=...`), Google Scholar, and the relevant publisher / venue sites. Capture authors, year, title, venue, volume/issue/pages, DOI / arXiv ID for each candidate.
4. **Augment with WebSearch** for items scholarly indices cover poorly: software DOIs on Zenodo (statsmodels, scikit-learn, PyTorch, lifelines, biogeme / pylogit, geopandas, OSMnx, networkx, traci), commercial-simulator manuals (PTV VISSIM, AIMSUN), agency methodological guides (HSM, HCM, NCHRP reports).
5. Mirror the consolidated list into `manuscript/references.md` for each reference: author, year, title, journal / conference, volume / issue / pages, DOI (and arXiv ID if applicable; software DOI via Zenodo if available), and a short note suggesting **citation placement within the Methods section**.

If the user explicitly wants bulk programmatic import (auto-attaching OA PDFs and creating per-query Zotero collections), point them to the separate `openalex-zotero` skill — do not invoke it implicitly.

## Standalone mode
Use AskUserQuestion to confirm the methodologies used.
