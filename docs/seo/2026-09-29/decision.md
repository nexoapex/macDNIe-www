# macdnie.com: Spain SEO, GEO and AI Overviews — 29 September 2026

## Decision

Publish the two already-written DNIe installation/browser guides and their five-language mirrors, together with the pending factual/metadata fixes. Add one certificate-installation guide in the same five languages. This reuses the existing static site and avoids a new CMS or a batch of overlapping keyword pages.

**No monthly search volume, keyword difficulty, traffic forecast or AI citation rate was measured.** “High volume” cannot be verified from the tools available in this session. Selection uses observed Spanish autocomplete signals, actual coverage gaps, product fit and marginal implementation effort. Autocomplete presence and suggestion counts are not volume rankings.

## Evidence and priority

[Raw Google autocomplete responses](google-autocomplete-es.json) preserve every request URL and returned suggestion. Collected on 2026-09-29, `hl=es`, `gl=es`, `client=firefox`: 18 manually selected seeds, 122 suggestions, 116 distinct strings. Each seed received one request. This is a small, non-random sample; suggestions can vary by location and time. The ten-result cap prevents comparing cluster popularity from counts. No paid keyword dataset or GSC account was available.

| Priority / decision | Observed examples, verbatim | Product fit and effort |
|---|---|---|
| 1. Publish installation pillar | `instalar dnie en mac firefox`, `instalar dnie en mac tahoe`, `instalar dnie chrome mac` | Direct DNIe intent; five pages already authored but absent from production. Lowest marginal writing effort. |
| 2. Publish browser guide | `dnie mac chrome`, `dnie mac safari` | Direct browser-integration intent; five pages already authored. |
| 3. Add one certificate guide | `certificado digital mac donde esta`, `certificado digital mac no funciona`, `instalar certificado digital mac safari`, `instalar certificado digital mac firefox` | Adjacent audience, weaker app fit. Give the free OS/browser instructions and explicitly state that macDNIe does not manage software certificates. One substantial guide instead of separate pages per browser. |
| 4. Bridge to the DNIe within that guide | `obtener certificado digital con dnie mac` | Direct card-related question. Link the FNMT's complete process and distinguish issuing another certificate from exporting the card's key. No claim that the complete workflow has been tested with DNIe Pro. |
| Maintain existing guides | `autofirma mac no funciona`, `firmar pdf mac con certificado digital`, `firmar pdf dni electronico mac` | Already covered. Improve contextual links rather than create competing pages. |
| Defer separate export / iPhone guide | `exportar certificado digital mac a iphone`, `exportar certificado digital mac a windows` | Observed demand proxy but lower app fit and a separate user journey. A short backup section is enough for this release. |

## Search landscape checked

Web searches are indicative discovery results, **not a geolocated Spanish rank tracker**. They surfaced official manuals, independent tutorials and competing products:

- [Police's installation manual](https://www.dnie.es/PDFs/manuales_instalacion_unix/Manual_de_Instalacion_de_MulticardPKCS11_DNIE.pdf): official reference for the card route.
- [2021 installation gist](https://gist.github.com/bomberstudios/7f212aed642db91b432f24a4feacbf71): a long-running community result.
- [Ramón Alonso installation guide](https://ramonalonso.com/como-instalar-el-dnie-en-tu-mac/): an existing independent tutorial.
- [CQe / McDNIe comparison](https://www.cqesolutions.com/blog/configuracion-dnie-mac): a competing product already explains official versus app routes.
- [TaxDown certificate installation](https://taxdown.es/certificado-digital/como-instalar-certificado-digital-mac): commercial coverage of the broader certificate query.
- [FirmaLocal certificate import](https://firmalocal.es/ayuda/importar-certificado-digital/): adjacent signing-product coverage.

This is not an empty or proven low-competition niche. The practical opportunity is publishing missing pages and explaining the often-confused boundary between card identities, software certificates, browser identification and AutoFirma signing.

## Primary sources behind new content

- [AEAT: import into Safari](https://sede.agenciatributaria.gob.es/Sede/ayuda/consultas-informaticas/firma-digital-sistema-clave-pin-tecnica/importar-copia-valida-certificado-electronico/macintosh-importar-copia-certificado-safari.html), [Chrome](https://sede.agenciatributaria.gob.es/Sede/ayuda/consultas-informaticas/firma-digital-sistema-clave-pin-tecnica/importar-copia-valida-certificado-electronico/macintosh-importar-copia-certificado-google-chrome.html), [Firefox](https://sede.agenciatributaria.gob.es/Sede/ayuda/consultas-informaticas/firma-digital-sistema-clave-pin-tecnica/importar-copia-valida-certificado-electronico/macintosh-importar-copia-certificado-mozilla-firefox.html).
- [Apple: Keychain Access import/export and opening with Spotlight](https://support.apple.com/es-es/guide/keychain-access/kyca35961/mac).
- [FNMT: certificate with DNIe](https://www.sede.fnmt.gob.es/es/certificados/persona-fisica/obtener-certificado-con-dnie), [prerequisites](https://www.sede.fnmt.gob.es/certificados/persona-fisica/obtener-certificado-con-dnie/configuracion-previa), [request password](https://www.sede.fnmt.gob.es/certificados/persona-fisica/obtener-certificado-con-dnie/solicitar-certificado), [same computer/browser/user requirement](https://www.sede.fnmt.gob.es/certificados/persona-fisica/obtener-certificado-con-dnie/descargar-certificado).
- [AEAT: backup on Mac](https://sede.agenciatributaria.gob.es/Sede/ayuda/consultas-informaticas/firma-digital-sistema-clave-pin-tecnica/realizar-copia-seguridad-certificado-electronico/macintosh-copia-certificado-safari.html).

## Technical and AI-search work

The [baseline audit](baseline-audit.md) records 50 live sitemap URLs versus 60 local URLs before this release. Both new local pillars returned 404 on production. Local canonical, hreflang, schema, links and dates already passed the repository checks. Publishing those corrections is the major technical improvement.

The release adds five certificate URLs with self-canonicals, reciprocal five-language hreflang, x-default to Spanish, localized navigation, contextual links, dated visible source-based content, publisher attribution, WebPage/Breadcrumb metadata and permanent redirects from extensionless aliases. The sitemap grows from 50 live URLs to 65. New pages use existing CSS and static HTML; they require no JavaScript to read.

Remove the unsupported homepage assertion that MiDNI uses NFC, in visible FAQs and JSON-LD in all languages. [Official MiDNI](https://www.midni.gob.es/) and [Interior's explanation](https://www.interior.gob.es/opencms/es/detalle/articulo/Hoy-se-cumple-un-ano-desde-la-entrada-en-vigor-del-RD-255-2025-por-el-que-se-regula-el-Documento-Nacional-de-Identidad-en-su-version-fisica-y-digital/) describe QR identity verification. Preserve the separate DNIe 3.0/4.0 NFC capability.

[Google's AI-search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) supports useful source-grounded content, crawlability and conventional SEO. No special AI schema or llms.txt file is required for Google. Existing llms files are maintained for consistency, with no claimed ranking benefit. OAI-SearchBot and PerplexityBot are explicitly allowed; Claude-SearchBot and Googlebot are allowed by the wildcard rule. Training permissions are separate from search visibility. HTTP user-agent checks are not proof of vendor-IP access, actual indexing or citations.

No aggregate SEO score or Core Web Vitals score is assigned: those would hide unmeasured areas. No backlink campaign, invented author credentials, testimonials, manufactured statistics or guaranteed rankings are included.

## Search Console handoff

1. In the `macdnie.com` property, submit `https://macdnie.com/sitemap.xml` in **Sitemaps** (65 canonical URLs after deployment).
2. Use **URL Inspection → Test live URL → Request indexing** for these Spanish priority pages:
   - `https://macdnie.com/instalar-dnie-mac.html`
   - `https://macdnie.com/dnie-safari-chrome-mac.html`
   - `https://macdnie.com/certificado-digital-mac.html`
   - `https://macdnie.com/autofirma-mac.html`
   - `https://macdnie.com/`
3. The sitemap covers the language mirrors; request them individually only if a later inspection shows a discovery problem. [Google's instructions](https://support.google.com/webmasters/answer/10351509?hl=en).
4. Check that Search generative AI inclusion is enabled in Search Console, as described in [Google's current guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). Review the Generative AI performance report if available for the property. Inclusion does not guarantee appearance.
5. Record a baseline and review after 28 days: Search results, country Spain, new/updated landing pages, impressions, clicks and queries. Check Page indexing and Google's selected canonicals. Without this baseline, traffic uplift cannot be attributed to the release. Maintain rather than multiply pages until real GSC queries justify expansion.

IndexNow is a separate post-deployment submission. A successful HTTP response confirms receipt, not indexing. Its result and production checks are recorded in `deployment.md` once completed.
