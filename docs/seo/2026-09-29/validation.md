# Pre-deployment validation — 2026-09-29

- `python3 scripts/audit.py`: 65 pages / 65 sitemap URLs, zero issues. Covers titles/descriptions, canonical/hreflang reciprocity, JSON-LD, date parity and alias redirects.
- `python3 scripts/check-links.py`: all 66 HTML pages pass internal links, anchors and tag structure.
- `python3 scripts/a11y.py`: all 21 representative pages pass at 390 px, including all five new certificate guides. This is a structural check, not a complete WCAG certification.
- Desktop (1280 px) and mobile (390 px) screenshots of the Spanish guide inspected: readable layout with the existing responsive styles.
- `python3 scripts/audit.py --external`: 97 URLs checked, 95 passed and two existing Chromium source citations returned 503 on repeat requests. Both were replaced in all five browser guides and llms-full.txt with the official GitHub mirror at the same exact Chromium tag. Both mirror pages returned HTTP 200, and both raw source files were successfully retrieved and inspected for keychain/cache references.
- `git diff --check`: clean.
- No traffic, ranking, AI citation or Core Web Vitals result is inferred from these checks.
