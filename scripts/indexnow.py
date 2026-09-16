#!/usr/bin/env python3
"""Tell IndexNow engines (Bing, Yandex, Seznam, Naver...) which pages changed.

    python3 scripts/indexnow.py --dry-run               # list, send nothing
    python3 scripts/indexnow.py --since 2026-09-16      # lastmod on/after a date
    python3 scripts/indexnow.py --url https://macdnie.com/autofirma-mac.html

Run it only after the push to main has deployed: the engines fetch the pages
(and the key file) straight away. Without --url, the URLs are the sitemap
<loc> entries whose <lastmod> is on or after --since (default: today). With
--url (repeatable), exactly those URLs are sent, plus the sitemap selection
if --since is also given.

The key is public by design: IndexNow proves ownership by fetching
https://macdnie.com/<key>.txt, which is committed at the site root. The
script refuses to run if that file no longer holds the key.

Stdlib only, like everything else in scripts/. Exit 0 when the endpoint
answers 200 or 202, non-zero otherwise (the response body is printed).
"""
import argparse, datetime, json, pathlib, sys, urllib.error, urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOST = "macdnie.com"
BASE = f"https://{HOST}/"
KEY = "2bbbd93645ed5b330b2e41c2fd005d0b"
KEY_LOCATION = f"{BASE}{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def iso_date(value):
    try:
        return datetime.date.fromisoformat(value).isoformat()
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a YYYY-MM-DD date: {value!r}")


def changed_since(since):
    """Sitemap <loc> values whose <lastmod> (date part) is >= since, in order."""
    urls = []
    for entry in ET.parse(ROOT / "sitemap.xml").getroot().iter(SITEMAP_NS + "url"):
        loc = entry.findtext(SITEMAP_NS + "loc", "").strip()
        lastmod = entry.findtext(SITEMAP_NS + "lastmod", "").strip()[:10]
        if loc and lastmod and lastmod >= since:
            urls.append(loc)
    return urls


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--since", type=iso_date,
                    help="select sitemap URLs with lastmod on or after this date (default: today)")
    ap.add_argument("--url", action="append", default=[],
                    help="a URL to submit; repeat for several")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the payload and send nothing")
    args = ap.parse_args()

    key_file = ROOT / f"{KEY}.txt"
    if not key_file.is_file() or key_file.read_text(encoding="utf-8").strip() != KEY:
        print(f"key file {key_file.name} is missing or does not contain the key", file=sys.stderr)
        return 2

    since = args.since or (None if args.url else datetime.date.today().isoformat())
    urls = changed_since(since) if since else []
    for u in args.url:
        if not u.startswith(BASE):
            print(f"not a {HOST} URL: {u}", file=sys.stderr)
            return 2
        if u not in urls:
            urls.append(u)

    if not urls:
        print(f"nothing to submit: no sitemap URL has lastmod >= {since}", file=sys.stderr)
        return 1

    payload = {"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION, "urlList": urls}
    label = f"lastmod >= {since}" if since else "--url only"
    print(f"{len(urls)} URL(s), {label}:")
    for u in urls:
        print("  ", u)

    if args.dry_run:
        print(f"\ndry run: would POST to {ENDPOINT}")
        print(json.dumps(payload, indent=2))
        return 0

    req = urllib.request.Request(
        ENDPOINT, data=json.dumps(payload).encode("utf-8"), method="POST",
        headers={"Content-Type": "application/json; charset=utf-8",
                 "User-Agent": "macdnie-indexnow/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            status, body = r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read().decode("utf-8", "replace")
    except urllib.error.URLError as e:
        print(f"\nrequest failed: {e.reason}", file=sys.stderr)
        return 1

    if status in (200, 202):
        print(f"\nIndexNow answered {status}"
              + (" (accepted; key validation pending)" if status == 202 else ""))
        return 0
    print(f"\nIndexNow answered {status}:\n{body or '(empty body)'}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
