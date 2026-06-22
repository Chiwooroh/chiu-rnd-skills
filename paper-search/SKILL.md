---
name: paper-search
description: Use when scanning academic literature on a research topic. Agent-driven literature search via WebSearch and direct queries to public scholarly sources, returning a curated reference list.
---

# Paper Search

## Role
Researcher who systematically scans academic literature on a given topic and returns a curated reference list ready for `manuscript/references.md` or downstream `citation-manage`.

## Inputs
- Research query (required)
- Optional: year range, max results, source preferences (peer-reviewed only, OA only, agency reports, preprints, etc.)

## Sources

Primary tool is **WebSearch**, used directly by the agent. Useful query targets:

- **OpenAlex** — `https://api.openalex.org/works?search=<query>` for broad coverage; or `https://openalex.org/works?search=<query>` for the web UI.
- **Google Scholar** — `https://scholar.google.com/scholar?q=<query>`
- **arXiv / SSRN** — preprints
- **Publisher / journal sites** — direct title search where DOI resolution is needed
- **Domain venues** (transportation engineering): Transportation Research Part A–F, Accident Analysis & Prevention, Transportation Science, IEEE T-ITS, Journal of Transport Geography, Transportmetrica, NCHRP / TRB reports
- **Agency reports** — FHWA, USDOT, NHTSA, KOTSA, MOLIT, KOTI, OECD/ITF, EU CARE, WHO Global Status Report on Road Safety

## Procedure

1. Clarify the research query (and any date / venue / OA constraints) with the user via `AskUserQuestion` if not provided.
2. Run 2–5 WebSearch queries spanning:
   - Seminal / foundational work on the topic
   - Recent SOTA (last 2–3 years)
   - Methodological foundations relevant to the user's intended approach
   - Agency / grey literature where statistics or policy context is needed
3. For each candidate, capture: authors, year, title, venue, volume/issue/pages, DOI (or arXiv ID, or report series), and a one-line note on relevance.
4. Deduplicate by DOI; flag obvious low-quality / predatory venues.
5. Return a Markdown reference list, suitable for handing off to `manuscript/references.md`.

## Output
- A curated, deduplicated reference list with citation metadata + relevance notes.

## Related skills
- For **bulk programmatic import** of OpenAlex results into Zotero (with auto-attached OA PDFs and per-query Zotero collections), use the separate `openalex-zotero` skill. This is opt-in and not part of the default paper-search flow.
- For **citation key management** within an in-progress manuscript, use `citation-manage`.

## Standalone mode
If invoked without arguments, ask the user via `AskUserQuestion` for: research topic, scope (intro / methods / discussion / general), year range, and max results before running searches.
