#!/usr/bin/env python3
"""openalex_zotero.py

Search OpenAlex and import the results into a Zotero collection (folder).
Optionally downloads the open-access PDF of each work and attaches it
to the corresponding Zotero item.

Required environment variables:
    ZOTERO_API_KEY    Zotero API key (zotero.org/settings/keys, needs write access)
    ZOTERO_USER_ID    Zotero numeric user ID (shown on the same page)

Optional environment variables:
    OPENALEX_EMAIL    Email for the OpenAlex polite pool (recommended)

Usage:
    python openalex_zotero.py "<query>" \
        [--collection NAME] [--max N] \
        [--from-year YYYY] [--to-year YYYY] \
        [--type article|review|book-chapter|...|any] \
        [--oa-only] [--sort relevance_score:desc|cited_by_count:desc|publication_date:desc] \
        [--no-pdf] [--log-dir DIR]

Defaults:
    --max 25
    --from-year (current year - 5)
    --type article
    --sort relevance_score:desc
    PDF auto-download enabled
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

OPENALEX_BASE = "https://api.openalex.org/works"


def _require_deps():
    """Import heavy deps lazily so --help works without them installed."""
    global requests, zotero
    # Import requests FIRST so any certifi-win32 import hook runs against the
    # unpatched ssl module. Then inject truststore for Windows-native TLS
    # verification (handles certs missing the Authority Key Identifier ext,
    # e.g. Cloudflare-fronted api.openalex.org).
    try:
        import requests as _requests  # noqa: F401
    except ImportError:
        sys.stderr.write("ERROR: missing dependency 'requests'. Install with:\n"
                         "    pip install requests pyzotero\n")
        sys.exit(2)
    try:
        import truststore
        truststore.inject_into_ssl()
    except ImportError:
        sys.stderr.write("ERROR: missing dependency 'truststore'. Install with:\n"
                         "    pip install truststore\n")
        sys.exit(2)
    try:
        from pyzotero import zotero as _zotero  # noqa: F401
    except ImportError:
        sys.stderr.write("ERROR: missing dependency 'pyzotero'. Install with:\n"
                         "    pip install pyzotero requests\n")
        sys.exit(2)
    requests = _requests
    zotero = _zotero


requests = None
zotero = None


# -------------------- OpenAlex --------------------

def reconstruct_abstract(inverted_index):
    if not inverted_index:
        return ""
    positions = []
    for word, idxs in inverted_index.items():
        for idx in idxs:
            positions.append((idx, word))
    positions.sort()
    return " ".join(word for _, word in positions)


def search_openalex(query, max_results=25, year_from=None, year_to=None,
                    type_filter="article", oa_only=False,
                    sort="relevance_score:desc", email=None):
    """Page through OpenAlex search results until max_results is reached."""
    filters = []
    if type_filter:
        filters.append(f"type:{type_filter}")
    if year_from:
        filters.append(f"from_publication_date:{year_from}-01-01")
    if year_to:
        filters.append(f"to_publication_date:{year_to}-12-31")
    if oa_only:
        filters.append("is_oa:true")

    results = []
    cursor = "*"
    per_page = min(200, max(1, max_results))

    while len(results) < max_results:
        params = {
            "search": query,
            "per-page": per_page,
            "cursor": cursor,
            "sort": sort,
        }
        if filters:
            params["filter"] = ",".join(filters)
        if email:
            params["mailto"] = email

        r = requests.get(OPENALEX_BASE, params=params, timeout=30)
        r.raise_for_status()
        data = r.json()
        batch = data.get("results", [])
        if not batch:
            break
        results.extend(batch)

        cursor = (data.get("meta") or {}).get("next_cursor")
        if not cursor:
            break
        if len(results) >= max_results:
            break
        time.sleep(0.1)

    return results[:max_results]


# -------------------- Zotero --------------------

def get_or_create_collection(zot, name):
    """Return key of an existing Zotero collection with that exact name, or create it."""
    cols = zot.collections()
    for c in cols:
        if c.get("data", {}).get("name") == name:
            return c["key"]
    resp = zot.create_collections([{"name": name}])
    success = resp.get("success") or resp.get("successful")
    if not success:
        raise RuntimeError(f"Failed to create collection '{name}': {resp}")
    first = next(iter(success.values()))
    if isinstance(first, dict):
        return first.get("key")
    return first  # already a key string


def to_zotero_item(work, template):
    """Convert one OpenAlex Work into a Zotero journalArticle item dict."""
    item = dict(template)
    item["title"] = work.get("title") or work.get("display_name") or ""

    doi = work.get("doi") or ""
    if doi.startswith("https://doi.org/"):
        doi = doi[len("https://doi.org/"):]
    item["DOI"] = doi

    creators = []
    for a in work.get("authorships", []) or []:
        name = ((a.get("author") or {}).get("display_name") or "").strip()
        if not name:
            continue
        parts = name.rsplit(" ", 1)
        if len(parts) == 2:
            first, last = parts[0], parts[1]
        else:
            first, last = "", name
        creators.append({
            "creatorType": "author",
            "firstName": first,
            "lastName": last,
        })
    if creators:
        item["creators"] = creators

    pl = work.get("primary_location") or {}
    src = pl.get("source") or {}
    item["publicationTitle"] = src.get("display_name") or ""
    item["ISSN"] = src.get("issn_l") or ""

    item["date"] = work.get("publication_date") or str(work.get("publication_year") or "")

    biblio = work.get("biblio") or {}
    item["volume"] = biblio.get("volume") or ""
    item["issue"] = biblio.get("issue") or ""
    fp = biblio.get("first_page") or ""
    lp = biblio.get("last_page") or ""
    item["pages"] = f"{fp}-{lp}" if fp and lp else (fp or "")

    item["abstractNote"] = reconstruct_abstract(work.get("abstract_inverted_index"))
    item["url"] = pl.get("landing_page_url") or work.get("id") or ""
    item["language"] = work.get("language") or ""

    extra_lines = []
    if work.get("cited_by_count") is not None:
        extra_lines.append(f"OpenAlex cited_by_count: {work['cited_by_count']}")
    if work.get("id"):
        extra_lines.append(f"OpenAlex ID: {work['id']}")
    item["extra"] = "\n".join(extra_lines)

    # Tags from topics (preferred) or concepts (fallback)
    tags = []
    seen = set()
    for t in (work.get("topics") or [])[:5]:
        name = t.get("display_name")
        if name and name not in seen:
            tags.append({"tag": name, "type": 1})
            seen.add(name)
    if not tags:
        for c in (work.get("concepts") or []):
            if (c.get("score") or 0) >= 0.4:
                name = c.get("display_name")
                if name and name not in seen:
                    tags.append({"tag": name, "type": 1})
                    seen.add(name)
                if len(tags) >= 5:
                    break
    if tags:
        item["tags"] = tags

    return item


def find_existing_dois(zot, dois):
    """Return lowercase set of DOIs already present in the user's library."""
    existing = set()
    for doi in dois:
        if not doi:
            continue
        try:
            results = zot.items(q=doi, qmode="everything", limit=5)
            for r in results:
                rd = (r.get("data", {}).get("DOI") or "").lower()
                if rd == doi.lower():
                    existing.add(doi.lower())
                    break
        except Exception:
            pass
    return existing


# -------------------- PDF helpers --------------------

def download_pdf(url, dest_path, timeout=60):
    headers = {"User-Agent": "Mozilla/5.0 (compatible; openalex-zotero-skill)"}
    r = requests.get(url, headers=headers, timeout=timeout, stream=True,
                     allow_redirects=True)
    r.raise_for_status()
    with open(dest_path, "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
    return dest_path


def slugify(s, maxlen=80):
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE).strip()
    s = re.sub(r"[\s-]+", "_", s)
    return s[:maxlen] or "paper"


# -------------------- Main --------------------

def main():
    parser = argparse.ArgumentParser(
        description="Search OpenAlex and import results into Zotero",
    )
    parser.add_argument("query", help="OpenAlex full-text search query")
    parser.add_argument("--collection", default=None,
                        help="Zotero collection name (default: query as-is)")
    parser.add_argument("--max", type=int, default=25,
                        help="Max number of results (default 25)")
    parser.add_argument("--from-year", type=int, default=None,
                        help="Earliest publication year (default: current year - 5)")
    parser.add_argument("--to-year", type=int, default=None,
                        help="Latest publication year (default: none)")
    parser.add_argument("--type", default="article",
                        help="OpenAlex type filter (default 'article'; use 'any' to disable)")
    parser.add_argument("--oa-only", action="store_true",
                        help="Restrict to open-access works")
    parser.add_argument("--sort", default="relevance_score:desc",
                        help="Sort key (relevance_score:desc / cited_by_count:desc / "
                             "publication_date:desc)")
    parser.add_argument("--no-pdf", action="store_true",
                        help="Skip downloading and attaching open-access PDFs")
    parser.add_argument("--log-dir", default=None,
                        help="Directory for the JSON log (default: paper-search/logs)")
    args = parser.parse_args()

    _require_deps()

    api_key = os.environ.get("ZOTERO_API_KEY")
    user_id = os.environ.get("ZOTERO_USER_ID")
    email = os.environ.get("OPENALEX_EMAIL")

    if not api_key or not user_id:
        sys.stderr.write(
            "ERROR: ZOTERO_API_KEY and ZOTERO_USER_ID must be set in the environment.\n"
            "  PowerShell:  $env:ZOTERO_API_KEY = '...'; $env:ZOTERO_USER_ID = '...'\n"
            "  Bash:        export ZOTERO_API_KEY=... ; export ZOTERO_USER_ID=...\n"
        )
        sys.exit(2)

    if args.from_year is None:
        args.from_year = datetime.now().year - 5
    type_filter = None if args.type.lower() == "any" else args.type
    collection_name = args.collection or args.query

    print(f"[1/5] OpenAlex search: '{args.query}' "
          f"(max={args.max}, year>={args.from_year}"
          f"{', year<=' + str(args.to_year) if args.to_year else ''}"
          f"{', type=' + type_filter if type_filter else ''}"
          f"{', oa-only' if args.oa_only else ''}, sort={args.sort})")
    works = search_openalex(
        query=args.query, max_results=args.max,
        year_from=args.from_year, year_to=args.to_year,
        type_filter=type_filter, oa_only=args.oa_only,
        sort=args.sort, email=email,
    )
    print(f"      Found {len(works)} works.")
    if not works:
        print("No results. Exiting.")
        return

    print(f"[2/5] Connecting to Zotero (user {user_id})...")
    zot = zotero.Zotero(user_id, "user", api_key)
    template = zot.item_template("journalArticle")

    print(f"[3/5] Resolving collection '{collection_name}'...")
    coll_key = get_or_create_collection(zot, collection_name)

    print(f"[4/5] Building items + checking duplicates by DOI...")
    items, pdf_urls = [], []
    for w in works:
        it = to_zotero_item(w, template)
        it["collections"] = [coll_key]
        items.append(it)
        pdf = (w.get("best_oa_location") or {}).get("pdf_url")
        pdf_urls.append(pdf)

    dois = [it.get("DOI", "") for it in items]
    existing_dois = find_existing_dois(zot, dois)
    if existing_dois:
        print(f"      Skipping {len(existing_dois)} duplicates already in library.")

    new_items, new_pdf_urls = [], []
    for it, pdf in zip(items, pdf_urls):
        d = (it.get("DOI") or "").lower()
        if d and d in existing_dois:
            continue
        new_items.append(it)
        new_pdf_urls.append(pdf)

    print(f"      {len(new_items)} new items to create.")

    created_pairs = []  # list of (index_in_new_items, zotero_item_key)
    for i in range(0, len(new_items), 50):
        batch = new_items[i:i + 50]
        resp = zot.create_items(batch)
        success = resp.get("success") or {}
        for idx_str, key in success.items():
            try:
                created_pairs.append((i + int(idx_str), key))
            except ValueError:
                pass
        failed = resp.get("failed") or {}
        if failed:
            sys.stderr.write(f"      WARNING: failures in batch starting at {i}: {failed}\n")
        time.sleep(0.5)  # gentle pacing

    created_pairs.sort()
    print(f"      Created {len(created_pairs)} items in collection '{collection_name}'.")

    if not args.no_pdf:
        print("[5/5] Downloading + attaching open-access PDFs...")
        tmp_root = Path(tempfile.gettempdir()) / "openalex_zotero_pdf"
        tmp_root.mkdir(parents=True, exist_ok=True)
        attached = failed = skipped = 0
        for idx, item_key in created_pairs:
            pdf_url = new_pdf_urls[idx]
            if not pdf_url:
                skipped += 1
                continue
            slug = slugify(new_items[idx].get("title", "") or item_key, maxlen=60)
            pdf_path = tmp_root / f"{slug}_{item_key}.pdf"
            try:
                download_pdf(pdf_url, pdf_path)
                zot.attachment_simple([str(pdf_path)], item_key)
                attached += 1
            except Exception as e:
                failed += 1
                sys.stderr.write(f"      PDF failed for {item_key} ({pdf_url}): {e}\n")
        print(f"      PDFs: attached={attached}, failed={failed}, no-OA-link={skipped}")
    else:
        print("[5/5] PDF download skipped (--no-pdf).")

    log_dir = Path(args.log_dir) if args.log_dir else Path(__file__).resolve().parent.parent / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_path = log_dir / f"{slugify(collection_name)}_{ts}.json"
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump({
            "query": args.query,
            "collection": collection_name,
            "collection_key": coll_key,
            "created_keys": [k for _, k in created_pairs],
            "skipped_dois": sorted(existing_dois),
            "openalex_ids": [w.get("id") for w in works],
            "params": {
                "max": args.max,
                "from_year": args.from_year,
                "to_year": args.to_year,
                "type": args.type,
                "oa_only": args.oa_only,
                "sort": args.sort,
                "pdf": not args.no_pdf,
            },
        }, f, ensure_ascii=False, indent=2)
    print(f"Log: {log_path}")


if __name__ == "__main__":
    main()
