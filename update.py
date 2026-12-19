#!/usr/bin/env python3
"""Mistral docs mirror — updater.

Builds a per-page markdown mirror from the site's own LLM exports:

  https://docs.mistral.ai/llms-full.txt   every page, canonical source markdown
  https://docs.mistral.ai/llms.txt        index of the same pages
  https://docs.mistral.ai/sitemap.xml     URL inventory (incl. pages absent from llms.txt)
  https://docs.mistral.ai/openapi.yaml    source of the /api/* reference pages

  ./update.sh                # refresh root files, re-split, prune stale pages
  ./update.sh --no-fetch     # re-split the local llms-full.txt only

Pages that exist in the sitemap but not in llms-full.txt (the /api reference and
the cookbook listings) are not covered here; see fetch-api.sh for those.
"""
import json, os, re, subprocess, sys, datetime

SITE = "https://docs.mistral.ai"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
ROOT = os.path.dirname(os.path.abspath(__file__))

ROOT_FILES = {
    "llms-full.txt": SITE + "/llms-full.txt",
    "llms.txt": SITE + "/llms.txt",
    "sitemap.xml": SITE + "/sitemap.xml",
    "openapi.yaml": SITE + "/openapi.yaml",
}

# section -> human label, in the order llms.txt lists them
SECTIONS = ["Getting Started", "Admin", "Studio", "Vibe", "Inference", "Models", "Resources"]


def fetch_root():
    for name, url in ROOT_FILES.items():
        out = os.path.join(ROOT, name)
        subprocess.run(["curl", "-sL", "--retry", "3", "--retry-delay", "2",
                        "--max-time", "90", "-A", UA, "-o", out, url], check=True)
        print(f"fetched {url} -> {name} ({os.path.getsize(out)} bytes)")


def page_path(url):
    """https://docs.mistral.ai/admin/x.md -> admin/x.md"""
    p = url.split(SITE, 1)[1]
    if not p.endswith(".md"):
        p += ".md"
    return p.lstrip("/")


def split():
    """llms-full.txt is:  [Label]\\nSource: <url>\\n\\n# Title\\n\\nbody"""
    text = open(os.path.join(ROOT, "llms-full.txt"), encoding="utf-8").read()
    lines = text.split("\n")
    pages, cur = {}, None
    for i, line in enumerate(lines):
        m = re.match(r"^Source: (https://docs\.mistral\.ai/\S+)$", line)
        if m:
            # the line above the Source line is the page label in brackets
            cur = {"url": m.group(1), "start": i + 1}
            if i > 0 and re.match(r"^\[[^\]]*\]$", lines[i - 1]):
                pages.setdefault("_labels", {})[m.group(1)] = lines[i - 1][1:-1]
            pages[m.group(1)] = cur
        elif cur is not None:
            pass
    # bodies run until the next page's label line (or EOF)
    urls = [u for u in pages if u != "_labels"]
    out = {}
    for idx, url in enumerate(urls):
        start = pages[url]["start"] + 1  # skip blank line after Source
        if idx + 1 < len(urls):
            end = pages[urls[idx + 1]]["start"] - 1  # the next page's Source line
        else:
            end = len(lines)
        # the next page's [Label] line sits just above its Source line: strip it
        while end > start and lines[end - 1].strip() == "":
            end -= 1
        if end > start and re.match(r"^\[[^\]]*\]$", lines[end - 1]):
            end -= 1
        while end > start and lines[end - 1].strip() == "":
            end -= 1
        body = "\n".join(lines[start:end]).strip("\n")
        out[url] = body + "\n"
    return out, pages.get("_labels", {})


def write_pages(bodies):
    m = {}
    for url, body in bodies.items():
        rel = page_path(url)
        dest = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(body)
        m[url.split(SITE, 1)[1].removesuffix(".md")] = rel
    return m


def scan_html(m):
    """Pages scraped by fetch-html.sh (/api reference + HTML-only docs) are listed in
    html-map.json; merge them so they land in map.json and survive pruning."""
    p = os.path.join(ROOT, "html-map.json")
    if os.path.exists(p):
        m.update(json.load(open(p)))
    return m


def prune(m):
    """Delete mirror .md files that no longer correspond to a live page."""
    keep = {os.path.join(ROOT, v) for v in m.values()}
    removed = []
    for dp, _, fs in os.walk(ROOT):
        if "/.git" in dp:
            continue
        for fn in fs:
            if not fn.endswith(".md") or fn in ("README.md",):
                continue
            p = os.path.join(dp, fn)
            if os.path.relpath(p, ROOT) in ("README.md",):
                continue
            if p not in keep:
                os.remove(p)
                removed.append(os.path.relpath(p, ROOT))
    # drop empty dirs
    for dp, _, _ in sorted(os.walk(ROOT), key=lambda t: -len(t[0])):
        if dp != ROOT and not os.listdir(dp):
            os.rmdir(dp)
    return removed


def title_of(rel):
    t = open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace").read(4000)
    m = re.search(r"^#\s+(.+)$", t, re.M)
    return m.group(1).strip() if m else os.path.splitext(os.path.basename(rel))[0]


def readme(m, labels):
    by_sec = {}
    for url, rel in m.items():
        top = url.strip("/").split("/")[0]
        by_sec.setdefault(top, []).append((url, rel))
    today = datetime.date.today().isoformat()
    L = ["# Mistral AI — docs mirror (canonical markdown)", "",
         f"Source: <{SITE}> · Pages: {len(m)} · Updated: {today}", "",
         "Built from the site's own LLM exports (`llms-full.txt`), so the markdown is the",
         "published source, not an HTML re-render. One file per page, path mirrors the URL.", "",
         "Update with `./update.sh`.", "",
         "`openapi.yaml` is the source the `/api/*` reference pages are generated from.", "",
         "## Sections", ""]
    for sec in sorted(by_sec, key=lambda s: (-len(by_sec[s]), s)):
        L.append(f"- **{sec}/** — {len(by_sec[sec])} pages")
    for sec in sorted(by_sec):
        L += ["", f"## {sec}/ ({len(by_sec[sec])})", ""]
        for url, rel in sorted(by_sec[sec]):
            L.append(f"- [{title_of(rel)}]({rel}) — `{url}`")
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def main():
    if "--no-fetch" not in sys.argv:
        fetch_root()
    bodies, labels = split()
    if len(bodies) < 100:
        sys.exit(f"refusing to write: only {len(bodies)} pages parsed from llms-full.txt")
    m = scan_html(write_pages(bodies))
    removed = prune(m)
    json.dump(dict(sorted(m.items())), open(os.path.join(ROOT, "map.json"), "w"), indent=2)
    readme(m, labels)
    print(f"pages: {len(m)}  pruned: {len(removed)}")
    for r in removed:
        print("  -", r)


if __name__ == "__main__":
    main()
