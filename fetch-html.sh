#!/usr/bin/env bash
# Fetch pages that have NO canonical markdown through the local Firecrawl instance.
#
# Two groups:
#   * the /api/* reference — generated from openapi.yaml, served as rendered HTML
#   * pages present in the sitemap but absent from llms-full.txt (a handful of
#     studio / developers / le-chat / getting-started pages, and the cookbook
#     listings, which are excluded by default)
#
# Everything else comes from llms-full.txt via update.py. Owned pages are recorded
# in html-map.json so update.py merges them into map.json and never prunes them.
#
#   ./fetch-html.sh              # fetch missing pages only
#   ./fetch-html.sh --force      # refetch everything
#   ./fetch-html.sh --cookbooks  # also fetch the 137 cookbook listings
#   ./fetch-html.sh URL          # one specific URL
set -euo pipefail
cd "$(dirname "$0")"

# NOTE: FIRECRAWL_API_URL in the environment points at a LAN address that refuses
# connections from here, so use the local container port.
FC="${FC_URL:-http://localhost:3002}"

python3 - "$FC" "$@" <<'PY'
import json, os, re, subprocess, sys, urllib.request, concurrent.futures

fc = sys.argv[1]
args = sys.argv[2:]
FORCE = "--force" in args
COOKBOOKS = "--cookbooks" in args
ONLY = [a for a in args if a.startswith("http")]

SITE = "https://docs.mistral.ai"
ROOT = "."
MAP = json.load(open("map.json")) if os.path.exists("map.json") else {}
HTML_MAP_PATH = "html-map.json"
html_map = json.load(open(HTML_MAP_PATH)) if os.path.exists(HTML_MAP_PATH) else {}

sm = open("sitemap.xml", encoding="utf-8").read()
live = sorted({u.rstrip("/") for u in
               re.findall(r"<loc>(https://docs\.mistral\.ai/[^<]*)</loc>", sm)
               if "/fr/" not in u})
have = {"https://docs.mistral.ai" + k for k in MAP}

def wanted(u):
    p = u.split(SITE, 1)[1]
    if p in ("", "/", "/robots", "/robots.txt") or "%25" in p or p == "/fr":
        return False
    if "/cookbooks" in p and not COOKBOOKS:
        return False
    if p == "/api":
        return False          # the /api root is a redirect; api/index.md is generated
    return True

def owned(u):
    return u.split(SITE, 1)[1] in html_map

urls = ONLY or [u for u in live if wanted(u) and (u not in have or owned(u))]

NAV = re.compile(r"^\s*(\*+\s+)?\[[^\]]*\]\([^)]*\)\s*$")
DECOR = re.compile(r"^(!\[[^\]]*\]\(https://docs\.mistral\.ai/_next/image[^)]*\))+$")
CHROME = {"Toggle theme", "Download OpenAPI Spec", "Home", "Copy page", "On this page",
          "Copy section link"}
# a sidebar entry: a bare label or a link to the docs site, as a top-level bullet
BULLET = re.compile(r"^\s*\*\s+(\[[^\]]+\]\(https://docs\.mistral\.ai/[^)]*\)|[^\[\]()]{1,60})$")


def strip_nav_blocks(lines):
    """Drop runs of >=3 sidebar bullets; the sidebar is re-rendered in-page on some
    routes, so it can appear after the content starts."""
    out, block = [], []
    def flush():
        nonlocal block
        if sum(1 for l in block if BULLET.match(l)) < 3:
            out.extend(block)
        block = []
    for ln in lines:
        if ln.strip() == "" or BULLET.match(ln):
            block.append(ln)
        else:
            flush()
            out.append(ln)
    flush()
    return out


def scrape(url):
    body = json.dumps({"url": url, "formats": ["markdown"],
                       "onlyMainContent": True}).encode()
    req = urllib.request.Request(fc + "/v1/scrape", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return (json.load(r).get("data") or {}).get("markdown") or ""


def clean(md):
    lines = md.split("\n")
    i = 0
    while i < len(lines) and (lines[i].strip() == "" or NAV.match(lines[i])):
        i += 1
    kept = []
    for ln in lines[i:]:
        s = ln.strip()
        if DECOR.match(s):
            continue
        if s in CHROME:
            continue
        kept.append(ln)
    # the sidebar is not always link-shaped; content starts at the first heading
    for k in range(len(kept)):
        if re.match(r"^#{1,6} \S", kept[k]) or (
                k + 1 < len(kept) and re.match(r"^(=+|-{3,})$", kept[k + 1].strip())):
            kept = kept[k:]
            break
    kept = strip_nav_blocks(kept)
    # the "on this page" rail repeats the next heading as a bare line
    dedup = []
    for j, ln in enumerate(kept):
        if ln.strip():
            k = j + 1
            while k < len(kept) and kept[k].strip() == "":
                k += 1
            if (k < len(kept) and kept[k].startswith("## ")
                    and kept[k][3:].strip() == ln.strip()):
                continue
        dedup.append(ln)
    kept = dedup
    text = "\n".join(kept)
    text = re.sub(r"\[#\]\(https?://[^)]*\)", "", text)
    text = re.sub(r"^(.+)\n=+$", r"# \1", text, flags=re.M)
    text = re.sub(r"^(.+)\n-{3,}$", r"## \1", text, flags=re.M)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"^-{4,}$", "---", text, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def dest(url):
    p = url.split(SITE, 1)[1].strip("/")
    return p + ".md"


def redirect_target(url):
    out = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{redirect_url}",
                          "--max-time", "20", url], capture_output=True, text=True)
    return out.stdout.strip()


def one(url):
    rel = dest(url)
    if os.path.exists(rel) and not FORCE:
        return url, rel, None, "kept"
    tgt = redirect_target(url)
    if tgt and tgt.rstrip("/") != url.rstrip("/"):
        return url, rel, None, "moved:" + tgt
    try:
        md = clean(scrape(url))
        if not md.strip():
            return url, rel, "empty", None
        os.makedirs(os.path.dirname(rel) or ".", exist_ok=True)
        open(rel, "w", encoding="utf-8").write(md)
        return url, rel, None, "fetched"
    except Exception as e:
        return url, rel, str(e), None


print(f"{len(urls)} page(s) to consider")
ok = fail = kept = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    for url, rel, err, status in ex.map(one, urls):
        if err:
            fail += 1
            print(f"  FAIL {url}: {err}")
            continue
        if status.startswith("moved:"):
            html_map.pop(url.split(SITE, 1)[1], None)
            if os.path.exists(rel):
                os.remove(rel)
            print(f"  MOVED {url} -> {status[6:]} (already mirrored there)")
            continue
        html_map[url.split(SITE, 1)[1]] = rel
        if status == "fetched":
            ok += 1
        else:
            kept += 1

# api/index.md — the /api root is a redirect, so build a real index
if os.path.isdir("api") and not ONLY:
    entries = []
    for dp, _, fs in os.walk("api"):
        for f in sorted(fs):
            if not f.endswith(".md") or f == "index.md":
                continue
            p = os.path.join(dp, f)
            first = open(p, encoding="utf-8").readline().lstrip("# ").strip()
            rel = os.path.relpath(p, "api").removesuffix(".md")
            entries.append(("/api/" + rel, first or rel))
    entries.sort()
    lines = ["# API reference", "",
             f"Endpoint reference for the Mistral API — {len(entries)} pages, one per endpoint group.",
             "", "Generated from `openapi.yaml`; scraped from the rendered site.",
             "", "Update with `./fetch-html.sh`.", "", "## Endpoints", ""]
    lines += [f"- [{t}]({u.removeprefix('/api/')}) — `{u}`" for u, t in entries]
    open("api/index.md", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    html_map["/api"] = "api/index.md"

json.dump(dict(sorted(html_map.items())), open(HTML_MAP_PATH, "w"), indent=2)
print(f"fetched {ok}  already present {kept}  failed {fail}  | html-map entries: {len(html_map)}")
PY
