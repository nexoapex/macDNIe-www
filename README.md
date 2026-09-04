# macdnie.com — marketing & support site

Static, hand-written HTML + shared CSS/JS. **No build step, no dependencies**
(no CDNs, no web fonts, no build tooling). The one deliberate third-party
exception is Google Analytics, loaded only after explicit cookie-banner
consent — see `privacidad.html` §6 and `assets/consent.js`.

## Deploy

Upload the contents of this directory (`www/`) to any static host — GitHub
Pages, Cloudflare Pages, Netlify, an S3 bucket + CloudFront, or a plain nginx
`root`. There is nothing to compile.

- **Host**: live on Netlify, deployed on push to `main`. `_headers` and
  `_redirects` are in Netlify/Cloudflare Pages format.
- **404**: configure the host to serve `404.html` for missing paths (GitHub
  Pages and Netlify pick it up automatically). It uses root-absolute URLs, so
  it works from any depth.
- Everything else uses relative URLs, so the site also works from a subpath or
  straight from `file://` for local preview.

## File map

```
www/
├── index.html            Spanish home (hero, journeys, privacy pledge, pricing, FAQ, download)
├── privacidad.html       Spanish privacy policy (real, complete)
├── condiciones.html      Spanish terms of use
├── 404.html              not-found page (bilingual, root-absolute links, noindex)
├── quienes-somos.html    who is behind it: NEXO APEX S.L., David Pelayo, principles
├── lector-dnie-mac.html  which USB card readers work on a Mac, and how to check
├── firmar-pdf-dnie-mac.html  signing a PDF with the DNIe: why Preview's signature
│                         is not one, PAdES/CAdES/XAdES, the three routes, VALIDe
├── dnie-firefox-mac.html the PKCS#11 module for Firefox, and the four causes of
│                         "No es posible añadir el módulo"
├── en/
│   ├── index.html        English home
│   ├── about.html        English about page
│   ├── privacy.html      English privacy policy
│   └── terms.html        English terms of use
├── assets/
│   ├── site.css          the single shared stylesheet (light + dark via tokens)
│   ├── site.js           the only script: hero transcript reveal (reduced-motion aware)
│   ├── favicon.svg       the brand mark (copy of app/src/logo.svg)
│   └── og-source.svg     source for og.png — regenerate with:
│                           rsvg-convert -w 1200 -h 630 assets/og-source.svg -o og.png
├── og.png                1200×630 Open Graph card (generated from og-source.svg)
├── netlify.toml          one setting: pretty_urls off (see the comment inside)
├── robots.txt
├── license.xml           RSL 1.0 licence (AI use permitted, attribution required)
├── sitemap.xml           50 URLs, each with es/en/ca/eu/gl + x-default alternates
└── scripts/
    ├── check-links.py    internal link + anchor + tag-structure checker (stdlib only)
    ├── audit.py          SEO/GEO audit: titles, descriptions, canonicals, the full
    │                     hreflang set + reciprocity, headings, JSON-LD required
    │                     properties, sitemap-to-page correspondence both ways,
    │                     extensionless internal links. --external HEADs off-site
    │                     URLs. Stdlib only; exits non-zero on any issue.
    └── a11y.py           structural a11y in real Chromium at 390px: lang, landmarks,
                          skip link, h1, overflow, table headers, form labels,
                          WCAG 2.2 target size, contrast. Needs Playwright.
```

## The five-language content-parity rule

Spanish (site root) is the language of record; `/en/`, `/ca/`, `/eu/` and `/gl/`
are its mirrors. **Every content change must land in all five languages in the
same commit**, and every page must keep its counterparts wired in three places:

1. the language menu in the header,
2. the language links in the footer,
3. the full `hreflang` set in `<head>` (plus the matching entry in `sitemap.xml`).

`x-default` always points at the Spanish version. Anchors are localized
(`#descargar` ↔ `#download`, `#funciones` ↔ `#features`, `#como-funciona` ↔
`#how-it-works`, `#precio` ↔ `#pricing`); `#faq` is shared.

After any edit, run all three checkers from `www/`:

```sh
python3 scripts/check-links.py     # internal links, anchors, tag balance
python3 scripts/audit.py           # SEO/GEO; exits non-zero on any issue
python3 scripts/audit.py --external  # ...plus HEAD every off-site URL (network)
python3 scripts/a11y.py            # real-browser a11y (needs Playwright)
```

`audit.py` is the one that catches a new page drifting from the parity rule:
it fails if any page is missing a language from its `hreflang` set, if the set
is not reciprocal, if a canonical does not match the page's own URL, or if the
sitemap and the set of real pages disagree in either direction.

It verifies every internal href/src resolves, every `#anchor` exists in its
target document, and that tags balance; it also prints the external URLs so
they can be spot-checked (all were returning HTTP 200 on 2026-07-10).

## Publisher identity

`NEXO APEX S.L.` (trading as nexoapex), NIF `B55467146`, Edificio Camí Reial,
c/ Camí Reial 13-17, 3a planta, 43700 El Vendrell, Tarragona — run by David
Pelayo. This appears in §1 of the terms and privacy pages in all five languages,
on the about pages, in the `Organization` JSON-LD (`legalName`, `taxID`,
`address`, `founder`) on every page, and in `llms.txt`. Change it in all of
those places at once. Same identity as the studio's other product,
anonymizemyid.com.

## Content licensing (RSL 1.0)

`license.xml` declares, machine-readably, two grants over the editorial content:
AI **training** is unconditionally free, while **indexing, retrieval and answer
generation** are free but require attribution. They are split on purpose — a
citation is renderable in an answer, not in a training run, and a blanket
attribution condition risks a licensing pipeline excluding the domain outright.
The app, its code, its trade marks and the site design are not covered. It is announced
three ways: a `License:` directive in `robots.txt`, a
`<link rel="license" type="application/rsl+xml">` in every page's `<head>`, and
a `Link:` response header in `_headers`. The human-readable equivalent is §8 of
the terms page in each language (anchor `#rsl-ia`); keep the two in sync.

## Fact discipline

Every claim on the site traces to the repo: `app/src/i18n.js` (app copy,
guidance flows, the four languages), `docs/app-store.md` (pricing, IAP,
browser integration), `README.md` (protocol/engine facts).
Do not add capability claims that are not shipped.

**Browsers.** DNIe Pro publishes the DNIe into the macOS keychain through
CryptoTokenKit, so the certificate appears in the browser's own sign-in dialog.
That covers Safari, Chrome, Edge **and Firefox**: current Firefox on macOS loads
the system's client certificates by default
(`security.osclientcerts.autoload`, default true, verified in Firefox 155 on
2026-09-04), so nothing is installed into Firefox. Firefox still cannot read the
*card* by itself, which is why `dnie-firefox-mac.html` keeps its contrast
between the keychain browsers and Firefox, and why the official
`libpkcs11-dnie` module remains the documented route for people not using the
app. Do not re-introduce claims about a separate download or a bundled PKCS#11
module: no such package is published.

**Pricing is whatever the App Store listing actually charges**, not a rounded
version of it. As of 2026-08-28 the listing is free to download, with two
in-app purchases: *Suscripción anual DNIe Pro* at 9,99 € and *DNIe Pro (de por
vida)* at 44,99 € — the lifetime tier was 149,99 € until that date. Reading,
signing (PAdES/CAdES/XAdES), validating, the sede launcher, the
PIN/certificate guidance and demo mode are free with no expiry; DNIe Pro is
only the browser integration (Safari, Chrome, Edge), and the 3-day trial
belongs to the subscription, not to the app. The site said 10 €/150 € and
described the whole app as trial-then-pay until this was corrected — if the
listing changes, change `#precio`/`#pricing`, the `offers` array and
`isAccessibleForFree` in all five index pages, §2 of the five terms pages, the
AutoFirma comparison tables, `llms.txt` and `llms-full.txt` together.

Off-site facts in the guides carry their source in the `citation` array and,
where it matters, inline. The load-bearing ones: the two-year certificate
validity is article 11.3 of **RD 255/2025** (BOE-A-2025-6601), not a rounded
"~2 years"; the official Firefox module is **libpkcs11-dnie 1.6.8** with
separate Intel and `_arm` builds, installed at
`/Library/Libpkcs11-dnie/lib/libpkcs11-dnie.so` (its manual still documents a
decade-old Firefox menu path — the guide says so rather than repeating it); and
the AutoFirma-on-Tahoe keychain failure is issue **#520** of
`ctt-gob-es/clienteafirma`, open since May 2026. Re-check that issue's status
before quoting it as current.

## Content: what the guides are for

The guide pages exist because the demand is measurable, not because the topics
felt useful. Google autocomplete for Spain (`suggestqueries.google.com`,
`hl=es&gl=es`) is the cheapest ground truth available without a paid keyword
tool; the two newest pages answer clusters it returns verbatim:

- `firmar-pdf-dnie-mac.html` — "firmar pdf con dnie en mac" is the top
  completion for *firmar pdf dnie*, and the *firmar pdf con certificado digital
  mac* stem returns "vista previa", "gratis" and "sin adobe acrobat". The page
  leads with the Preview-is-not-a-signature correction because that is the
  misunderstanding underneath the whole cluster.
- `dnie-firefox-mac.html` — *no es posible añadir el modulo* returns "pkcs 11
  mac", "libpkcs11 dnie so" and "firefox dnie", an exact-error cluster with a
  concrete answer. It is deliberately honest that the App Store build does not
  ship a Firefox module: the useful answer here is the official one.

Still open, and the largest uncovered cluster: **"certificado digital en Mac"**
(*instalar*, *dónde está*, *no funciona*, *exportar a iPhone/Windows*, *safari*,
*chrome*, *tahoe*). It is FNMT-certificate territory rather than DNIe, so it
would widen the site's topic; worth a decision rather than a drive-by page.

## TODOs

- **Mac App Store badge artwork**: the app is live (listed as *DNIe - Firma y
  autenticación*, `id6790735098`) and every download button in the five index
  pages links to
  `https://apps.apple.com/es/app/dnie-firma-y-autenticaci%C3%B3n/id6790735098?mt=12`
  (the `/en/` page adds `l=en-GB` so the listing renders in English). The
  buttons use the site's own type-based styling, not Apple's badge artwork —
  swap in the official badge if/when it is worth hosting locally (the CSP
  forbids remote images).
- **Real app screenshots + a short demo video**: the site has no `<img>` at all,
  only inline SVG and the OG card. The `SoftwareApplication.screenshot` property
  was removed rather than keep pointing at `og.png` (a marketing card, not a UI
  capture) — restore it once real screenshots exist. A 90-second demo on YouTube
  is the single biggest AI-citation signal currently at zero.
- **Host-level (not in this repo)**: `http://www` still reaches the canonical
  URL in two hops, because Netlify forces HTTPS on the same host before any
  custom redirect runs — not fixable from this repo. The extensionless-alias
  duplication is **resolved**: `/privacidad` now 301s to `/privacidad.html`
  rather than both returning 200.
- **Privacy-policy URL in App Store Connect**: `docs/app-store.md` references
  `https://nexoapex.com/macDNIe/privacidad`; once macdnie.com is live, prefer
  `https://macdnie.com/privacidad.html` and update `LINK_PRIVACY` in
  `app/src/main.js` accordingly (app-side change, outside `www/`).
- **og.png** exists (generated); if the tagline changes, edit
  `assets/og-source.svg` and re-render.

