#!/usr/bin/env python3
"""Static SEO/GEO audit of the hand-written site in this directory.

    python3 scripts/audit.py            # exits non-zero on any issue
    python3 scripts/audit.py --external # ...plus HEAD every off-site URL

Companion to check-links.py, which covers internal links, anchors and tag
balance. This one covers what a search or answer engine sees:

  * SERP title > 60 chars, meta description outside 110-160
  * duplicate titles or descriptions across pages
  * hreflang sets that are incomplete, non-reciprocal, or missing x-default
  * canonical missing, or not matching the page's own URL
  * more than one <h1>, or a heading level jump (h2 -> h4)
  * <img> with no alt or no width/height
  * invalid JSON-LD, or a WebPage/FAQPage missing a required property
  * a page in the sitemap that does not exist, or a page missing from it
  * internal links written extensionless (they 301 to the .html form)

Stdlib only, like everything else in scripts/.
"""
import collections, glob, json, os, pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://macdnie.com/"
LANGS = ["es", "en", "ca", "eu", "gl"]

TITLE_MAX = 60
DESC_MIN, DESC_MAX = 110, 160


def first(pattern, text):
    m = re.search(pattern, text, re.S)
    return m.group(1) if m else ""


def page_url(relpath):
    """Repo path -> canonical public URL. index.html is served at its directory."""
    if relpath == "index.html":
        return BASE
    if relpath.endswith("/index.html"):
        return BASE + relpath[: -len("index.html")]
    return BASE + relpath


def main():
    pages = {}
    for f in sorted(glob.glob(str(ROOT / "**/*.html"), recursive=True)):
        rel = os.path.relpath(f, ROOT)
        if rel == "404.html":
            continue  # noindex by design, no canonical or hreflang
        pages[rel] = open(f, encoding="utf-8").read()

    issues = []
    titles, descs = collections.Counter(), collections.Counter()
    alt_sets = {}

    for rel, html in pages.items():
        url = page_url(rel)

        title = first(r"<title>(.*?)</title>", html)
        desc = first(r'<meta name="description" content="(.*?)"', html)
        titles[title] += 1
        descs[desc] += 1
        if len(title) > TITLE_MAX:
            issues.append(f"title {len(title)} chars       {rel}")
        if not DESC_MIN <= len(desc) <= DESC_MAX:
            issues.append(f"description {len(desc)} chars  {rel}")

        canon = first(r'<link rel="canonical" href="(.*?)"', html)
        if not canon:
            issues.append(f"no canonical           {rel}")
        elif canon != url:
            issues.append(f"canonical != own URL   {rel}: {canon} (expected {url})")

        h1s = len(re.findall(r"<h1[\s>]", html))
        if h1s != 1:
            issues.append(f"h1 count = {h1s}          {rel}")

        levels = [int(x) for x in re.findall(r"<h([1-6])[\s>]", html)]
        for a, b in zip(levels, levels[1:]):
            if b > a + 1:
                issues.append(f"heading jump h{a}->h{b}    {rel}")
                break

        for img in re.findall(r"<img[^>]*>", html):
            if "alt=" not in img:
                issues.append(f"img without alt        {rel}")
            if "width=" not in img or "height=" not in img:
                issues.append(f"img without dimensions {rel}")

        # hreflang: every page must name all five languages plus x-default
        alts = dict((l, h) for l, h in
                    re.findall(r'<link rel="alternate" hreflang="([a-zA-Z-]+)" href="([^"]+)"', html))
        alt_sets[rel] = alts
        for l in LANGS:
            if l not in alts:
                issues.append(f"hreflang missing '{l}'   {rel}")
        if "x-default" not in alts:
            issues.append(f"no x-default           {rel}")
        if alts.get(url.rsplit("/", 1)[-1]):  # never true; keeps linters quiet
            pass
        # the page must list itself
        if url not in alts.values():
            issues.append(f"hreflang omits self    {rel}")

        # internal links must carry .html — the extensionless form 301s
        for href in set(re.findall(r'href="([^"#?:]+)"', html)):
            if href.startswith(("http", "//", "mailto:", "tel:", "/")):
                continue
            if href.endswith("/") or "." in os.path.basename(href):
                continue
            issues.append(f"extensionless link     {rel} -> {href}")

        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                graph = json.loads(blob).get("@graph", [])
            except Exception as exc:
                issues.append(f"invalid JSON-LD        {rel}: {exc}")
                continue
            for node in graph:
                t = node.get("@type")
                if t == "WebPage":
                    for req in ("url", "name", "inLanguage", "isPartOf", "publisher"):
                        if req not in node:
                            issues.append(f"WebPage missing {req}  {rel}")
                    if node.get("url") != url:
                        issues.append(f"WebPage.url != own URL {rel}: {node.get('url')}")
                if t == "FAQPage":
                    for q in node.get("mainEntity", []):
                        if not q.get("name") or not q.get("acceptedAnswer", {}).get("text"):
                            issues.append(f"incomplete FAQ entry   {rel}")

    # hreflang reciprocity across the cluster
    by_url = {page_url(r): r for r in pages}
    for rel, alts in alt_sets.items():
        for lang, href in alts.items():
            if lang == "x-default":
                continue
            other = by_url.get(href)
            if other is None:
                issues.append(f"hreflang target missing {rel} -> {href}")
                continue
            if page_url(rel) not in alt_sets[other].values():
                issues.append(f"hreflang not reciprocal {rel} <-> {other}")

    # sitemap must match the set of real pages
    smap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    listed = set(re.findall(r"<loc>(.*?)</loc>", smap))
    real = set(by_url)
    for u in sorted(listed - real):
        issues.append(f"sitemap URL not a page {u}")
    for u in sorted(real - listed):
        issues.append(f"page missing from sitemap {u}")

    issues += [f"duplicate title x{n}     {t[:50]}" for t, n in titles.items() if n > 1]
    issues += [f"duplicate description x{n} {d[:46]}" for d, n in descs.items() if n > 1]

    if "--external" in sys.argv:
        issues += check_external(pages)

    print(f"pages: {len(pages)}   sitemap URLs: {len(listed)}")
    print(f"\nissues: {len(issues)}")
    for i in issues:
        print("  -", i)
    return 1 if issues else 0


def check_external(pages):
    """HEAD every off-site URL, including ones only present in JSON-LD."""
    import concurrent.futures, urllib.error, urllib.request

    def walk(node):
        if isinstance(node, str):
            if node.startswith("http"):
                yield node
        elif isinstance(node, dict):
            for v in node.values():
                yield from walk(v)
        elif isinstance(node, list):
            for v in node:
                yield from walk(v)

    urls = set()
    for html in pages.values():
        urls |= set(re.findall(r'href="(https?://[^"]+)"', html))
        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                urls |= set(walk(json.loads(blob)))
            except Exception:
                pass
    urls = sorted(u for u in urls
                  if "macdnie.com" not in u and not u.startswith("https://schema.org"))

    def head(url):
        req = urllib.request.Request(url, method="HEAD", headers={
            "User-Agent": "Mozilla/5.0 (compatible; macdnie-audit/1.0)"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return url, r.status
        except urllib.error.HTTPError as e:
            if e.code in (403, 405):  # HEAD-hostile host, not a dead link
                try:
                    with urllib.request.urlopen(urllib.request.Request(
                            url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r:
                        return url, r.status
                except Exception as exc:
                    return url, f"{e.code} then {exc}"
            return url, e.code
        except Exception as exc:
            return url, str(exc)

    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for url, status in pool.map(head, urls):
            if status != 200:
                bad.append(f"external {status}  {url}")
    print(f"external URLs checked: {len(urls)}")
    return bad


if __name__ == "__main__":
    sys.exit(main())
