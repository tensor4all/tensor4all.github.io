#!/usr/bin/env python3
"""List new arXiv papers that may belong on reference.md.

Searches the arXiv API for papers submitted in the last DAYS days whose title
or abstract mentions tensor cross interpolation or quantics/quantized tensor
trains, drops papers already cited in reference.md, and writes a Markdown
issue body to stdout. Prints nothing when there are no candidates.

Usage: python3 scripts/arxiv_candidates.py [DAYS]   (default 7)
Standard library only.
"""
import datetime as dt
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFERENCE = os.path.join(ROOT, "reference.md")
API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"

# Phrases searched in titles and abstracts. Keep them specific: a broad term
# such as "tensor network" would flood the list.
PHRASES = [
    "tensor cross interpolation",
    "quantics tensor train",
    "quantics tensor trains",
    "quantized tensor train",
    "quantized tensor trains",
    "quantics",
    "tensor train cross approximation",
    "TT-cross",
]


def query(days):
    end = dt.datetime.now(dt.timezone.utc)
    start = end - dt.timedelta(days=days)
    terms = " OR ".join(f'ti:"{p}" OR abs:"{p}"' for p in PHRASES)
    date = f"submittedDate:[{start:%Y%m%d%H%M} TO {end:%Y%m%d%H%M}]"
    params = {
        "search_query": f"({terms}) AND {date}",
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "max_results": "100",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "tensor4all-reference-sweep"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except OSError:
            if attempt == 2:
                raise
            time.sleep(10)


def known_ids():
    text = open(REFERENCE, encoding="utf-8").read()
    return set(re.findall(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", text, re.I))


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    root = ET.fromstring(query(days))
    known = known_ids()
    rows = []
    for e in root.findall(f"{ATOM}entry"):
        url = e.findtext(f"{ATOM}id", "").strip()
        m = re.search(r"abs/(\d{4}\.\d{4,5})", url)
        if not m or m.group(1) in known:
            continue
        aid = m.group(1)
        title = " ".join(e.findtext(f"{ATOM}title", "").split())
        authors = [a.findtext(f"{ATOM}name", "").strip() for a in e.findall(f"{ATOM}author")]
        if len(authors) > 8:
            authors = authors[:8] + ["et al."]
        summary = " ".join(e.findtext(f"{ATOM}summary", "").split())
        if len(summary) > 400:
            summary = summary[:400].rsplit(" ", 1)[0] + " …"
        rows.append((aid, title, ", ".join(authors), summary))
    if not rows:
        return
    out = [
        f"New arXiv papers from the last {days} days that mention tensor cross "
        "interpolation or quantics/quantized tensor trains and are not yet on "
        "[reference.md](https://tensor4all.org/reference.html). "
        "Tick the ones to add; the rest can be ignored.",
        "",
    ]
    for aid, title, authors, summary in rows:
        out += [f"- [ ] **{title}**  ", f"  {authors}  ",
                f"  [arXiv:{aid}](https://arxiv.org/abs/{aid})",
                f"  > {summary}", ""]
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    run = os.environ.get("RUN_URL", "")
    out += [
        "---",
        "**Provenance** — posted by the `github-actions[bot]` account, **not** on a "
        "human request: the weekly workflow `reference-candidates.yml`"
        + (f" ([run]({run}))" if run else "")
        + f", {now}. The list comes from a keyword search of the arXiv API; no AI "
        "model chose or wrote the entries. The search script was written by AI "
        "(model: `claude-opus-5-5`) at Hiroshi's request. Review it before relying on it.",
    ]
    print("\n".join(out))


if __name__ == "__main__":
    main()
