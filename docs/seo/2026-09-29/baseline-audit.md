# macDNIe SEO/GEO baseline audit — 2026-09-29

## Measured baseline

- Local `python3 scripts/audit.py`: 60 pages / 60 sitemap URLs / 0 issues.
- Local `python3 scripts/check-links.py`: 61 pages checked; internal links, anchors and tag structure OK.
- Local `python3 scripts/a11y.py`: all 16 representative paths pass at 390 px. Required temporary localhost server was permitted after sandbox prevented binding. This is structural accessibility, not a comprehensive WCAG audit or Core Web Vitals measurement.
- Direct live HTTP (urllib with authorized network access): home, robots.txt, sitemap.xml, llms.txt and public IndexNow key are HTTP 200. Random missing URL correctly HTTP 404. No X-Robots-Tag block on sampled pages.
- Live `/instalar-dnie-mac.html` and `/dnie-safari-chrome-mac.html` return HTTP 404. Live sitemap has 50 URLs versus 60 local URLs, missing both pillars in all five languages. Live lastmod dates are August 21 and September 4. Local September 16 improvements are not deployed.
- Sampled `/autofirma-mac`, `/index.html`, `/en/index.html`, HTTP apex and HTTPS www resolve to canonical URLs. urllib followed redirects; intermediate statuses/hop counts were not measured in this run.
- Requests identifying as OAI-SearchBot, GPTBot, PerplexityBot, ClaudeBot and Googlebot all receive HTTP 200 / identical 36,958-byte home response. This checks UA treatment from our network only; it does not prove actual vendor IP access or indexing.

## Prioritized changes

1. Publish existing local fixes and the ten currently missing pillar URLs. This produces the largest verified immediate improvement with little new writing: installation, browser identity integration, corrected Firefox module path, date consistency, contextual links and synchronized language mirrors are already authored.
2. Correct one remaining factual error in all five home pages (visible FAQ plus JSON-LD): MiDNI is described as an example of an app reading the NFC chip. Official MiDNI documentation describes online card-reader/PAD registration and QR presentation/verification. Delete the unsupported MiDNI parenthetical; keep the accurate DNIe 3.0/4.0 NFC fact. Source: https://www.midni.gob.es/ and https://www.interior.gob.es/opencms/es/detalle/articulo/Hoy-se-cumple-un-ano-desde-la-entrada-en-vigor-del-RD-255-2025-por-el-que-se-regula-el-Documento-Nacional-de-Identidad-en-su-version-fisica-y-digital/ .
3. Expand into certificate installation only with a clear software-certificate versus DNIe distinction. Existing README's prior autocomplete research identifies this as the biggest uncovered proxy-demand cluster, but no monthly search volume is available. The app does not import FNMT software certificates; the article must teach the actual free OS/browser procedure and link relevant DNIe alternatives without implying app support.
4. Maintain current server-rendered HTML, primary-source inline citations, answer-first passages, author identity, visible modification dates, canonical/hreflang parity, and sitemap discovery. These already exist locally; no need for a large technical rewrite or special AI-only markup.

## Current factual spot checks

- Apple App Store still shows 1.0.1, macOS 13+, annual 9.99 EUR and lifetime 44.99 EUR. Description still says Apple Silicon and Safari/Chrome/Edge; English language metadata remains inconsistent with the described es/ca/eu/gl app. Existing README explicitly records these caveats; keep website compatibility at macOS 13+ and don't claim Intel verified. Source: https://apps.apple.com/es/app/dnie-firma-y-autenticaci%C3%B3n/id6790735098?mt=12 .
- Apple's current security releases page confirms macOS Golden Gate 27 released September 14, 2026, for Apple silicon Macs including MacBook Neo. Existing install-guide platform facts are supported: https://support.apple.com/es-es/100100 .
- AutoFirma issues #548 and #551 still show open and describe the cited symptoms on Tahoe 26.5.2 and 26.5 respectively. They are individual reports, not evidence that every Mac is affected. Sources: https://github.com/ctt-gob-es/clienteafirma/issues/548 and https://github.com/ctt-gob-es/clienteafirma/issues/551 .
- Apple developer macOS 27 release notes page resolves and exposes its title, but detailed Rosetta paragraph was not recoverable through web text tools during this pass. Existing README records prior verification; avoid claiming newly reverified Rosetta detail.

## Limits

No fabricated SEO score, traffic forecast, search volume, Core Web Vitals, ranking measurement, or AI citation rate. No GSC/analytics access in this audit. External-link sweep not run here; parent can run repo's required `audit.py --external` after final edits. No website files edited by this audit agent.
