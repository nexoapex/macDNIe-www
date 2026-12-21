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

and the rules that keep the five languages and their metadata in step:

  * dates: the sitemap <lastmod> of a page, its WebPage/AboutPage dateModified
    and its visible date are one date. Every <p class="updated"> (guides,
    about pages, and the legal pages' «Última actualización» line, which uses
    the same class) must wrap that date in <time datetime="YYYY-MM-DD">, and
    the text inside <time> must name the same day, month and year in the
    page's language. Index pages have no visible date, so only lastmod applies.
  * WebSite node: exactly one per page, the page language's own —
    @id <home>#website and url <home>, where <home> is https://macdnie.com/
    for Spanish and https://macdnie.com/en/ (ca/, eu/, gl/) for the others —
    and every WebPage/AboutPage isPartOf.@id points at it.
  * _redirects: every non-index page has its "/<path>  /<path>.html  301!"
    line, so the extensionless twin never serves a duplicate 200.
  * FAQPage parity: when a page has both visible <details> FAQ entries and a
    FAQPage node, the question names equal the <summary> texts, in order
    (tags stripped, entities decoded, whitespace collapsed).
  * repository-only files: the repository root is what the host publishes, so
    every root entry that is not site content (README.md, AGENTS.md, docs/,
    scripts/...) must have its "/<name>  /404.html  404!" line in _redirects
    ("/<name>/*" for a folder) and an "X-Robots-Tag: noindex" block in
    _headers. A new root file fails here until it is either hidden that way or
    added to the site-content lists below.
  * llms.txt and llms-full.txt: every sitemap URL appears in both, and every
    page URL either file gives is a real page.

Stdlib only, like everything else in scripts/.
"""
import collections, glob, json, os, pathlib, re, subprocess, sys, urllib.parse
import xml.etree.ElementTree as ET
from html import unescape

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://macdnie.com/"
LANGS = ["es", "en", "ca", "eu", "gl"]

TITLE_MAX = 60
DESC_MIN, DESC_MAX = 110, 160

SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

# What the repository root holds that IS the site. Root *.html pages and the
# IndexNow key file (<32 hex>.txt) count as well. Anything else is
# repository-only and must be hidden from the published site.
SITE_DIRS = {".well-known", "assets", "movil"} | {l for l in LANGS if l != "es"}
SITE_FILES = {"app-ads.txt", "favicon.ico", "license.xml", "llms-full.txt", "llms.txt", "og.png",
              "robots.txt", "site.webmanifest", "sitemap.xml"}
# Read by the host and never served (each returned 404 on the live site).
HOST_FILES = {"_headers", "_redirects", "netlify.toml"}

# Month names as they appear in each language's visible dates. Stems, so the
# Basque genitive («irailaren») and the Catalan elision («d'agost») match.
MONTHS = {
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
    "en": "January February March April May June July August September October November December",
    "ca": "gener febrer març abril maig juny juliol agost setembre octubre novembre desembre",
    "eu": "urtarril otsail martxo apiril maiatz ekain uztail abuztu irail urri azaro abendu",
    "gl": "xaneiro febreiro marzo abril maio xuño xullo agosto setembro outubro novembro decembro",
}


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


def page_lang(relpath):
    """es lives at the root; the other four languages in their own folder."""
    head = relpath.split("/", 1)[0]
    return head if "/" in relpath and head in LANGS else "es"


def lang_home(lang):
    return BASE if lang == "es" else f"{BASE}{lang}/"


def plain(fragment):
    """Visible text of an HTML fragment: tags stripped, entities decoded."""
    text = unescape(re.sub(r"<[^>]+>", "", fragment)).replace("\xa0", " ")
    return re.sub(r"\s+", " ", text).strip()


def date_text_matches(text, iso, lang):
    """Does the visible date name the same day, month and year as iso?"""
    year, month, day = iso.split("-")
    return (re.search(rf"(?<!\d){int(day)}(?!\d)", text) is not None
            and re.search(rf"(?<!\d){year}(?!\d)", text) is not None
            and MONTHS[lang].split()[int(month) - 1].lower() in text.lower())


def root_entries():
    """Names in the repository root that a deploy would publish.

    Tracked and not-yet-ignored files when this is a git checkout, the plain
    directory listing otherwise. Dot-entries are left out: the host does not
    deploy them, with the one exception of .well-known, which is site content.
    """
    try:
        listed = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True, check=True).stdout.decode("utf-8")
        names = {path.split("/", 1)[0] for path in listed.split("\0") if path}
        names = {n for n in names if (ROOT / n).exists()}
    except (OSError, subprocess.CalledProcessError):
        names = set(os.listdir(ROOT))
    return sorted(n for n in names if not n.startswith(".") or n == ".well-known")


def is_site_content(name):
    if (ROOT / name).is_dir():
        return name in SITE_DIRS
    return (name in SITE_FILES or name in HOST_FILES or name.endswith(".html")
            or re.fullmatch(r"[0-9a-f]{32}\.txt", name) is not None)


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

    # Keep robots.txt compatible with standard crawlers. Licensing discovery is
    # provided by HTML/HTTP Link metadata; a License directive is not standard.
    for number, line in enumerate((ROOT / "robots.txt").read_text().splitlines(), 1):
        line = line.split("#", 1)[0].strip()
        if line and line.split(":", 1)[0].lower() not in (
                "user-agent", "allow", "disallow", "sitemap"):
            issues.append(f"unsupported robots directive at line {number}: {line}")

    # sitemap.xml -> {loc: lastmod}; a <url> with no <lastmod> maps to ""
    lastmods = {}
    for entry in ET.parse(ROOT / "sitemap.xml").getroot().iter(SITEMAP_NS + "url"):
        lastmods[entry.findtext(SITEMAP_NS + "loc", "").strip()] = \
            entry.findtext(SITEMAP_NS + "lastmod", "").strip()

    # _redirects -> {(from, to, status)}, comments and blank lines skipped
    redirects = set()
    for line in (ROOT / "_redirects").read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 3 and not parts[0].startswith("#"):
            redirects.add(tuple(parts))

    # _headers -> {path: {header name, lower-cased: value}}
    header_rules, block = {}, None
    for line in (ROOT / "_headers").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] not in " \t":
            block = header_rules.setdefault(line.strip(), {})
        elif block is not None and ":" in line:
            name, value = line.split(":", 1)
            block[name.strip().lower()] = value.strip()

    # The root is the publish directory: a root entry that is not site content
    # needs its forced 404 and, behind it, a noindex header.
    for name in root_entries():
        if is_site_content(name):
            continue
        is_dir = (ROOT / name).is_dir()
        source = f"/{name}/*" if is_dir else f"/{name}"
        if (source, "/404.html", "404!") not in redirects:
            issues.append(f"repository-only {'folder' if is_dir else 'file'} is published: {name}: "
                          f"_redirects lacks \"{source}  /404.html  404!\" "
                          f"(or add it to the site-content lists in scripts/audit.py)")
        covered = [path for path in ((source,) if is_dir else (source, source + "*"))
                   if "noindex" in header_rules.get(path, {}).get("x-robots-tag", "")]
        if not covered:
            issues.append(f"repository-only {'folder' if is_dir else 'file'} has no noindex header: {name}: "
                          f"_headers lacks \"{source if is_dir else source + '*'}\" with X-Robots-Tag: noindex")

    for rel, html in pages.items():
        url = page_url(rel)
        lang = page_lang(rel)
        home = lang_home(lang)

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
        heading = first(r"<h1(?:\s[^>]*)?>(.*?)</h1>", html)
        if heading and plain(heading).casefold() == plain(title).casefold():
            issues.append(f"h1 duplicates title    {rel}")

        for asset in re.findall(r'(?:href|src)="([^"]+\.(?:css|js))"', html):
            if not asset.startswith(("https://", "http://", "//")) and ".min." not in asset:
                issues.append(f"unminified asset       {rel}: {asset}")

        if os.path.basename(rel) == "autofirma-mac.html":
            main = first(r"<main\b[^>]*>(.*?)</main>", html)
            for para in re.findall(r"<p\b[^>]*>(.*?)</p>", main, re.S):
                words = len(plain(para).split())
                if words >= 100:
                    issues.append(f"long paragraph ({words} words) {rel}: {plain(para)[:60]}")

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
        # The Android source directory has no translated counterparts.
        expected_langs = ["es"] if rel == "movil/fuentes.html" else LANGS
        for l in expected_langs:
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

        # extensionless twin must 301 to the .html form
        if os.path.basename(rel) != "index.html":
            alias = ("/" + rel[: -len(".html")], "/" + rel, "301!")
            if alias not in redirects:
                issues.append(f"no 301! alias          {rel}: _redirects lacks "
                              f"\"{alias[0]}  {alias[1]}  301!\"")

        nodes = []
        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                graph = json.loads(blob).get("@graph", [])
            except Exception as exc:
                issues.append(f"invalid JSON-LD        {rel}: {exc}")
                continue
            nodes += graph
            for node in graph:
                t = node.get("@type")
                if t == "SoftwareApplication" and not (node.get("review") or node.get("aggregateRating")):
                    issues.append(f"SoftwareApplication needs a genuine visible review/rating for rich results: {rel}")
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

        # WebSite: exactly one, scoped to the page's language home
        sites = [n for n in nodes if n.get("@type") == "WebSite"]
        site_id = home + "#website"
        if len(sites) != 1:
            issues.append(f"WebSite nodes = {len(sites)}       {rel}: expected 1, "
                          f"@id {site_id} and url {home}")
        for site in sites:
            if site.get("@id") != site_id:
                issues.append(f"WebSite.@id wrong      {rel}: {site.get('@id')} (expected {site_id})")
            if site.get("url") != home:
                issues.append(f"WebSite.url wrong      {rel}: {site.get('url')} (expected {home})")

        # dates: lastmod == dateModified == the visible <time datetime>
        webpages = [n for n in nodes if n.get("@type") in ("WebPage", "AboutPage")]
        modified = None
        for node in webpages:
            t = node["@type"]
            part_of = node.get("isPartOf")
            if isinstance(part_of, dict):
                part_of = part_of.get("@id")
            if part_of != site_id:
                issues.append(f"{t}.isPartOf wrong {rel}: {part_of} (expected {site_id})")
            modified = node.get("dateModified")
            if not modified:
                issues.append(f"{t} missing dateModified {rel}")
            elif url in lastmods and lastmods[url] != modified:
                issues.append(f"lastmod != dateModified {rel}: sitemap {lastmods[url] or '(none)'}, "
                              f"{t}.dateModified {modified}")

        for para in re.findall(r'<p class="[^"]*\bupdated\b[^"]*">(.*?)</p>', html, re.S):
            times = re.findall(r'<time datetime="([^"]*)">(.*?)</time>', para, re.S)
            if not times:
                issues.append(f"no <time> in .updated  {rel}: \"{plain(para)[:60]}\" "
                              f"(dateModified {modified or '(none)'})")
                continue
            for iso, shown in times:
                if modified and iso != modified:
                    issues.append(f"<time> != dateModified {rel}: <time datetime> {iso}, "
                                  f"dateModified {modified}")
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", iso):
                    issues.append(f"bad <time datetime>    {rel}: \"{iso}\" (expected YYYY-MM-DD)")
                elif not date_text_matches(plain(shown), iso, lang):
                    issues.append(f"updated text != datetime {rel}: \"{plain(shown)}\" "
                                  f"does not name {iso} in '{lang}'")

        # FAQPage question names must be the visible <summary> texts, in order
        visible = [plain(s) for s in re.findall(
            r'<details(?:\s+class="[^"]*\bfaq\b[^"]*")?>\s*<summary>(.*?)</summary>', html, re.S)]
        for faq in (n for n in nodes if n.get("@type") == "FAQPage"):
            if not visible:
                break
            names = [plain(q.get("name", "")) for q in faq.get("mainEntity", [])]
            if len(names) != len(visible):
                issues.append(f"FAQ count differs      {rel}: {len(visible)} visible <summary>, "
                              f"{len(names)} FAQPage questions")
            for i, (shown, name) in enumerate(zip(visible, names), 1):
                if shown != name:
                    issues.append(f"FAQ question differs   {rel} #{i}: <summary> \"{shown}\" "
                                  f"!= FAQPage \"{name}\"")
                    if len(names) != len(visible):
                        break  # an entry added or dropped shifts every later pair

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
    listed = set(lastmods)
    real = set(by_url)
    for u in sorted(listed - real):
        issues.append(f"sitemap URL not a page {u}")
    for u in sorted(real - listed):
        issues.append(f"page missing from sitemap {u}")

    # llms.txt and llms-full.txt cover the same pages as the sitemap
    for name in ("llms.txt", "llms-full.txt"):
        text = (ROOT / name).read_text(encoding="utf-8")
        mentioned = {u.split("#", 1)[0].rstrip(".,;:") for u in
                     re.findall(r"https://macdnie\.com/[^\s)\"'<>·]*", text)}
        for u in sorted(listed - mentioned):
            issues.append(f"{name} omits a sitemap URL {u}")
        for u in sorted(mentioned - real):
            if u.endswith((".html", "/")):
                issues.append(f"{name} links to a page that does not exist {u}")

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
        # attribute values are HTML-escaped (&amp;); request what a browser would
        urls |= {unescape(u) for u in re.findall(r'href="(https?://[^"]+)"', html)}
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
