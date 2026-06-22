---
name: citation-manage
description: Use when organizing references into Endnote / BibTeX format and managing citation files for transportation engineering manuscripts
---

# Bibliography Organization (Endnote + BibTeX)

## Recommended prior
- `references-intro`, `references-methods`, `references-discussion` (after reference lists are complete)

## Context
- Files to read: `manuscript/references.md`
- Output: `manuscript/citation/`

## Role
Bibliography management specialist for transportation engineering submissions

## Instructions

1. Read the complete reference list from `manuscript/references.md`
2. For each reference, use WebSearch (CrossRef DOI lookup, arXiv API, TRID, agency report catalogs) to collect accurate bibliographic information:
   - Author, year, title, journal / conference / report series, volume / issue / pages, DOI (and arXiv ID where applicable)
   - For agency / standards documents: issuing body (FHWA, NCHRP, AASHTO, TRB, MOLIT, KOTI, KOTSA, OECD/ITF), report number, year, URL
   - For datasets / software / simulators: include Zenodo DOI or official version + access date
3. Produce **both** export formats and save to `manuscript/citation/`:
   - **BibTeX** (`references.bib`) — primary format for LaTeX submissions (Elsevier `elsarticle`, IEEE `IEEEtran`, ASCE, TRR templates)
   - **Endnote / RIS** (`references.ris`, `references.enw`) — for Word workflows
4. Match the citation style required by the target journal (Elsevier numeric / Harvard, IEEE numeric, APA 7, ASCE author-date, TRB style)
5. Remove duplicate references, normalize author name formatting, and review for consistency
6. Cross-check that every in-text citation in `manuscript/manuscript_draft.md` has a matching entry, and flag any orphaned bibliography entries

## Standalone mode
If `manuscript/references.md` does not exist, use AskUserQuestion to confirm the reference list and the target citation style.
