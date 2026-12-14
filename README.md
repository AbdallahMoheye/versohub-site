# versohub.net

Static site for VersoHub, served by GitHub Pages from `main` (custom domain in `CNAME`).

- `/` Arabic (RTL), `/en/` English (LTR)
- All copy and product facts live in `build.py`. After editing it, run:

      python3 build.py

  and commit the regenerated `index.html` and `en/index.html` together with `build.py`.
- `assets/site.css` design system, `assets/site.js` small progressive enhancements (the page works without JS)
- Fonts are self-hosted (IBM Plex Sans Arabic, Inter; licenses in `assets/fonts/`), so the site makes no third-party requests.
- `img/` holds the previous site's icons, kept so any existing links to them still work.
