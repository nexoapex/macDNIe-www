# macdnie.com — marketing website

Static, hand-written HTML + shared CSS/JS. **No runtime dependencies**
(no CDNs or web fonts). A Python standard-library build copies public files
into `.publish/` for deployment. The one deliberate third-party
exception is Google Analytics, loaded only after explicit cookie-banner
consent — see `privacidad.html` §6 and `assets/consent.js`.

Pages load the committed `assets/*.min.css` and `assets/*.min.js` files. Edit
the readable `site.css`, `site.js` and `consent.js` sources, then regenerate
their minified counterparts before committing:

```sh
npm exec --yes --package=esbuild@0.25.12 -- esbuild assets/site.css assets/site.js assets/consent.js --minify --outdir=assets --out-extension:.css=.min.css --out-extension:.js=.min.js
```

This pinned tool is only needed when editing assets. Netlify runs a standard-library Python copy step and publishes `.publish/`.

## Deploy

Run `python3 scripts/build-site.py` and upload the contents of `.publish/` to a static host — GitHub
Pages, Cloudflare Pages, Netlify, an S3 bucket + CloudFront, or a plain nginx
`root`. There is nothing to compile. Older docs, such as `docs/app-store.md` in
`macDNIe-app` and the `check-links.py` docstring, still call this directory
`www/`.

- **Host**: live on Netlify, deployed on push to `main`. `_headers` and
  `_redirects` are in Netlify/Cloudflare Pages format.
- **404**: configure the host to serve `404.html` for missing paths (GitHub
  Pages and Netlify pick it up automatically). It uses root-absolute URLs, so
  it works from any depth.
- Preview over HTTP (`python3 -m http.server`); root-absolute navigation links
  expect the site to be served at the domain root.

## File map

```
macDNIe-www/
├── index.html                  Spanish home (hero, journeys, two app captures, privacy
│                               pledge, pricing, FAQ, download)
├── instalar-dnie-mac.html      pillar: installing the DNIe on a Mac — the DNIe itself is
│                               not installed; the official PKCS#11 route (Firefox only)
│                               vs the app, per browser, AutoFirma, Tahoe/macOS 27, and a
│                               "no funciona" section that routes to the other guides
├── dnie-safari-chrome-mac.html why Safari, Chrome and Edge don't see the DNIe (it is not a
│                               PIV card), DNIe Pro step by step, authentication vs signing
│                               certificate, the Agencia Tributaria's Mac error pages
├── dnie-firefox-mac.html       the PKCS#11 module for Firefox, and the four causes of
│                               "No es posible añadir el módulo"
├── autofirma-mac.html          AutoFirma on a Mac: the common failures (SAF_19 at #saf19,
│                               the Chrome/Edge 147 prompt), and how the app fits beside it
├── firmar-pdf-dnie-mac.html    signing a PDF with the DNIe: why Preview's signature
│                               is not one, PAdES/CAdES/XAdES, the three routes, VALIDe
├── exportar-certificado-digital-mac.html
│                               exporting an FNMT software identity from Keychain
│                               Access as a password-protected .p12 backup
├── lector-dnie-mac.html        which USB card readers work on a Mac, how to check one, and
│                               how to check the DNIe itself (#comprobar-dnie)
├── pin-bloqueado.html          forgotten or blocked PIN, the PAD, expired and revoked
│                               certificates
├── glosario.html               DNIe and e-signature glossary (DefinedTermSet)
├── quienes-somos.html          who is behind it: NEXO APEX S.L., David Pelayo, principles
├── privacidad.html             Spanish privacy policy (real, complete)
├── condiciones.html            Spanish terms of use
├── 404.html                    not-found page (bilingual, root-absolute links, noindex)
├── app-dnie-movil.html         landing page of the phone app «DNIe NFC: firma y trámites»:
│                               what it does, reading the DNIe by NFC (CAN, antenna, PIN),
│                               signing, sede login, plans, requirements, privacy, FAQ;
│                               store buttons (plain links, no badge artwork)
├── movil/                      the phone app «DNIe NFC: firma y trámites» (iPhone and
│   ├── index.html              Android): help/support page, served at /movil/ (the
│   ├── privacidad.html         stores' support URL), its privacy policy and its terms
│   └── condiciones.html        and subscriptions; mirrored in en/mobile/, ca/mobil/,
│                               eu/mugikorra/, gl/mobil/ (slugs below)
├── en/  ca/  eu/  gl/          the four mirrors, one file per Spanish page (slugs below)
├── assets/
│   ├── site.css                the single shared stylesheet (light + dark via tokens)
│   ├── site.js                 hero transcript reveal (reduced-motion aware)
│   ├── consent.js              cookie banner; loads Google Analytics only after consent
│   ├── captura-firmar.webp     real app capture: signing options (home #funciones)
│   ├── captura-sedes.webp      real app capture: the sede launcher (home #funciones)
│   ├── movil-<lang>-{home,sign,browser}.webp
│   │                           phone-app captures (Android, demo card), 540×960, one set
│   │                           per language, from macDNIe-app/mobile/android/screenshots
│   ├── app-dnie-nfc-256.webp, app-dnie-nfc-512.png
│   │                           phone-app icon (macDNIe-app/brand/app-icon-nfc-1024.png):
│   │                           landing-page image and its og:image
│   ├── favicon.svg             the brand mark (copy of macDNIe-app's app/src/logo.svg)
│   ├── icon-*.png, apple-touch-icon.png
│   └── og-source.svg           source for og.png — regenerate with:
│                                 rsvg-convert -w 1200 -h 630 assets/og-source.svg -o og.png
├── og.png                      1200×630 Open Graph card (generated from og-source.svg)
├── favicon.ico, site.webmanifest
├── .well-known/security.txt
├── llms.txt, llms-full.txt     the site for answer engines, in English; keep them in step
├── _headers                    security + caching headers, CSP, the RSL Link header
├── _redirects                  301s: renamed URLs, /index.html, and the extensionless
│                               twin of every page
├── netlify.toml                one setting: pretty_urls off (see the comment inside)
├── robots.txt
├── license.xml                 RSL 1.0 licence (AI use permitted, attribution required)
├── 2bbbd93645ed5b330b2e41c2fd005d0b.txt   IndexNow key file (public by design)
├── sitemap.xml                 90 URLs, each with es/en/ca/eu/gl + x-default alternates
└── scripts/
    ├── check-links.py          internal link + anchor + tag-structure checker (stdlib only)
    ├── audit.py                SEO/GEO audit: titles, descriptions (and duplicates),
    │                           canonicals, the full hreflang set + reciprocity, headings,
    │                           image alt and width/height, JSON-LD required
    │                           properties, sitemap-to-page correspondence both ways,
    │                           extensionless internal links; lastmod = dateModified =
    │                           visible <time>, the per-language WebSite node, a 301! line
    │                           per page in _redirects, FAQPage names = <summary> texts.
    │                           --external HEADs off-site URLs. Stdlib only; exits
    │                           non-zero on any issue.
    ├── indexnow.py             submits changed sitemap URLs to IndexNow (--since, --url,
    │                           --dry-run). Stdlib only; run it after a deploy.
    └── a11y.py                 structural a11y in real Chromium at 390px: lang, landmarks,
                                skip link, h1, overflow, table headers, form labels,
                                WCAG 2.2 target size, contrast. Needs Playwright.
```

Each page exists five times. The slugs (all `.html`):

| Page | es (root) | `en/` | `ca/` | `eu/` | `gl/` |
|---|---|---|---|---|---|
| Home | `index` | `index` | `index` | `index` | `index` |
| Install pillar | `instalar-dnie-mac` | `install-dnie-mac` | `installar-dnie-mac` | `dnie-instalatu-mac` | `instalar-dnie-mac` |
| Software certificate | `certificado-digital-mac` | `digital-certificate-mac` | `certificat-digital-mac` | `ziurtagiri-digitala-mac` | `certificado-dixital-mac` |
| Export software certificate | `exportar-certificado-digital-mac` | `export-digital-certificate-mac` | `exportar-certificat-digital-mac` | `ziurtagiri-digitala-esportatu-mac` | `exportar-certificado-dixital-mac` |
| Safari, Chrome, Edge | `dnie-safari-chrome-mac` | `dnie-safari-chrome-mac` | `dnie-safari-chrome-mac` | `dnie-safari-chrome-mac` | `dnie-safari-chrome-mac` |
| Firefox | `dnie-firefox-mac` | `dnie-firefox-mac` | `dnie-firefox-mac` | `dnie-firefox-mac` | `dnie-firefox-mac` |
| AutoFirma | `autofirma-mac` | `autofirma-mac` | `autofirma-mac` | `autofirma-mac` | `autofirma-mac` |
| Sign a PDF | `firmar-pdf-dnie-mac` | `sign-pdf-dnie-mac` | `signar-pdf-dnie-mac` | `pdf-sinatu-dnie-mac` | `asinar-pdf-dnie-mac` |
| Card reader | `lector-dnie-mac` | `dnie-card-reader-mac` | `lector-dnie-mac` | `dnie-irakurgailua-mac` | `lector-dnie-mac` |
| PIN | `pin-bloqueado` | `dnie-pin-blocked` | `pin-bloquejat` | `pin-blokeatua` | `pin-bloqueado` |
| Glossary | `glosario` | `dnie-glossary` | `glossari` | `glosarioa` | `glosario` |
| About | `quienes-somos` | `about` | `qui-som` | `nor-gara` | `quen-somos` |
| Privacy | `privacidad` | `privacy` | `privadesa` | `pribatutasun-politika` | `privacidade` |
| Terms | `condiciones` | `terms` | `condicions` | `erabilera-baldintzak` | `condicions` |
| Phone app landing | `app-dnie-movil` | `dnie-nfc-phone-app` | `app-dnie-mobil` | `dnie-aplikazioa-mugikorra` | `app-dnie-mobil` |
| Phone app help | `movil/` | `mobile/` | `mobil/` | `mugikorra/` | `mobil/` |
| Phone app privacy | `movil/privacidad` | `mobile/privacy` | `mobil/privadesa` | `mugikorra/pribatutasun-politika` | `mobil/privacidade` |
| Phone app terms | `movil/condiciones` | `mobile/terms` | `mobil/condicions` | `mugikorra/erabilera-baldintzak` | `mobil/condicions` |

The phone-app pages sit one folder deeper than the rest, so their relative
links carry one more `../`. The help page is its folder's `index.html` and,
like the home pages, has a `/<folder>/index.html  /<folder>/  301!` line in
`_redirects`. Their facts trace to `macDNIe-app/mobile/content/` (store
copy, `store/plans.json`, `store/privacy-answers.md`) and the app's string
catalogues. The Mac privacy and terms pages carry a closing «App para iPhone y
Android» section (`#app-movil`) that points to them.

The phone-app landing pages (`app-dnie-movil.html` and its mirrors) sit at the
language root like the guides and share their section ids (`#leer-nfc`,
`#firmar`, `#sedes`, `#planes`, `#requisitos`, `#faq`…). They are a product
page, not a guide, so they do not join the footer guide list on every page:
the «App DNIe para móvil» footer link appears only on the five home pages,
the fifteen phone-app help/privacy/terms pages and the landing pages
themselves, and each home page has a short localized section (`#movil`,
`#mobile`, `#mobil`, `#mugikorra`) that links to it. Their facts trace to the
same `macDNIe-app/mobile/content/store/` files; the captures are real Android
screens with a demo card, and the App Store and Google Play links
(`id6833098745`, `com.nexoapex.dnie`) only resolve once the stores approve the
app. Like the home pages, they carry no `SoftwareApplication`/
`MobileApplication` node (see below): plans and prices are visible HTML, and
the structured data is WebPage, BreadcrumbList and FAQPage. If the phone-app
prices change, update the landing pages (visible plans and the price FAQ, in
both HTML and FAQPage), the help pages, §2 of the phone-app terms and the
llms files together.

## The five-language content-parity rule

Spanish (site root) is the language of record; `/en/`, `/ca/`, `/eu/` and `/gl/`
are its mirrors. **Every content change must land in all five languages in the
same commit**, and every page must keep its counterparts wired in three places:

1. the language menu in the header,
2. the language links in the footer,
3. the full `hreflang` set in `<head>` (plus the matching entry in `sitemap.xml`).

`x-default` always points at the Spanish version. The home pages localize their
anchors (`#descargar` ↔ `#download`, `#funciones` ↔ `#features`, `#como-funciona` ↔
`#how-it-works`, `#precio` ↔ `#pricing`); `#faq` is shared. The guides do not:
`#saf19`, `#comprobar-dnie` and the section ids of the install pillar and the
browser guide are the same in all five languages, so a cross-link only changes
its file name. A new guide also joins the footer guide list on every page, in
every language.

After any edit, run the checkers from the repository root:

```sh
python3 scripts/check-links.py     # internal links, anchors, tag balance
python3 scripts/audit.py           # SEO/GEO; exits non-zero on any issue
python3 scripts/audit.py --external  # ...plus HEAD every off-site URL (network)
python3 scripts/a11y.py            # real-browser a11y (needs Playwright)
```

`audit.py` is the one that catches a new page drifting from the parity rule:
it fails if any page is missing a language from its `hreflang` set, if the set
is not reciprocal, if a canonical does not match the page's own URL, or if the
sitemap and the set of real pages disagree in either direction. It also holds
each page's metadata to four rules:

- **One date.** The sitemap `<lastmod>`, the WebPage/AboutPage `dateModified`
  and the visible date are the same day: the last substantive change to that
  page's content, structured data or contextual links. A footer- or nav-only
  edit does not count. Every `<p class="updated">` (guides, about pages, and
  the legal pages' «Última actualización» line) wraps the date in
  `<time datetime="YYYY-MM-DD">`, and the text inside names the same day, month
  and year in the page's language. A legal page's date describes its text, so
  it only moves when the text does.
- **One WebSite node, in the page's language.** Exactly one per page, with
  `@id` `https://macdnie.com/en/#website` and `url` `https://macdnie.com/en/`
  (likewise `ca/`, `eu/`, `gl/`; plain `https://macdnie.com/` for Spanish), and
  the WebPage/AboutPage `isPartOf` points at it.
- **No extensionless twins.** Every non-index page has its
  `/<path>  /<path>.html  301!` line in `_redirects`.
- **FAQ markup matches the FAQ.** Where a page has both, the FAQPage question
  names equal the visible `<summary>` texts, in order.

It also rejects unsupported robots directives, identical H1/title text,
unminified local CSS/JS references and AutoFirma paragraphs of 100 words or
more. The October 2026 SEMrush fixes split long paragraphs in all five
languages and keep their dates synchronized with the sitemap.

The optional homepage `SoftwareApplication` nodes were withdrawn in October
2026: Google requires a genuine rating or review for software-app rich
results, and the site does not publish any. Do not invent one or copy an App
Store aggregate rating. Restore app rich-result markup only when an eligible,
visible review is available. WebPage, WebSite, Organization and FAQ markup
remain; app features, pricing and download links are still visible in HTML.

`check-links.py` verifies every internal href/src resolves, every `#anchor`
exists in its target document, and that tags balance; it also prints the
external URLs so they can be spot-checked (all were returning HTTP 200 on
2026-07-10).

After a push to `main` has deployed, run
`python3 scripts/indexnow.py --since <date>`, with the date the changed pages'
`<lastmod>` was set to. `--dry-run` lists the URLs without sending anything, and
`--url` (repeatable) sends specific ones. IndexNow reaches Bing and the other
engines that take part in it; Google does not, and still finds changes through
crawling, the sitemap and Search Console.

## Publisher identity

`NEXO APEX S.L.` (trading as nexoapex), NIF `B55467146`, Edificio Camí Reial,
c/ Camí Reial 13-17, 3a planta, 43700 El Vendrell, Tarragona — run by David
Pelayo. This appears in §1 of the terms and privacy pages in all five languages,
on the about pages, in the `Organization` JSON-LD (`legalName`, `taxID`,
`address`, `founder`) on every page, and in `llms.txt` and `llms-full.txt`. Change it in all of
those places at once. Same identity as the studio's other product,
anonymizemyid.com.

## Content licensing (RSL 1.0)

`license.xml` declares, machine-readably, two grants over the editorial content:
AI **training** is unconditionally free, while **indexing, retrieval and answer
generation** are free but require attribution. They are split on purpose — a
citation is renderable in an answer, not in a training run, and a blanket
attribution condition risks a licensing pipeline excluding the domain outright.
The app, its code, its trade marks and the site design are not covered. It is announced
through a `<link rel="license" type="application/rsl+xml">` in every page's
`<head>` and a `Link:` response header in `_headers`. `robots.txt` also points
to it in a comment; the nonstandard `License:` directive causes crawler
validation errors and must not be restored. The human-readable equivalent is §8 of
the terms page in each language (anchor `#rsl-ia`); keep the two in sync.

## Fact discipline

Every claim about the app traces to the app repository, `macDNIe-app`:
`app/src/i18n.js` (app copy, guidance flows, the four languages),
`docs/app-store.md` (pricing, IAP, browser integration), its `README.md`
(protocol/engine facts). Off-site facts trace to their primary source (below).
Do not add capability claims that are not shipped.

**Browsers.** macOS recognizes USB CCID readers and PIV smart cards natively
([Apple's smart-card integration guide](https://support.apple.com/guide/deployment/intro-to-smart-card-integration-depd0b888248/web)),
but the DNIe is not a PIV card. Safari, Chrome and Edge therefore see it only
when a CryptoTokenKit extension publishes it into the macOS keychain, which is
what DNIe Pro does, and why the certificate then appears in the browser's own
sign-in dialog. Until 2026-09-16 the Firefox guide, the glossary and the llms
files said those browsers read the DNIe with nothing installed; that was false,
and it undercut the one paid feature. The official Police software for Mac is
only a PKCS#11 module, with no CryptoTokenKit extension, and its instructions
cover only Firefox.

DNIe Pro covers Safari, Chrome, Edge **and Firefox**: current Firefox on macOS
loads the system's client certificates by default
(`security.osclientcerts.autoload`, default true; verified in Firefox 155 on
2026-09-04, and in the source of Firefox 156, ESR 140 and ESR 153 on
2026-09-16), so nothing is installed into Firefox. The mechanism is verified
from Mozilla's source; no end-to-end Firefox sign-in with the App Store build is
on record yet. Firefox still cannot read the *card* by itself, which is why
`dnie-firefox-mac.html` keeps its contrast between the keychain browsers and
Firefox, and why the official `libpkcs11-dnie` module remains the documented
route for people not using the app. Do not re-introduce claims about a separate
download or a bundled PKCS#11 module: no such package is published.

**The App Store listing lags the app.** On 2026-09-16 the live listing, like
the in-app paywall of the live 1.0.1, names only Safari, Chrome and Edge for
DNIe Pro (Firefox is in the unreleased 1.0.2 copy), its description says
«(Apple Silicon)», and its language list includes English, which the app does
not have (it is es/ca/eu/gl). Updating the listing in App Store Connect is an
owner action. Until then, don't cite the listing for Firefox, and give
compatibility as «macOS 13 o posterior» only, never «Intel o Apple Silicon»: the
owner reports 1.0.1 as universal, but the live binary has not been checked. The
app has no Open-at-Login setting in its UI (the command exists, nothing calls
it), so never tell users to switch one on.

**Pricing is whatever the App Store listing actually charges**, not a rounded
version of it. As of 2026-09-16 the listing is free to download, with two
in-app purchases: *Suscripción anual DNIe Pro* at 9,99 € and *DNIe Pro (de por
vida)* at 44,99 € — the lifetime tier was 149,99 € until 2026-08-28. Reading,
signing (PAdES/CAdES/XAdES), validating, the sede launcher, the
PIN/certificate guidance and demo mode are free with no expiry; DNIe Pro is
only the browser integration (Safari, Chrome, Edge and Firefox), and the 3-day
trial belongs to the subscription, not to the app. The site said 10 €/150 € and
described the whole app as trial-then-pay until this was corrected — if the
listing changes, change `#precio`/`#pricing`, the `offers` array and
`isAccessibleForFree` in all five index pages, the home FAQ on what is free and
what is paid (visible and FAQPage), §2 of the five terms pages, the AutoFirma
comparison table and its sign-in FAQ (visible and FAQPage), the install
pillar's price paragraph (`#via-app`) and browser table (`#navegadores`), the
browser guide's price paragraph (`#paso-a-paso`) and price FAQ (visible and
FAQPage), `llms.txt` and `llms-full.txt` together. The install pillar and the
browser guide date their prices («a 16 de septiembre de 2026»), and the llms
files «as of 16 September 2026», so re-date them too.
Outside this repo, `macDNIe-app` carries the same prices, and two of its App
Store screenshots have them in the pixels.

Off-site facts in the guides carry their source in the `citation` array and,
where it matters, inline. The load-bearing ones:

- The two-year certificate validity is article 11.3 of **RD 255/2025**
  (BOE-A-2025-6601), not a rounded "~2 years".
- The official Firefox module is **libpkcs11-dnie 1.6.8** with separate Intel
  and `_arm` builds, installed at `/Library/Libpkcs11-dnie/lib/libpkcs11-dnie.so`.
  Its root certificate is `/Library/Libpkcs11-dnie/AC RAIZ DNIE 2.crt`, checked
  in both packages on 2026-09-16; the site gave `share/ac_raiz_dnie.crt` until
  then, a path no 1.6.8 package contains. The official manual (2014) still
  documents a decade-old Firefox menu path — the guide says so rather than
  repeating it.
- AutoFirma 1.9.2 on macOS Tahoe with Apple Silicon has three open issues in
  `ctt-gob-es/clienteafirma`, all still open on 2026-09-16: **#520** (macOS
  26.4.1, keychain certificates not listed, opened May 2026), **#548** (macOS
  26.5.2 on an M4, the same symptom; the reporter says updating macOS did not
  fix it) and **#551** (a user reports that AutoFirma's local service never
  starts on 26.5, opened 31 July 2026). The owner's own GitHub account has
  commented on #520 and #548, so those comments are not independent sources.
  The project-side replies (on #548 and #551) come from a contributor, and #520
  has none, so the guides say «un colaborador del proyecto», not «el equipo de
  AutoFirma». Re-check all three with `gh` before quoting a status, and re-date
  the «a 16 de septiembre de 2026» sentences when you do.
- **Chrome 147** (stable 7 April 2026) and **Edge 147** (9 April 2026) ask
  permission before a website opens a WebSocket to a local address such as
  `127.0.0.1` (Local Network Access), and WebSocket is AutoFirma's main channel
  to the browser. Other requests to loopback have needed that permission since
  Chrome 142 (October 2025), so «desde la versión 147» is exact only for
  WebSocket. The prompt's wording was read from Chromium's strings, not seen on
  screen, and it varies by version and browser: describe it, don't quote it.

## Content: what the guides are for

The guide pages exist because the demand is measurable, not because the topics
felt useful. There are no search volumes behind any of it. Autocomplete is the
cheapest ground truth available without a paid keyword tool: Google for Spain
(`suggestqueries.google.com`, `hl=es&gl=es`) first, and since the 2026-09-16
research also Bing and YouTube (DuckDuckGo repeats Bing, so it doesn't count as
a separate signal). The proxies are how many distinct seeds return a string, how
often it comes back ("hits"), and whether independent engines agree. Each guide
answers a cluster those endpoints return verbatim:

- `instalar-dnie-mac.html` — the largest Mac cluster: 79 install and set-up
  strings from 27 seed roots, on Google, Bing and YouTube («como instalar dnie
  en mac», «instalar dni electronico en mac», «dnie software mac», «configurar
  dnie mac», «desinstalar dnie mac», «instalar dnie en mac tahoe»). The top
  string's 22 hits lean on Bing's «dnie no funciona mac» and its follow-ups; on
  Google, «como instalar dnie en mac» itself completes to «…certificado dnie en
  mac», «…firefox» and «…tahoe». What ranks is a 2021 gist, 2021-2023 blogs and a
  rival app's 850-word comparison, and search summaries tell people «solo
  Firefox» (SERP notes came from a US-indexed search, so treat them as
  indicative). The page leads with the correction underneath the cluster — the
  DNIe itself is not installed, its keys and certificates stay on the chip —
  then compares the official route with the app and routes each symptom to the
  guide that fixes it.
- `dnie-safari-chrome-mac.html` — the paid feature's own queries. Smaller, but
  the best product fit: 34 strings from 17 seeds on Google and Bing, 13 of them
  Mac-specific. On Google «dnie mac» completes to «chrome» (third) and «safari»
  (sixth); on Bing it completes to «dnie microsoft edge». «no me funciona el dnie
  en edge» (Bing) and «chrome no reconoce certificado digital mac» (Google) come
  back 5 times each. None of the results checked explains why the keychain
  browsers can't see the DNIe; that explanation, the Agencia Tributaria's Mac
  error strings and a truthful DNIe Pro walkthrough are the page.
- `firmar-pdf-dnie-mac.html` — "firmar pdf con dnie en mac" is the top
  completion for *firmar pdf dnie*, and the *firmar pdf con certificado digital
  mac* stem returns "vista previa", "gratis" and "sin adobe acrobat". The page
  leads with the Preview-is-not-a-signature correction because that is the
  misunderstanding underneath the whole cluster.
- `dnie-firefox-mac.html` — *no es posible añadir el modulo* returns "pkcs 11
  mac", "libpkcs11 dnie so" and "firefox dnie", an exact-error cluster with a
  concrete answer. It is deliberately honest that the App Store build does not
  ship a Firefox module: the useful answer here is the official one.

The software-certificate cluster is covered by `certificado-digital-mac.html`
and its four mirrors: importing an FNMT .p12/.pfx, locating it in Keychain Access
or Firefox, diagnosing missing/expired identities, and the official FNMT request
with a DNIe. `exportar-certificado-digital-mac.html` and its mirrors give the
separate export and backup steps. The guides state that the app does not import
or manage software certificates. Phone-app content is limited to the phone
app's landing pages (`app-dnie-movil.html` and mirrors) and its own help,
privacy and terms pages under `movil/` and its mirrors; the guides remain
about the Mac.

The 2026-09-29 decision and its limits are recorded in
[the SEO release report](docs/seo/2026-09-29/decision.md), with raw Google Spain
autocomplete responses. This sample returned 122 suggestions (116 distinct)
from 18 seeds; these are demand proxies, **not monthly search volumes**. New
content cites AEAT, FNMT and Apple. The two previously unpublished installation
and browser pillars receive their actual first-publication date on this release.

## November 2026 audit: what changed, and the rules it adds

A six-area audit (security, UX, design, SEO/content, GEO, webmastering) was
run on 19 November 2026 and its fixes landed together. The audit reports are
kept outside this repository; ask the maintainer for them.

- **Internal files are not site content.** `README.md`, `AGENTS.md`,
  `CLAUDE.md`, `docs/` and `scripts/` get a forced 404 in `_redirects` and
  `X-Robots-Tag: noindex` in `_headers`, and `scripts/audit.py` fails if a new
  non-site entry in the root lacks both. The build also excludes repository-only
  files from `.publish/`, preventing case or whitespace URL variants from
  exposing them.
- **Asset URLs carry a version** (`site.min.css?v=3`, `site.min.js?v=2`,
  `consent.min.js?v=2`). Assets are cached for 7 days, so bump `?v=` on every
  page whenever one of them changes.
- **`site.min.js` is on every page** (it closes the phone menu and the
  language menu), not only where the hero animation runs.
- **Nine index pages use root-absolute links** (the four language homes and
  the five phone-help indexes) so that slashless URLs such as `/en` keep
  working. They no longer preview correctly from `file://`; use a local server.
- **Both phone apps are live (21 December 2026).** Keep the App Store and Google Play download links visible in all five languages, including the home-page notice, phone guides and both llms files. Android package: `com.nexoapex.dnie`; iPhone App Store ID: `6833098745`. Update visible copy and JSON-LD together.

- **The Mac app's store name is «DNIe: lector y firma digital»** (ca «DNIe:
  signatura digital», en "DNIe: Spanish ID card reader"), linked as
  `https://apps.apple.com/es/app/id6790735098` (`?l=ca`, `?l=en-GB`). The home
  download note keeps one "formerly" mention per language.
- **Six new page families** (30 files): a guides hub and five phone-app guides
  (DNIe on iPhone, the CAN number, DNIe without a reader, NFC not reading,
  signing a PDF from a phone). They are in `sitemap.xml`, both llms files and
  the `_redirects` alias list. Their Catalan, Galician and Basque texts have
  not had a full native read.
- **`scripts/audit.py` gained two checks**: the internal-files rule above, and
  that every sitemap URL appears in both llms files (and every page URL those
  files give exists).
- **`SoftwareApplication` structured data stays out** until the apps have
  ratings: the audit script rejects it without a rating or review, by design.
- **After every deploy** that adds or changes pages:
  `python3 scripts/indexnow.py --since <date of the oldest unsent change>`
  (nothing was sent between 29 September and this audit).

## TODOs

- **Mac App Store badge artwork**: the app is live (listed as *DNIe: lector y
  firma digital*, `id6790735098`) and every download button links to
  `https://apps.apple.com/es/app/id6790735098` (the `/en/` pages add
  `?l=en-GB`, the Catalan ones `?l=ca`). The
  buttons use the site's own type-based styling, not Apple's badge artwork —
  swap in the official badge if/when it is worth hosting locally (the CSP
  forbids remote images).
- **A short demo video**: the screenshots are done. Two real UI captures sit in
  `#funciones`/`#features` on the five home pages, `assets/captura-firmar.webp`
  (signing options, 1024×888) and `assets/captura-sedes.webp` (the sede
  launcher, 1136×1720). Don't
  add the card-reading screen without the owner's OK (it shows his full name),
  or the DNIe Pro/paywall screens (their prices are in the pixels). A 90-second
  demo on YouTube is still the single biggest AI-citation signal currently at
  zero.
- **Host-level (not in this repo)**: `http://www` still reaches the canonical
  URL in two hops, because Netlify forces HTTPS on the same host before any
  custom redirect runs — not fixable from this repo. The extensionless-alias
  duplication is resolved for every page listed in `_redirects`, and `audit.py`
  fails if a page lacks its line; after a deploy that adds lines, check each new
  alias with `curl -sI`. Known and accepted: `/en`, `/ca`, `/eu` and `/gl`
  without a trailing slash return 200 with the canonical pointing at the slash
  form; nothing links to the slashless form.
- **Privacy and terms URLs in the app**: in `macDNIe-app`, `LINK_PRIVACY` and
  `LINK_TERMS` (`app/src/main.js`) and `docs/app-store.md` now point at
  `https://macdnie.com/privacidad` and `https://macdnie.com/condiciones`, which
  reach the canonical `.html` pages through the `301!` lines in `_redirects`.
  Switching them to the `.html` URLs would save the hop (app-side change,
  outside this repo); check that App Store Connect's privacy-policy field
  matches.
- **og.png** exists (generated); if the tagline changes, edit
  `assets/og-source.svg` and re-render.


<!-- Redeploy 2026-12-09: Android source index without unreachable SEPE, VALIDe and INE links. -->

<!-- Redeploy to verify the DNIe NFC AdMob publisher file. -->

## Production build and discovery checks

Netlify runs `python3 scripts/build-site.py` and publishes `.publish/`.
The build copies public pages, assets, discovery files, app-ads.txt and the
IndexNow key; repository-only files are excluded, without deleting source files.
Run `python3 scripts/audit.py` and `python3 scripts/check-links.py` before
building. The Android source directory is Spanish-only, so it declares only
its real language variant rather than fictional translations.

`llms.txt` is a curated map and `llms-full.txt` a longer factual reference.
Keep both aligned with visible pages and link to official download listings.
They are supplementary discovery formats, not a Google ranking requirement
or a promise of AI citations. Standard crawlable HTML, canonical URLs,
hreflang, sitemap coverage and accurate content remain the foundation.
After verifying a production deployment, submit changed URLs with
`python3 scripts/indexnow.py --since YYYY-MM-DD`.
