# versohub.net

Static site for VersoHub, served by GitHub Pages from `main` (custom domain in `CNAME`). Pushing to `main` publishes the site.

## Structure

| Path | Page |
| --- | --- |
| `/`, `/en/` | Home (Arabic RTL, English LTR) |
| `/products/`, `/en/products/` | All products |
| `/<id>/`, `/en/<id>/` | Product pages: `masroof`, `sirr`, `ishtirakati`, `curadex`, `darsi` |
| `/about/`, `/support/`, `/privacy/`, `/terms/` | Company pages (each also under `/en/`) |
| `/404.html` | Bilingual not-found page |

- `content.py`: every word on the site and every product fact, in both languages. Only verified facts (store listings, app READMEs, privacy policies, curadex.app). Darsi & Madrasti facts come from its repo (darsi-madrasti) and its screens from the app's own preview test (`flutter test test_preview --update-goldens`, sample data).
- `build.py`: layout and components. Generates all pages plus `sitemap.xml`.
- `assets/site.css`: the design system (see `DESIGN.md`). `assets/site.js`: small progressive enhancements; every page works without it.
- `assets/img/`: app icons, product screenshots, brand mark, `og.jpg` (site) and `og-<id>-<lang>.jpg` (one per product), `apple-touch-icon.png`, `logo-512.png`.
- `img/`: the previous site's icons, kept so existing links to them still work.
- `tools/`: sources for the brand images (not indexed).

## Editing

    python3 build.py

Commit the regenerated HTML together with `content.py`/`build.py`. No dependencies beyond Python 3.12+.

To regenerate `og.jpg` and the icons after changing the brand: serve the repo root (`python3 -m http.server 8802`), install `puppeteer-core`, then `node tools/render.js http://localhost:8802`.

Fonts are self-hosted (IBM Plex Sans Arabic, Inter; licences in `assets/fonts/`), and the site makes no third-party requests, sets no cookies and has no analytics. Keep it that way, or update the privacy page.
