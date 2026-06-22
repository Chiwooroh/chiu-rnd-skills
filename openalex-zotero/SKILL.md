---
name: openalex-zotero
description: Use when the user explicitly asks to import OpenAlex search results (metadata + open-access PDFs) into a Zotero collection programmatically. Standalone — not auto-invoked by other skills.
---

# OpenAlex → Zotero Importer

## Role
Standalone batch importer that queries OpenAlex and pushes the results — metadata, abstract, topic tags, and open-access PDFs — into a named Zotero collection (folder) in the user's personal library.

## Prerequisites

Python packages:
```
pip install pyzotero requests truststore
```

`truststore` delegates TLS verification to the Windows certificate store. It is required because some upstream certs (e.g. Cloudflare-fronted `api.openalex.org`) omit the Authority Key Identifier extension that strict OpenSSL rejects.

Environment variables:
- `ZOTERO_API_KEY` — generated at https://www.zotero.org/settings/keys (needs library write access)
- `ZOTERO_USER_ID` — numeric user ID shown on the same page
- `OPENALEX_EMAIL` — *(optional, recommended)* email for the OpenAlex polite pool

If any of the required ones is missing the script exits with a clear error.

## Defaults
- `--type article`
- `--from-year` = current year − 5
- `--sort relevance_score:desc`
- OA-agnostic (returns both OA and non-OA)
- PDF auto-download **enabled** (Best OA Location PDF; attached to its Zotero item)
- Collection name = the search query as-is
- Skip duplicates by DOI (no double-imports)

## Inputs

When invoked standalone, use `AskUserQuestion` to gather:
1. **Search query** (required)
2. Max results (default 25)
3. Year range (default: last 5 years)
4. Override collection name (default: query string)
5. Any extra filter (`--oa-only`, `--type review`, alternative `--sort`, `--no-pdf`)

## Execution

Run the bundled script:

```bash
python openalex-zotero/scripts/openalex_zotero.py "<query>" \
  --max 25 \
  --from-year <YYYY> \
  [--to-year <YYYY>] \
  [--type article|review|book-chapter|any] \
  [--oa-only] \
  [--sort relevance_score:desc|cited_by_count:desc|publication_date:desc] \
  [--collection "<folder name>"] \
  [--no-pdf]
```

Pipeline implemented by the script:

1. Query OpenAlex (polite pool when `OPENALEX_EMAIL` is set), paginate via cursor
2. Reconstruct abstracts from OpenAlex's inverted-index format
3. Map each Work → Zotero `journalArticle` template (title, DOI, authors, journal, volume/issue/pages, ISSN, date, abstract, URL, language, OpenAlex ID + cited_by_count in `Extra`, top-5 topic tags)
4. Find or create the Zotero collection by name
5. Pre-check existing DOIs in the library and skip duplicates
6. Create items in batches of 50 with gentle pacing
7. For each new item with a Best OA Location PDF, download it and attach via `attachment_simple`
8. Write a JSON log to `openalex-zotero/logs/{slug}_{timestamp}.json`

## Output
- New items in the user's Zotero, under the named collection (folder)
- Open-access PDFs attached to the corresponding items where available
- JSON log file at `openalex-zotero/logs/`

## Standalone scope
This skill is user-driven. It is **not** auto-invoked by `references-intro`, `references-methods`, `references-discussion`, or any other skill — those skills run agent-driven literature scans (WebSearch, etc.) and only point users here when they explicitly want bulk programmatic import.
