# Production release and IndexNow receipt — 29 September 2026

Content commit: `5e977bd`. Production trigger: `2bdb43c`.

The initial push was rejected by Netlify with “Unsupported repository type”: its plan did not support continuous deployment from this organization-owned private repository. The owner made the repository public. An empty commit pushed to `main` then triggered a successful publication; no manual upload or paid plan change was needed.

## Verified production

- All 65 canonical sitemap URLs returned HTTP 200 and matched the local committed HTML byte for byte. None had an X-Robots-Tag noindex header.
- All 15 newly published extensionless aliases returned HTTP 301 to their canonical .html URLs.
- Sitemap, robots.txt, public IndexNow key and the two app screenshots returned HTTP 200 and matched local files.
- The sitemap grew from 50 to 65 canonical URLs: three guide topics across five languages.
- Full timestamped observations: [production-checks.json](production-checks.json).

## IndexNow

Submitted all 65 changed canonical URLs to `https://api.indexnow.org/indexnow` after production verification, using the existing published ownership key and `scripts/indexnow.py --url ...`.

**Response: HTTP 200.** This confirms receipt, not indexing. [Full receipt and URL list](indexnow-receipt.txt).

## Google Search Console

Submit `https://macdnie.com/sitemap.xml` in Sitemaps. Prioritize URL Inspection → Test live URL → Request indexing for:

1. https://macdnie.com/instalar-dnie-mac.html
2. https://macdnie.com/dnie-safari-chrome-mac.html
3. https://macdnie.com/certificado-digital-mac.html
4. https://macdnie.com/autofirma-mac.html
5. https://macdnie.com/

The sitemap includes all language versions. See [decision.md](decision.md) for the primary sources, evidence limitations and measurement follow-up. No GSC submission was performed by the agent.
