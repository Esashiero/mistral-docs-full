#!/usr/bin/env python3
"""Mistral docs mirror — updater.

Builds a per-page markdown mirror from the site's own LLM exports:

  https://docs.mistral.ai/llms-full.txt   every page, canonical source markdown
  https://docs.mistral.ai/llms.txt        index of the same pages
  https://docs.mistral.ai/sitemap.xml     URL inventory (for coverage checks)
  https://docs.mistral.ai/openapi.yaml    source of the /api reference

  ./update.sh            # refresh exports, re-split, prune stale, report coverage
  ./update.sh --no-fetch # re-split the local llms-full.txt only

llms-full.txt format (since 2026-12):

    # Page Title

    Source: /relative/path

    > one-line description

    ...body...

    ---

    # Next Page Title

Every page is emitted as <path>.md with its title and description intact.

Since 2026-12 the export also carries the whole /api reference, so no scraping
step is needed: llms-full.txt is the single source of truth.

Known exclusions (reported, never mirrored):

  /                        landing page, no canonical markdown
  /robots                  machine-facing
  /resources/cookbooks/**  notebook listings, absent from llms-full.txt
  /fr/**                   French duplicates
"""
import datetime
import json
import os
import re
import subprocess
import sys

SITE = "https://docs.mistral.ai"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120 Safari/537.36")
ROOT = os.path.dirname(os.path.abspath(__file__))

ROOT_FILES = {
    "llms-full.txt": SITE + "/llms-full.txt",
    "llms.txt": SITE + "/llms.txt",
    "sitemap.xml": SITE + "/sitemap.xml",
    "openapi.yaml": SITE + "/openapi.yaml",
}

# never mirrored: machine-facing or unreachable content
SKIP = {"/robots", "/fr"}


def fetch_root():
    for name, url in ROOT_FILES.items():
        out = os.path.join(ROOT, name)
        subprocess.run(["curl", "-sL", "--retry", "3", "--retry-delay", "2",
                        "--max-time", "90", "-A", UA, "-o", out, url], check=True)
        print(f"fetched {url} -> {name} ({os.path.getsize(out)} bytes)")


def page_path(src):
    """/admin/admin-api -> admin/admin-api.md ; / -> index.md"""
    p = src.strip("/")
    return "index.md" if not p else p + ".md"


def split():
    """Return {src_path: markdown_body} parsed from the new llms-full.txt."""
    lines = open(os.path.join(ROOT, "llms-full.txt"), encoding="utf-8").read().split("\n")

    # every Source line, paired with the heading that titles it
    anchors = []
    for i, ln in enumerate(lines):
        if not ln.startswith("Source: "):
            continue
        src = ln[len("Source: "):].strip()
        title = None
        for j in range(i - 1, -1, -1):
            if lines[j].startswith("# "):
                title = j
                break
        if title is None:
            continue
        anchors.append((title, src))

    anchors.sort()
    pages = {}
    for n, (title, src) in enumerate(anchors):
        if src in SKIP:
            continue
        end = anchors[n + 1][0] if n + 1 < len(anchors) else len(lines)
        body = "\n".join(lines[title:end]).strip("\n")
        # drop the trailing horizontal-rule separator between pages
        body = re.sub(r"\n+---\s*$", "", body)
        if src in pages:                      # keep the first occurrence
            continue
        pages[src] = body + "\n"
    return pages


def write_pages(pages):
    m = {}
    for src, body in pages.items():
        rel = page_path(src)
        dest = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(dest) or ROOT, exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(body)
        m[src] = rel
    return m


def prune(m):
    """Delete .md files that no longer correspond to a live page."""
    keep = {os.path.join(ROOT, v) for v in m.values()}
    removed = []
    for dp, _, fs in os.walk(ROOT):
        if "/.git" in dp:
            continue
        for fn in fs:
            if not fn.endswith(".md") or fn == "README.md":
                continue
            p = os.path.join(dp, fn)
            if p not in keep:
                os.remove(p)
                removed.append(os.path.relpath(p, ROOT))
    for dp, _, _ in sorted(os.walk(ROOT), key=lambda t: -len(t[0])):
        if dp != ROOT and not os.listdir(dp):
            os.rmdir(dp)
    return removed


def sitemap_paths():
    """EN paths from the sitemap. Strips the <loc> tags — findall returns them."""
    xml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    urls = re.findall(r"<loc>(https://docs\.mistral\.ai[^<]*)</loc>", xml)
    out = set()
    for u in urls:
        p = u[len(SITE):] or "/"
        if p.startswith("/fr/") or p == "/fr":
            continue
        out.add(p.rstrip("/") or "/")
    # sitemap still lists 2024 release notes under the old singular path;
    # those URLs 404 and the live pages are mirrored at /resources/release-notes/
    out = {re.sub(r"^/resources/release-note/", "/resources/release-notes/", p)
           for p in out}
    return out


def title_of(rel):
    t = open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace").read(4000)
    m = re.search(r"^#\s+(.+)$", t, re.M)
    return m.group(1).strip() if m else os.path.splitext(os.path.basename(rel))[0]


def readme(m):
    by_sec = {}
    for src, rel in m.items():
        top = src.strip("/").split("/")[0] or "(root)"
        by_sec.setdefault(top, []).append((src, rel))
    today = datetime.date.today().isoformat()
    L = ["# Mistral AI — docs mirror (canonical markdown)", "",
         f"Source: <{SITE}> · Pages: {len(m)} · Updated: {today}", "",
         "Built from the site's own `llms-full.txt` export, so the markdown is the",
         "published source rather than an HTML re-render. One file per page, path",
         "mirrors the URL.", "",
         "Update with `./update.sh`.", "",
         "Not mirrored: `/` (landing page), `/robots`, `/fr/**` and the",
         "`/resources/cookbooks/**` notebook listings, none of which appear in",
         "`llms-full.txt`.", "",
         "## Sections", ""]
    for sec in sorted(by_sec, key=lambda s: (-len(by_sec[s]), s)):
        L.append(f"- **{sec}/** — {len(by_sec[sec])} pages")
    for sec in sorted(by_sec):
        L += ["", f"## {sec}/ ({len(by_sec[sec])})", ""]
        for src, rel in sorted(by_sec[sec]):
            L.append(f"- [{title_of(rel)}]({rel}) — `{src}`")
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def excluded(p):
    return (p == "/" or p == "/robots"
            or p == "/resources/cookbooks"
            or p.startswith("/resources/cookbooks/")
            or p.startswith("/fr/"))


def coverage(m):
    live = sitemap_paths()
    have = set(m)
    missing = sorted(live - have)
    excluded_n = [p for p in missing if excluded(p)]
    unexpected = [p for p in missing if not excluded(p)]
    extra = sorted(have - live)
    print(f"coverage: {len(have & live)}/{len(live)} live pages  "
          f"(mirror has {len(have)})")
    if excluded_n:
        from collections import Counter
        c = Counter("cookbooks" if p.startswith("/resources/cookbooks")
                    else ("root page" if p == "/" else p.strip("/"))
                    for p in excluded_n)
        print(f"  excluded by design ({len(excluded_n)}): "
              + ", ".join(f"{k}={v}" for k, v in c.most_common()))
    if unexpected:
        print(f"  NOT MIRRORED ({len(unexpected)}): "
              + ", ".join(unexpected[:20]))
    if extra:
        print(f"  in mirror but not sitemap ({len(extra)}): "
              + ", ".join(extra[:10]))
    return unexpected


def main():
    if "--no-fetch" not in sys.argv:
        fetch_root()
    pages = split()
    if len(pages) < 100:
        sys.exit(f"refusing to write: only {len(pages)} pages parsed from llms-full.txt")
    m = write_pages(pages)
    removed = prune(m)
    json.dump(dict(sorted(m.items())), open(os.path.join(ROOT, "map.json"), "w"), indent=2)
    readme(m)
    print(f"pages: {len(m)}  pruned: {len(removed)}")
    for r in removed:
        print("  -", r)
    coverage(m)


if __name__ == "__main__":
    main()
