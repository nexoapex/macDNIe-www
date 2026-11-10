# macdnie.com — Semrush audit, 22 October 2026

Source: Semrush API via MCP, pulled 2026-10-22, database `es` unless stated. Raw outputs are in [`raw/`](raw/). The pull stopped partway when the account's **API-unit balance reached zero** ([`raw/errors.md`](raw/errors.md)), so there is no keyword-gap or question data for the certificate and DNIe seeds. Volumes are Semrush's monthly estimates for Spain, KD is Semrush Keyword Difficulty (0–100), and "pos" is the Google.es organic position.

This report builds on [`docs/seo/2026-09-29/decision.md`](../2026-09-29/decision.md), which picked topics from autocomplete data and said *"No monthly search volume, keyword difficulty … was measured."* This report supplies those numbers. They **confirm** the 29 Sep picks (install pillar, browser guide, certificate guide) and point to three gaps that work did not reach: AutoFirma download/install intent, the PIN cluster, and generic card-reader intent.

## Executive summary

| Metric | Value |
|---|---|
| Organic keywords (es / us) | 30 / 1 (UI shows 35) |
| Estimated organic traffic | **0 / month**: no keyword in top 3, one in top 10 |
| Best position | #8 `dni bloqueado como desbloquear` (40/mo) |
| Authority Score | 6 · 122 referring domains · 172 backlinks |
| Backlink quality | **Mostly automated spam**: 77 domains use one identical PBN anchor |
| Site Audit | **Never run**: 0 pages crawled |
| Position Tracking | **Misconfigured**: United States / English / desktop, 1 keyword (`dnie`, pos 14) |

Google already ranks the site for long-tail troubleshooting queries (KD 13–30), but every one of them sits on pages 2–7. The biggest commercially aligned query, `autofirma mac` (2,400/mo), doesn't rank at all. Several Spanish queries are answered by the **Galician or Catalan** page instead of the Spanish one.

---

## Prioritized topics

### Critical

#### C1. No organic traffic: 30 rankings, all below the fold
- **Evidence:** [`raw/organic_positions_es.csv`](raw/organic_positions_es.csv). One keyword at #8, five at #11–15, the rest at #16–72. Semrush estimates 0 visits on every row.
- **Impact:** SEO brings in no App Store installs today. Positions #11–20 are the cheapest to move, and they already cover about 650 searches a month.
- **Fix:** Work the striking-distance list before writing new pages. For each target: on-page work (C3/H1/H2), at least two contextual internal links from related guides using the exact query as anchor text, then "Request indexing" in GSC.

| Query | Vol | KD | Pos | URL |
|---|---|---|---|---|
| dni bloqueado como desbloquear | 40 | 15 | 8 | pin-bloqueado.html |
| la tarjeta inteligente esta bloqueada | 90 | 15 | 11 | pin-bloqueado.html |
| dni bloqueado | 50 | 25 | 11 | pin-bloqueado.html |
| no se ha podido conectar con autofirma. | 50 | 23 | 12 | autofirma-mac.html |
| dnie bloqueado | 50 | 30 | 14 | pin-bloqueado.html |
| como desbloquear dni electronico | 70 | 25 | 14 | pin-bloqueado.html |
| mac no me deja instalar autofirma | 40 | 13 | 14 | autofirma-mac.html |
| dnie mac | 40 | 27 | 15 (ca/) · 37 (/) | **ca/dnie-safari-chrome-mac.html** |
| desbloquear pin dni electronico | 40 | 28 | 15 | pin-bloqueado.html |
| no me deja instalar autofirma en mac | 70 | 25 | 16 | autofirma-mac.html |
| autofirma mac no funciona | 70 | 21 | 18 | autofirma-mac.html |
| lector dnie mac | 50 | 25 | 18 | lector-dnie-mac.html |
| dni electronico mac | 210 | 25 | 19 | / (index.html) |

#### C2. `autofirma mac` (2,400/mo, KD 49) doesn't rank
- **Evidence:** [`raw/keywords_overview_es.csv`](raw/keywords_overview_es.csv). Related demand from [`raw/related_autofirma_mac_es.csv`](raw/related_autofirma_mac_es.csv): `autofirma descargar` 18,100, `descargar autofirma` 12,100, `actualizar autofirma` 5,400, `autofirma` 110,000.
- **Diagnosis:** `autofirma-mac.html` (about 6,300 words) is framed as *"por qué falla"*. It has no section for the main intent behind `autofirma mac`: **downloading, installing and first running it on macOS** (Apple Silicon, Gatekeeper, Java). It only ranks for "no funciona" long-tails.
- **Fix** (`autofirma-mac.html` and its 4 language versions):
  - Change the title to `AutoFirma para Mac: descargar, instalar y solucionar errores`. Keep "no funciona" in the H1 or first H2.
  - Add an H2 near the top: *"Descargar e instalar AutoFirma en Mac (paso a paso)"*. Link to the official download on firmaelectronica.gob.es (don't host the binary). Cover Apple Silicon vs Intel, Gatekeeper, and checking the installed version.
  - Add an H2 *"Actualizar AutoFirma en Mac"*: `actualizar autofirma` gets 5,400/mo, and each variant another 2,900.
  - Use the exact search phrasing in the H3s: `No se ha podido conectar con AutoFirma` (it currently says "no puede contactar con ella"), and add `AutoFirma no encuentra certificados` next to the SAF_19 heading.
  - Add HowTo/FAQ JSON-LD to match. FAQ rich results are rarely shown now, but structured Q&A still helps AI Overviews.
- **Caveat:** KD 49 is the hardest target on the list. Expect it to take months, and it needs H6 (real links) first.

#### C3. Spanish queries are answered by Galician and Catalan pages
- **Evidence:** from [`raw/organic_positions_es.csv`](raw/organic_positions_es.csv):
  - `autofirma no funciona` (260/mo) → **gl/autofirma-mac.html**, #72
  - `autofirma no encuentra certificado(s)` (90 + 70) → **gl/**, #66/#67
  - `no puedo instalar autofirma en mac` (70) → **gl/**, #49
  - `dnie mac` → **ca/dnie-safari-chrome-mac.html** at #15, ahead of the home page at #37
  - `pkcs 11` (110) and `pkcs#11` (50) → **gl/dnie-firefox-mac.html**, #27/#28
- **Diagnosis:** The source is correct: hreflang tags are reciprocal in every page and in `sitemap.xml`, and `<html lang>` is set properly. Google is still choosing the gl/ca page as the best match. Hreflang only swaps between equivalent pages; it won't fix a ranking. Galician is close enough to Spanish to compete directly, and the Spanish page lacks the exact phrases: `no encuentra` appears once on the Spanish page and not at all on the Galician one, so neither is a clear winner.
- **Fix:**
  1. Make the Spanish page the clear match: add C2's exact-phrase headings and give it more internal links from Spanish pages than its gl/ca versions get.
  2. In GSC, open Performance → Pages, filter by country Spain, and check how many Spanish impressions the gl/ca URLs get. Use URL Inspection to see which canonical Google chose.
  3. Keep the gl/ca pages indexed. They support the regional-language positioning and aren't duplicates.
- **Files:** `autofirma-mac.html`, `gl/autofirma-mac.html`, `dnie-firefox-mac.html`, `index.html`, `instalar-dnie-mac.html`.

### High

#### H1. PIN cluster: high demand, half captured
- **Evidence:** `pin dni electronico` gets **1,300**/mo (KD 32) and `cambiar pin dni electronico` **390** (KD 25); neither ranks. `desbloquear dni electronico` gets 170 and `pin dnie olvidado` 90 (#34). The page already ranks #8–15 for the "bloqueado" variants.
- **Fix** (`pin-bloqueado.html` and its language versions):
  - Broaden the title, e.g. *"PIN del DNI electrónico: olvidado, bloqueado o cambiarlo"*.
  - Add a dedicated H2 *"Cómo cambiar el PIN del DNI electrónico"*, covering the PAD, changing it while you still know the PIN, and requirements.
  - Write "DNI electrónico" in full, not just "DNIe". The page uses the full form once, but that's what people search for.
- This cluster has the best demand-to-difficulty ratio on the site.

#### H2. Generic card-reader intent: `lector dni electronico` (5,400/mo, KD 27)
- **Evidence:** `lector dni electronico` gets 5,400 and `lector dnie` 1,000 (KD 40). The site only ranks for the Mac variants: `lector dnie mac` #18 and `lector dni macbook` #32. A card-reader shop, `dnieshop.com`, is one of the organic competitors.
- **Fix:** Add a section to `lector-dnie-mac.html` answering "¿qué lector de DNI electrónico comprar?" for any computer, with the Mac angle as the differentiator. Retitle it, e.g. *"Lector de DNI electrónico: cuál comprar (y cómo usarlo en Mac)"*. A reader is needed before anyone can use the app, so this is a good fit.

#### H3. Home page and install page compete for "DNI electrónico + Mac"
- **Evidence:** The **home page** ranks for:
  - `dni electronico mac` (210/mo, #19)
  - `dni electronico en mac` (170, #34)
  - `instalar dni electronico mac` (110, #31)
  - `dni electrónico mac` (40, #26)

  `instalar-dnie-mac.html` ranks for none of them, though it only went live on 29 Sep and Semrush's sample may predate it.
- **Fix:**
  - Give each page one intent: the home page targets `dni electronico mac`, `instalar-dnie-mac.html` targets `instalar dni electronico mac`.
  - Write "DNI electrónico" in full in titles and H1s. The install page title says only "DNIe".
  - Link from the home page to the install page with the anchor *"instalar el DNI electrónico en Mac"*. The home page links there twice today, but with generic anchors.

#### H4. Certificate cluster: low difficulty, and the 29 Sep page doesn't rank yet
- **Evidence:** `instalar certificado digital mac` gets **590** (KD **18**), `certificado digital mac` 390 (KD **17**) and `certificado digital safari` 90 (KD 26). `certificado-digital-mac.html` has no Spanish rankings yet.
- **Fix:** Request indexing for it in GSC. Link to it from `autofirma-mac.html` (the SAF_19 section) and from `glosario.html`. Re-measure after 30 days. These are the lowest-difficulty terms that have real volume, so they're the most likely quick wins.

#### H5. Semrush is set up in a way that measures nothing useful
- **Evidence:** [`raw/projects_tracking_siteaudit.json`](raw/projects_tracking_siteaudit.json). Site Audit has 0 pages crawled and no snapshots. Position Tracking is set to US, English, desktop, with the single keyword `dnie`.
- **Fix** (in the Semrush interface, no code):
  1. Run Site Audit now (100 pages free; the site has 65 sitemap URLs) and schedule it weekly.
  2. Re-create the tracking campaign as **Google.es, Spanish, mobile**, with the free plan's 10 keywords: `autofirma mac`, `pin dni electronico`, `lector dni electronico`, `instalar certificado digital mac`, `dni electronico mac`, `autofirma mac no funciona`, `cambiar pin dni electronico`, `firmar pdf con dni electronico`, `lector dnie mac`, `dnie mac`.
  3. Add cqesolutions.com, ramonalonso.com and macparatodos.es as competitors.

#### H6. Spam backlinks and no editorial links
- **Evidence:** [`raw/backlinks_overview.csv`](raw/backlinks_overview.csv), [`raw/backlinks_anchors_top30.csv`](raw/backlinks_anchors_top30.csv), [`raw/backlinks_refdomains_top50_by_as.csv`](raw/backlinks_refdomains_top50_by_as.csv). Authority Score is 6, and 77 of 122 referring domains use the identical anchor *"effective pbn backlinks for macdnie.com…"*; 11 more use *"niche edits helped…"*. They come from casino, pharma and throwaway .shop/.site domains, plus domraider.* parked domains. The only real links are from nexoapex.com (30) and davidpelayo.com (4).
- **Impact:** This looks like an automated campaign that places the domain on link farms to sell "link building" services. Google usually ignores links like these, so a penalty is unlikely. The real problem is that the site has no genuine authority, which blocks C2 (KD 49).
- **Fix:**
  - Don't buy links or reply to those offers.
  - Prepare a disavow file only if GSC ever shows a manual action; Google advises against routine disavows.
  - Earn 5–10 real links:
    - Pitch updates or corrections to the DNIe-on-Mac guides on macparatodos.es, misapuntesde.com, eadministracionblog.wordpress.com and ramonalonso.com, citing your sourced steps.
    - Answer questions on Apple Community and Reddit (r/spain, r/mac) where genuinely useful.
    - Get mentioned through the PKCS#11 work on GitHub.
    - Send a press note to Mac media (Applesfera, iPadizate).

### Medium

#### M1. `docs/` and `README.md` are public on macdnie.com
- **Evidence:** `https://macdnie.com/docs/seo/2026-09-29/decision.md` and `https://macdnie.com/README.md` both return **200**. Netlify publishes the repo root (no `publish` dir in `netlify.toml`), so **this report will be public once merged**.
- **Fix:** Add `/docs/*  /404.html  404!` and `/README.md  /404.html  404!` to `_redirects`, or move internal docs outside the published folder. This PR deliberately leaves the site unchanged; do this before or with the merge.

#### M2. Signing pages underperform
- **Evidence:** `firmar pdf con dni electronico` (170/mo, KD 22) and `firma digital mac` (170, KD 27) don't rank for `firmar-pdf-dnie-mac.html`.
- **Fix:** Write "DNI electrónico" in full in the title and H1, add an H2 "Firma digital en Mac sin AutoFirma", and link to it from `autofirma-mac.html`.

#### M3. Explainer topics with weak product fit
- **Evidence:** `dnie 4.0` gets 170 (KD 31), `dni nfc` 90 (KD 24) and `midni` 14,800 (KD 48).
- **Fix:** Cover them in `glosario.html`. Don't build a page for `midni`: people searching it want the official government app. This matches the 29 Sep MiDNI/NFC correction.

#### M4. English-speaking audience
- **Evidence:** `dnie` gets 720/mo in the US, and `/en/` ranks #25 (organic) / #14 (tracking).
- **Fix:** This is expat demand. Revisit only once the Spanish rankings move.

#### M5. Use the exact error text in troubleshooting headings
- People search the literal error message. Put these strings word for word into H3s in `autofirma-mac.html` and `pin-bloqueado.html`:
  - `No se ha podido conectar con AutoFirma`
  - `AutoFirma no encuentra certificados`
  - `La tarjeta inteligente está bloqueada`
- The pages already do this well for SAF_19 and SAF_45.

---

## Keyword strategy and positioning

**Positioning:** *"DNI electrónico en Mac, sin AutoFirma ni Java"*: the site is the fix for people searching for AutoFirma problems on Mac, and every troubleshooting page should end with the native-app alternative (they already do). Use the words searchers use: **"DNI electrónico"** gets 5–30× the volume of "DNIe" in every pair measured (`lector dni electronico` 5,400 vs `lector dnie` 1,000; `dni electronico mac` 210 vs `dnie mac` 40).

| Cluster | Head term (vol / KD) | Target URL | Status |
|---|---|---|---|
| AutoFirma on Mac | autofirma mac (2,400 / 49) | autofirma-mac.html | not ranking → C2 |
| AutoFirma errors | autofirma no funciona (260 / 25) | autofirma-mac.html | gl/ at #72 → C3 |
| PIN | pin dni electronico (1,300 / 32) | pin-bloqueado.html | not ranking → H1 |
| Reader | lector dni electronico (5,400 / 27) | lector-dnie-mac.html | Mac variants only → H2 |
| DNI on Mac | dni electronico mac (210 / 25) | index.html | #19 → H3 |
| Install | instalar dni electronico mac (110 / 25) | instalar-dnie-mac.html | home page ranks instead → H3 |
| Certificate | instalar certificado digital mac (590 / 18) | certificado-digital-mac.html | not ranking yet → H4 |
| Signing | firmar pdf con dni electronico (170 / 22) | firmar-pdf-dnie-mac.html | not ranking → M2 |

## Competitors (Semrush organic, es)

| Domain | Keywords | Traffic | Notes |
|---|---|---|---|
| cqesolutions.com | 805 | 581 | **Direct product competitor** (McDNIe / iDNIe) |
| ramonalonso.com | 316 | 98 | Long-running DNIe-on-Mac tutorial |
| macparatodos.es | 117 | 93 | Mac blog; link target |
| dnieshop.com | 103 | 58 | Card-reader shop (relevant to H2) |
| misapuntesde.com | 87 | 54 | Link target |
| eadministracionblog.wordpress.com | 26 | 20 | Most relevant competitor (0.16); link target |
| signaturit.com / viafirma.com | 10k / 6k kw | — | E-signature vendors competing on the signing cluster |

Large sites (mediamarkt, youtube, sepe, apple) only show up through a handful of incidental shared keywords. The keyword-gap pull failed when the API units ran out; re-run it first once units are available.

## 30 / 60 / 90 days

- **First 30 days:**
  - M1: hide `docs/` and `README.md`.
  - H5: run Site Audit and reconfigure Position Tracking in Semrush.
  - C2: rewrite `autofirma-mac.html`, Spanish first, then the other languages.
  - H1: expand `pin-bloqueado.html`.
  - C3/M5: add the exact-phrase headings.
  - Request indexing in GSC for every edited page and for `certificado-digital-mac.html`.
- **Days 31–60:**
  - H2: reader page.
  - H3: split home page and install page intents.
  - M2: signing page.
  - H6: start outreach to 3–5 blogs.
  - Re-check C3 in GSC to see whether Spanish impressions moved from gl/ca to es.
- **Days 61–90:**
  - Review the Site Audit results and Position Tracking trend.
  - Re-run the failed Semrush pulls (gap, questions).
  - Write new content only for questions those surface.
  - Target: 5 or more keywords in the top 10 and the first measurable organic traffic.
