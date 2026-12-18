#!/usr/bin/env python3
"""Builds the static VersoHub site.

    python3 build.py

Writes every page in Arabic (at /) and English (at /en/), plus sitemap.xml and 404.html.
Copy and product facts live in content.py; this file only holds layout. The output is plain
HTML that GitHub Pages serves as-is: commit it together with the sources.
"""
import json
import re
from urllib.parse import quote
from html import escape
from pathlib import Path

from content import EMAIL, PRODUCTS, SITE, T, YEAR
from legal import LEGAL

ROOT = Path(__file__).parent
LANGS = ("ar", "en")
FONT_PRELOAD = {"ar": ["ibm-plex-sans-arabic-arabic-700-normal.woff2", "ibm-plex-sans-arabic-arabic-400-normal.woff2"],
                "en": ["inter-latin-wght-normal.woff2"]}

# --- icons (24px stroke icons, drawn for this site) ----------------------------------------------
I = {
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
    "out": '<path d="M7 17 17 7M8 7h9v9"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "menu": '<path d="M4 8h16M4 16h16"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "lock": '<rect x="4" y="10" width="16" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "shield": '<path d="M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>',
    "spark": '<path d="M12 3c.6 4.4 2.6 6.4 7 7-4.4.6-6.4 2.6-7 7-.6-4.4-2.6-6.4-7-7 4.4-.6 6.4-2.6 7-7Z"/>',
    "lang": '<path d="M4 5h8M8 3v2M6 5c0 4 2.5 7 6 8M10 5c0 4-3 7-6 8"/><path d="m13 21 4-9 4 9M14.5 18h5"/>',
    "phone": '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M11 18h2"/>',
    "trash": '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
    "nosale": '<circle cx="12" cy="12" r="9"/><path d="m5.6 5.6 12.8 12.8"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1 1 2-2M3.5 12l1 1 2-2M3.5 18l1 1 2-2"/>',
    "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
    "plus": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
    "wallet": '<path d="M4 7a2 2 0 0 1 2-2h11v4"/><rect x="4" y="7" width="16" height="12" rx="2"/><path d="M16 13h1"/>',
    "bell": '<path d="M6 16V11a6 6 0 1 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "archive": '<rect x="3" y="4" width="18" height="5" rx="1.5"/><path d="M5 9v10h14V9M10 13h4"/>',
    "finger": '<path d="M7 11a5 5 0 0 1 10 0v2M12 11v4c0 2 .5 4 2 6M9 13c0 3 .5 5 2 7M15 16c0 1.6.3 3 .9 4.2M4.5 15c.3-2 .5-3 .5-4a7 7 0 0 1 12-4.9"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M16 7l3 3M14 9l2 2"/>',
    "folder": '<path d="M3 6.5A1.5 1.5 0 0 1 4.5 5H9l2 2h8.5A1.5 1.5 0 0 1 21 8.5v9A1.5 1.5 0 0 1 19.5 19h-15A1.5 1.5 0 0 1 3 17.5z"/>',
    "chart": '<path d="M4 20V4M4 20h16"/><path d="m8 15 3-4 3 2 5-6"/>',
    "repeat": '<path d="M17 2l3 3-3 3"/><path d="M4 11V9a4 4 0 0 1 4-4h12M7 22l-3-3 3-3"/><path d="M20 13v2a4 4 0 0 1-4 4H4"/>',
    "coins": '<ellipse cx="9" cy="7" rx="6" ry="3"/><path d="M3 7v5c0 1.7 2.7 3 6 3s6-1.3 6-3V7"/><path d="M9 15v2c0 1.7 2.7 3 6 3s6-1.3 6-3v-5c0-1.7-2.7-3-6-3"/>',
    "people": '<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14c2 .6 3 2.8 3 6"/>',
    "chat": '<path d="M4 18.5V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H7z"/><path d="M8 9h8M8 13h5"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
}


def svg(name, cls="i"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{I[name]}</svg>')


# --- URLs -------------------------------------------------------------------------------------------
def href(lang, page=""):
    """Root-relative URL of a page: href('en', 'products/sirr/') -> '/en/products/sirr/'."""
    return ("/en/" if lang == "en" else "/") + page


def ext(url, label, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{url}" rel="noopener" target="_blank"{extra}>{label}</a>'


def mailto(addr, cls="", inner=None):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="mailto:{addr}">{inner or f'<span class="ltr">{addr}</span>'}</a>'


def esc(x):
    return escape(x, quote=False)


# --- shared components ------------------------------------------------------------------------------
def brand(lang, t):
    return (f'<a class="brand" href="{href(lang)}" aria-label="{escape(t["brand_alt"])}">'
            f'<img src="/assets/img/mark.svg" width="28" height="28" alt="">'
            f'<span class="wordmark" dir="ltr">Verso<b>Hub</b></span></a>')


def app_icon(p, size=56, cls="app-icon", lazy=True):
    load = ' loading="lazy"' if lazy else ""
    return (f'<img class="{cls}" src="/assets/img/{p["id"]}-256.webp" width="{size}" height="{size}" '
            f'alt=""{load} decoding="async">')


def status_chip(p, t):
    if p["status"] == "soon":
        return f'<span class="chip chip-soon">{esc(t["soon"])}</span>'
    return f'<span class="chip">{esc(t["on_play"])}</span>'


def play_button(p, lang, t, cls=""):
    name = p[lang]["name"]
    return (f'<a class="store {cls}" href="{p["play"]}" rel="noopener" target="_blank" '
            f'aria-label="{escape(t["gp_small"])} Google Play: {escape(name)}">{svg("download")}'
            f'<span><small>{esc(t["gp_small"])}</small><b>Google Play</b></span></a>')


def notify_button(p, lang, t, cls="btn btn-primary"):
    """Launch notification without a backend or any third party: a mailto to support with a
    ready subject, so interested visitors can ask to be emailed when the app launches."""
    subject = quote(t["notify_subject"].format(name=p["en"]["name"]))
    return (f'<a class="{cls}" href="mailto:{EMAIL}?subject={subject}">'
            f'{svg("mail")}{esc(t["notify"])}</a>')


def header(lang, t, current, other_url):
    items = [("home", href(lang)), ("products", href(lang, "products/")),
             ("about", href(lang, "about/")), ("support", href(lang, "support/"))]
    links = "".join(
        f'<a href="{u}"{' aria-current="page"' if k == current else ""}>{esc(t["nav"][k])}</a>' for k, u in items)
    return f'''<header class="site-header">
  <div class="wrap header-inner">
    {brand(lang, t)}
    <nav class="nav" id="site-nav" aria-label="{escape(t["menu"])}">
      <div class="nav-links">{links}</div>
      <div class="nav-apps">{"".join(f'<a href="{href(lang, p["id"] + "/")}">{app_icon(p, 36)}<span><b>{esc(p[lang]["name"])}</b><small>{esc(p[lang]["cat"])}</small></span></a>' for p in PRODUCTS)}</div>
      <a class="lang" href="{other_url}" hreflang="{t["other"]}" lang="{t["other"]}">{svg("globe")}<span>{t["other_label"]}</span></a>
      <a class="btn btn-primary btn-sm nav-cta" href="{href(lang, "products/")}">{esc(t["get_apps"])}</a>
    </nav>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="{escape(t["menu"])}" data-open-label="{escape(t["menu"])}" data-close-label="{escape(t["close"])}">{svg("menu", "i i-open")}{svg("close", "i i-close")}</button>
  </div>
</header>'''


def footer(lang, t, other_url):
    prods = "".join(f'<li><a href="{href(lang, p["id"] + "/")}">{esc(p[lang]["name"])}</a></li>'
                    for p in PRODUCTS)
    company = (f'<li><a href="{href(lang, "about/")}">{esc(t["nav"]["about"])}</a></li>'
               f'<li><a href="{href(lang, "support/")}">{esc(t["nav"]["support"])}</a></li>'
               f'<li><a href="mailto:{EMAIL}"><span class="ltr">{EMAIL}</span></a></li>')
    legal = (f'<li><a href="{href(lang, "privacy/")}">{esc(t["f_privacy"])}</a></li>'
             f'<li><a href="{href(lang, "terms/")}">{esc(t["f_terms"])}</a></li>'
             f'<li><a href="{other_url}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a></li>')
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="f-grid">
      <div class="f-brand">{brand(lang, t)}<p>{esc(t["brand_line"])}</p><div class="f-apps">{"".join(f'<a href="{href(lang, p["id"] + "/")}" title="{escape(p[lang]["name"])}">{app_icon(p, 36)}<span class="sr">{esc(p[lang]["name"])}</span></a>' for p in PRODUCTS)}</div></div>
      <nav aria-label="{escape(t["f_products"])}"><h2 class="f-h">{esc(t["f_products"])}</h2><ul>{prods}</ul></nav>
      <nav aria-label="{escape(t["f_company"])}"><h2 class="f-h">{esc(t["f_company"])}</h2><ul>{company}</ul></nav>
      <nav aria-label="{escape(t["f_legal"])}"><h2 class="f-h">{esc(t["f_legal"])}</h2><ul>{legal}</ul></nav>
    </div>
    <div class="f-bottom"><span>{esc(t["f_rights"])}</span><span>{esc(t["tagline"])}</span></div>
  </div>
</footer>'''


def section_head(kicker, h, p=None, h_id=None, tag="h2", center=False):
    i = f' id="{h_id}"' if h_id else ""
    c = " center" if center else ""
    para = f"<p>{esc(p)}</p>" if p else ""
    return f'<div class="section-head{c} reveal"><span class="kicker">{esc(kicker)}</span><{tag}{i}>{esc(h)}</{tag}>{para}</div>'


def check_list(items, cls="checks"):
    # items may contain trusted inline markup (<span class="ltr">) from content.py
    return f'<ul class="{cls}">' + "".join(f"<li>{svg('check')}<span>{x}</span></li>" for x in items) + "</ul>"


def product_card(p, lang, t, heading="h3", anchor=True):
    c = p[lang]
    url = href(lang, f"{p['id']}/")
    aid = f' id="{p["id"]}"' if anchor else ""
    return f'''<article class="product-card reveal" style="--tint:{p["tint"]};--soft:{p["soft"]}"{aid}>
  <div class="pc-head">
    {app_icon(p, 56)}
    <div class="pc-title"><{heading}><a class="stretched" href="{url}">{esc(c["name"])}</a></{heading}><span class="pc-cat">{esc(c["cat"])}</span></div>
    {status_chip(p, t) if p["status"] == "soon" else ""}
  </div>
  <p class="pc-tagline">{esc(c["tagline"])}</p>
  {check_list(c["points"])}
  <div class="pc-foot">
    <span class="pc-more" aria-hidden="true">{esc(t["learn"])}{svg("arrow", "i flip")}</span>
    {card_action(p, lang, t)}
  </div>
</article>'''


def more_card(p, lang, t):
    """A compact link to another product: its identity, its line, and a real screen peeking up."""
    c = p[lang]
    soon = status_chip(p, t) if p["status"] == "soon" else ""
    return f'''<a class="more-card reveal" href="{href(lang, p["id"] + "/")}" style="--tint:{p["tint"]};--soft:{p["soft"]};--glow:{p["glow"]}">
  <span class="more-head">{app_icon(p, 48)}<span><b>{esc(c["name"])}</b><small>{esc(c["cat"])}</small></span></span>
  <span class="more-line">{esc(c["tagline"])}</span>
  <span class="more-foot"><span class="pc-more">{esc(t["learn"])}{svg("arrow", "i flip")}</span>{soon}</span>
  <span class="more-peek" aria-hidden="true">{device(p, lang, 1, tag="span")}</span>
</a>'''


def card_action(p, lang, t):
    """The one action a card offers besides opening its page: Google Play once the app is public, or the app's site."""
    if p["status"] == "live":
        return play_button(p, lang, t, "store-sm pc-act")
    if not p.get("site"):
        return ""
    return ext(p["site"], f'<span class="ltr">curadex.app</span>{svg("out", "i")}', "btn btn-ghost btn-sm pc-act")


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False, separators=(",", ":"))}</script>'


def breadcrumbs(lang, t, trail):
    """trail: list of (label, page) after Home."""
    items = [(t["nav"]["home"], "")] + trail
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + href(lang, pg)}
                                for i, (n, pg) in enumerate(items)]}


def document(lang, page, title, desc, body, current=None, schema=(), image="/assets/img/og.jpg", noindex=False):
    """Wraps a page body in the full HTML document. page is the language-neutral path ('' for home)."""
    t = T[lang]
    url = SITE + href(lang, page)
    other_url = href(t["other"], page)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    canon = "" if noindex else (
        f'<link rel="canonical" href="{url}">\n'
        f'<link rel="alternate" hreflang="ar" href="{SITE}{href("ar", page)}">\n'
        f'<link rel="alternate" hreflang="en" href="{SITE}{href("en", page)}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{SITE}{href("ar", page)}">\n')
    scripts = "".join(ld(s) for s in schema)
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t["dir"]}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{escape(desc)}">
{robots}{canon}<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light">
<meta property="og:type" content="website">
<meta property="og:site_name" content="VersoHub">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{escape(title)}">
<meta property="og:locale" content="{t["og_locale"]}">
<meta property="og:locale:alternate" content="{T[t["other"]]["og_locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{SITE}{image}">
<meta name="twitter:image:alt" content="{escape(title)}">
<link rel="icon" href="/assets/img/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
{"".join(f'<link rel="preload" href="/assets/fonts/{f}" as="font" type="font/woff2" crossorigin>' for f in FONT_PRELOAD[lang])}
<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.className = "js";</script>
<script src="/assets/site.js" defer></script>
{scripts}
</head>
<body>
<a class="skip" href="#main">{esc(t["skip"])}</a>
{header(lang, t, current, other_url)}
<main id="main">
{body}
</main>
{footer(lang, t, other_url)}
</body>
</html>
'''


# --- pages -------------------------------------------------------------------------------------------
def page_home(lang):
    t = T[lang]
    order = [PRODUCTS[i] for i in (2, 1, 0, 3, 4)]  # stage slots: Ishtirakati, Sirr | Masroof, Curadex, and Darsi in the centre
    stage = "".join(
        f'<div class="slot slot-{i}" style="--glow:{p["glow"]}"><span class="slot-glow"></span>{device(p, lang, 1, lazy=i in (1, 4), priority=i in (2, 3, 5))}</div>'
        f'<div class="tag tag-{i}">{app_icon(p, 40, lazy=False)}<span><b>{esc(p[lang]["name"])}'
        f'{status_chip(p, t) if p["status"] == "soon" else ""}</b><small>{esc(p[lang]["cat"])}</small></span></div>'
        for i, p in enumerate(order, 1))
    band = "".join(
        f'<a class="band-cell" href="{href(lang, p["id"] + "/")}" style="--glow:{p["glow"]}"><span class="band-n ltr">0{n}</span>'
        f'<span class="band-name">{esc(p[lang]["name"])}</span><span class="band-cat">{esc(p[lang]["cat"])}</span></a>'
        for n, p in enumerate(PRODUCTS, 1))
    chips = "".join(app_icon(p, 24, lazy=False) for p in PRODUCTS)
    words = t["hero_h1"].rsplit(" ", 1)
    h1 = f'{esc(words[0])} <em>{esc(words[1])}</em>'
    chapters = "".join(chapter(p, lang, t, n) for n, p in enumerate(PRODUCTS, 1))
    principles = "".join(f'<div class="principle reveal"><span class="ic">{svg(i)}</span><h3>{esc(h)}</h3><p>{esc(x)}</p></div>'
                         for i, h, x in t["principles"])
    priv = "".join(f'<div class="mini reveal"><span class="ic">{svg(i)}</span><div><h3>{esc(h)}</h3><p>{esc(x)}</p></div></div>'
                   for i, h, x in t["priv"])
    body = f'''<section class="hero-b">
  <div class="wrap hero-copy">
    <span class="studio-chip"><span class="studio-icons" aria-hidden="true">{chips}</span>{esc(t["studio"])}</span>
    <h1>{h1}</h1>
    <p class="lead">{esc(t["hero_lead"])}</p>
    <div class="actions">
      <a class="btn btn-primary btn-lg" href="{href(lang, "products/")}">{esc(t["cta_explore"])}{svg("arrow", "i flip")}</a>
      <a class="btn btn-secondary btn-lg" href="{href(lang, "about/")}">{esc(t["cta_discover"])}</a>
    </div>
  </div>
  <div class="stage" aria-hidden="true">{stage}</div>
</section>
<nav class="band" aria-label="{escape(t["eco_label"])}"><div class="wrap band-grid">{band}</div></nav>

<section class="section" id="products" aria-labelledby="products-h">
  <div class="wrap">
    {section_head(t["products_kicker"], t["products_h"], t["products_p"], h_id="products-h")}
  </div>
  <div class="chapters">{chapters}</div>
</section>

<section class="section section-alt" aria-labelledby="principles-h">
  <div class="wrap">
    {section_head(t["principles_kicker"], t["principles_h"], h_id="principles-h")}
    <div class="principles">{principles}</div>
  </div>
</section>

<section class="section" id="privacy" aria-labelledby="privacy-h">
  <div class="wrap">
    <div class="head-row">
      {section_head(t["priv_kicker"], t["priv_h"], t["priv_p"], h_id="privacy-h")}
      <a class="link-arrow reveal" href="{href(lang, "privacy/")}">{esc(t["priv_cta"])}{svg("arrow", "i flip")}</a>
    </div>
    <div class="mini-grid mini-grid-4">{priv}</div>
  </div>
</section>

<section class="section section-alt" id="about" aria-labelledby="about-h">
  <div class="wrap">
    <div class="statement reveal">
      <span class="kicker" id="about-h">{esc(t["about_kicker"])}</span>
      <p>{esc(t["about_teaser"])}</p>
      <a class="link-arrow" href="{href(lang, "about/")}">{esc(t["about_cta"])}{svg("arrow", "i flip")}</a>
    </div>
  </div>
</section>

{contact_band(lang, t)}'''
    org = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org", "name": "VersoHub",
           "alternateName": "فيرسو هب", "url": SITE + "/", "logo": SITE + "/assets/img/logo-512.png", "email": EMAIL,
           "description": t["home_desc"], "slogan": t["tagline"],
           "contactPoint": {"@type": "ContactPoint", "email": EMAIL, "contactType": "customer support",
                            "availableLanguage": ["ar", "en"]},
           "sameAs": ["https://curadex.app"]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "name": "VersoHub",
            "url": SITE + "/", "inLanguage": ["ar", "en"], "publisher": {"@id": SITE + "/#org"}}
    return document(lang, "", t["home_title"], t["home_desc"], body, "home", (org, site))


def chapter(p, lang, t, n):
    """One product as a chapter of the home page: its own colour, two real screens, the facts, the way in."""
    c = p[lang]
    url = href(lang, f"{p['id']}/")
    soon = status_chip(p, t) if p["status"] == "soon" else ""
    return f'''<article class="chapter reveal" style="--tint:{p["tint"]};--soft:{p["soft"]};--glow:{p["glow"]};--deep:{p["deep"]}">
  <div class="wrap chapter-grid">
    <div class="chapter-copy">
      <div class="chapter-id">{app_icon(p, 56)}<span class="chapter-n"><span class="ltr">0{n}</span> · {esc(c["cat"])}</span>{soon}</div>
      <h3><a href="{url}">{esc(c["name"])}</a></h3>
      <p class="chapter-tag">{esc(c["tagline"])}</p>
      <p class="chapter-for"><b>{esc(t["made_for"])}</b> {esc(c["for"])}</p>
      {check_list(c["points"])}
      <div class="actions">{card_action(p, lang, t)}<a class="btn btn-secondary" href="{url}">{esc(t["explore"].format(name=c["name"]))}{svg("arrow", "i flip")}</a></div>
    </div>
    <div class="chapter-visual">{duo(p, lang)}</div>
  </div>
</article>'''


def contact_band(lang, t, id_="contact"):
    return f'''<section class="section" id="{id_}" aria-labelledby="{id_}-h">
  <div class="wrap">
    <div class="cta-band reveal">
      <div><h2 id="{id_}-h">{esc(t["contact_h"])}</h2><p>{esc(t["contact_p"])}</p></div>
      <div class="actions">
        {mailto(EMAIL, "btn btn-primary", svg("mail") + f'<span class="ltr">{EMAIL}</span>')}
        <a class="btn btn-secondary" href="{href(lang, "support/")}">{esc(t["contact_cta"])}</a>
      </div>
    </div>
  </div>
</section>'''


def page_header(kicker, h1, lead, extra=""):
    return f'''<section class="page-hero">
  <div class="wrap">
    <span class="kicker">{esc(kicker)}</span>
    <h1>{esc(h1)}</h1>
    <p class="lead">{esc(lead)}</p>{extra}
  </div>
</section>'''


def device(p, lang, n=1, cls="", lazy=True, priority=False, tag="div"):
    """A real app screen (cropped from its store graphic) in a drawn phone frame. Decorative:
    the screens are shown with captions in each product's gallery."""
    stem = f'{p["id"]}-{lang}-{n}' if p.get("screen_by_lang") else f'{p["id"]}-{n}'
    w, h = p["screen"]
    load = ' loading="lazy"' if lazy else (' fetchpriority="high"' if priority else "")
    # Every frame has a tall 19.5:9 screen (Galaxy S26 Ultra proportions). A shorter crop sits at the
    # top on the app's own background colour; a taller one is trimmed from the bottom.
    fit = "contain" if h / w < 19.5 / 9 else "cover"
    return (f'<{tag} class="device {cls}" style="--scr:{p["screen_bg"]}"><img class="fit-{fit}" src="/assets/img/screens/{stem}.webp" '
            f'width="{w}" height="{h}" alt=""{load} decoding="async"></{tag}>')


def duo(p, lang, lazy=True, priority=False):
    """Two screens of one app, layered, over a glow in the app's colour."""
    a, b = p["hero"]
    return (f'<div class="duo" style="--glow:{p["glow"]}" aria-hidden="true"><span class="duo-glow"></span>'
            f'{device(p, lang, b, "duo-back", lazy)}{device(p, lang, a, "duo-front", lazy, priority)}</div>')


def hero_shot(p, lang):
    return duo(p, lang, lazy=False, priority=True)


def pr_visual(p, lang):
    return duo(p, lang)


def page_products(lang):
    t = T[lang]
    rows = []
    for p in PRODUCTS:
        c = p[lang]
        url = href(lang, f"{p['id']}/")
        if p["status"] == "live":
            action = play_button(p, lang, t)
        elif p.get("site"):
            action = (ext(p["site"], f'{esc(t["visit"])} <span class="ltr">curadex.app</span>{svg("out", "i")}', "btn btn-secondary")
                      + notify_button(p, lang, t, "btn btn-ghost"))
        else:
            action = notify_button(p, lang, t, "btn btn-secondary")
        rows.append(f'''<article class="product-row reveal" style="--tint:{p["tint"]};--soft:{p["soft"]}" id="{p["id"]}">
  <a class="pr-visual{" has-shot" if p["shots"] else ""}" href="{url}" tabindex="-1" aria-hidden="true">{pr_visual(p, lang)}</a>
  <div class="pr-body">
    <div class="pr-top"><span class="pc-cat">{esc(c["cat"])}</span>{status_chip(p, t)}</div>
    <h2><a href="{url}">{esc(c["name"])}</a></h2>
    <p class="pr-tagline">{esc(c["tagline"])}</p>
    <p class="pr-desc">{esc(c["desc"])}</p>
    {check_list(c["points"])}
    <div class="actions"><a class="btn btn-primary" href="{url}">{esc(t["explore"].format(name=c["name"]))}{svg("arrow", "i flip")}</a>{action}</div>
  </div>
</article>''')
    body = page_header(t["pi_kicker"], t["pi_h1"], t["pi_lead"]) + f'''
<section class="section section-tight">
  <div class="wrap product-list">{"".join(rows)}
    <p class="fine">{esc(t["pi_note"])}</p>
  </div>
</section>
{contact_band(lang, t)}'''
    items = {"@context": "https://schema.org", "@type": "ItemList", "name": t["pi_title"],
             "numberOfItems": len(PRODUCTS), "itemListOrder": "https://schema.org/ItemListOrderAscending",
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p[lang]["name"],
                                  "url": SITE + href(lang, f"{p['id']}/")} for i, p in enumerate(PRODUCTS)]}
    return document(lang, "products/", t["pi_title"], t["pi_desc"], body, "products",
                    (breadcrumbs(lang, t, [(t["nav"]["products"], "products/")]), items))


def delete_link(p, lang, label, cls=""):
    """An app's account-deletion page: on this site (a relative path) or on the app's own site."""
    if p["delete"].startswith("http"):
        return ext(p["delete"], label + (svg("out", "i") if cls else ""), cls)
    return f'<a{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} href="{href(lang, p["delete"])}">{label}{svg("arrow", "i flip") if cls else ""}</a>'


def page_product(lang, p):
    t = T[lang]
    c = p[lang]
    page = f"{p['id']}/"
    live = p["status"] == "live"
    pill = "" if live else f'<span class="chip chip-soon">{esc(t["soon_play"])}</span>'
    if live:
        primary = play_button(p, lang, t)
    elif p.get("site"):
        primary = ext(p["site"], f'{esc(t["visit"])} <span class="ltr">curadex.app</span>{svg("out", "i")}', "btn btn-primary")
    else:
        primary = notify_button(p, lang, t)
    if not live and p.get("site"):
        primary += notify_button(p, lang, t, "btn btn-secondary")
    # An app without a published policy yet (not launched) shows no policy link rather than a made-up one.
    privacy = f'<a class="btn btn-ghost" href="{href(lang, p["privacy"])}">{esc(t["privacy_policy"])}</a>' if p.get("privacy") else ""
    features = "".join(f'<div class="feature reveal"><span class="ic">{svg(i)}</span><h3>{esc(h)}</h3><p>{x}</p></div>'
                       for i, h, x in c["features"])
    steps = "".join(f'<li class="step reveal"><span class="step-n" aria-hidden="true">{n}</span><div><h3>{esc(h)}</h3><p>{esc(x)}</p></div></li>'
                    for n, (h, x) in enumerate(c["steps"], 1))
    notes = "".join(f"<li>{svg('info')}<span>{x}</span></li>" for x in c["notes"])
    shots = ""
    if p["shots"]:
        stem = f'{p["id"]}-{lang}' if p.get("shots_by_lang") else f'{p["id"]}-shot'
        sw, sh = p["shot_size"]
        figs = "".join(f'<li><figure><img src="/assets/img/{stem}-{i}.webp" width="{sw}" height="{sh}" '
                       f'alt="" loading="lazy" decoding="async"><figcaption>{esc(cap)}</figcaption></figure></li>'
                       for i, cap in enumerate(c["captions"], 1))
        shots = f'''<section class="section gallery-dark" aria-labelledby="shots-h" style="--tint:{p["tint"]};--soft:{p["soft"]};--glow:{p["glow"]};--deep:{p["deep"]}">
  <div class="wrap">
    {section_head(c["name"], t["pp_shots"], h_id="shots-h")}
    <ul class="shots shots-wide shots-{p["shots"]}" tabindex="0" aria-label="{escape(t["pp_shots"])}: {escape(c["name"])}">{figs}</ul>
    {f'<p class="fine shots-note">{esc(t["pp_shots_ar_ui"])}</p>' if lang == "en" and not p.get("shots_by_lang") else ""}
  </div>
</section>'''
    access_h = t["pp_access"] if live else t["pp_access_soon"]
    access_p = t["pp_access_live" if live else "pp_soon_note_site" if p.get("site") else "pp_soon_note"].format(name=c["name"])
    bar_action = card_action(p, lang, t)
    buybar = f'''<div class="buybar" data-buybar style="--tint:{p["tint"]};--soft:{p["soft"]}">
  <div class="buybar-in">{app_icon(p, 40, "app-icon app-icon-sm")}<div class="buybar-t"><b>{esc(c["name"])}</b><span>{esc(c["cat"])}</span></div>{bar_action}</div>
</div>''' if bar_action else ""
    extra_links = [privacy] if privacy else []
    if p.get("terms"):
        extra_links.append(f'<a class="btn btn-ghost" href="{href(lang, p["terms"])}">{esc(t["terms"])}</a>')
    if p.get("site") and live:
        extra_links.append(ext(p["site"], '<span class="ltr">curadex.app</span>', "btn btn-ghost"))
    delete = ""
    if p.get("delete"):
        delete = f'<li>{delete_link(p, lang, esc(t["pp_delete"]), "link-arrow")}</li>'
    elif not p.get("privacy"):
        pass
    else:
        delete = f'<li><a class="link-arrow" href="{href(lang, "support/")}#delete">{esc(t["pp_delete"])}{svg("arrow", "i flip")}</a></li>'
    others = "".join(more_card(o, lang, t) for o in PRODUCTS if o["id"] != p["id"])

    body = f'''<section class="product-hero" style="--tint:{p["tint"]};--soft:{p["soft"]};--glow:{p["glow"]}">
  <div class="wrap ph-grid">
    <div class="ph-copy">
      <nav class="crumbs" aria-label="{"مسار الصفحة" if lang == "ar" else "Breadcrumb"}"><a href="{href(lang, "products/")}">{esc(t["nav"]["products"])}</a><span aria-hidden="true">/</span><span aria-current="page">{esc(c["name"])}</span></nav>
      <div class="ph-id">{app_icon(p, 72, "app-icon app-icon-md", lazy=False)}<div>{pill}</div></div>
      <h1><span class="h1-name">{esc(c["name"])}</span><span class="h1-cat">{esc(c["cat"])}</span></h1>
      {f'<p class="name-note">{esc(c["name_note"])}</p>' if c.get("name_note") else ""}
      <p class="lead">{esc(c["tagline"])}</p>
      <p class="ph-desc">{esc(c["desc"])}</p>
      <p class="chapter-for ph-for"><b>{esc(t["made_for"])}</b> {esc(c["for"])}</p>
      <div class="actions" data-cta>{primary}{privacy}</div>
      <ul class="trust">{"".join(f"<li>{svg('check')}{esc(x)}</li>" for x in c["trust"])}</ul>
    </div>
    <div class="ph-visual" aria-hidden="true">
      <div class="ph-stage">{hero_shot(p, lang)}</div>
    </div>
  </div>
</section>

{shots}

<section class="section" aria-labelledby="problem-h">
  <div class="wrap"><div class="problem reveal" style="--tint:{p["tint"]}">
    <span class="kicker" id="problem-h">{esc(t["pp_problem"])}</span>
    <p>{esc(c["problem"])}</p>
  </div></div>
</section>

<section class="section section-alt" aria-labelledby="features-h" style="--tint:{p["tint"]};--soft:{p["soft"]}">
  <div class="wrap">
    {section_head(c["name"], t["pp_features"], h_id="features-h")}
    <div class="feature-grid">{features}</div>
  </div>
</section>

<section class="section" aria-labelledby="how-h" style="--tint:{p["tint"]};--soft:{p["soft"]}">
  <div class="wrap split">
    <div>{section_head(c["name"], t["pp_how"], h_id="how-h")}<div class="how-visual" aria-hidden="true" style="--glow:{p["glow"]}">{device(p, lang, p["hero"][1])}</div></div>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section class="section section-tight" aria-labelledby="good-h" style="--tint:{p["tint"]};--soft:{p["soft"]}">
  <div class="wrap">
    <div class="access reveal">
      <div class="access-main">
        <h2 id="good-h">{esc(access_h)}</h2>
        <p>{esc(access_p)}</p>
        {"" if live else f'<p>{esc(t["notify_note"].format(name=c["name"]))}</p>'}
        {f'<div class="actions" data-cta>{primary}</div>' if primary else ""}
      </div>
      <div class="access-side">
        <h3>{esc(t["pp_good"])}</h3>
        <ul class="notes">{notes}</ul>
      </div>
      <div class="access-side">
        <h3>{esc(t["pp_support"])}</h3>
        <p>{esc(t["pp_support_p"].format(name=c["name"]))} {mailto(p["support"])}</p>
        {f'<ul class="plain">{delete}<li><a class="link-arrow" href="{href(lang, p["privacy"])}">{esc(t["privacy_policy"])}{svg("arrow", "i flip")}</a></li></ul>' if p.get("privacy") else ""}
      </div>
    </div>
  </div>
</section>

{buybar}

<section class="section section-alt" aria-labelledby="more-h">
  <div class="wrap">
    <div class="section-head reveal"><h2 id="more-h">{esc(t["pp_more"])}</h2></div>
    <div class="more-grid">{others}</div>
  </div>
</section>'''
    # Every app states a free plan in its copy (Masroof: free at launch), so a zero-price
    # offer is factual; paid tiers exist for some apps and no paid price is claimed here.
    app = {"@context": "https://schema.org", "@type": "MobileApplication", "name": c["name"],
           "alternateName": p["en" if lang == "ar" else "ar"]["name"], "description": c["desc"],
           "applicationCategory": p["category"], "operatingSystem": "Android",
           "inLanguage": p.get("langs", ["ar", "en"]),
           "featureList": [re.sub(r"<[^>]+>", "", x) for x in c["points"]],
           "url": SITE + href(lang, page), "image": SITE + f"/assets/img/{p['id']}-256.webp",
           "screenshot": SITE + f"/assets/img/og-{p['id']}-{lang}.jpg",
           "publisher": {"@type": "Organization", "name": "VersoHub", "url": SITE + "/"}}
    if p.get("free", True):  # apps with no stated pricing yet make no price claim
        app["isAccessibleForFree"] = True
        app["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "EGP",
                         "availability": "https://schema.org/InStock" if live else "https://schema.org/PreOrder"}
    if p.get("site"):
        app["sameAs"] = [p["site"]]
    if live:
        app["installUrl"] = p["play"]
        app["sameAs"] = app.get("sameAs", []) + [p["play"]]
    title = t["pp_title"].format(name=c["name"], cat=c["cat"])
    return document(lang, page, title, c["desc"], body, "products",
                    (breadcrumbs(lang, t, [(t["nav"]["products"], "products/"), (c["name"], page)]), app),
                    image=f"/assets/img/og-{p['id']}-{lang}.jpg")


def page_about(lang):
    t = T[lang]
    secs = "".join(f'<div class="prose-block reveal"><h2>{esc(h)}</h2>{"".join(f"<p>{esc(x)}</p>" for x in ps)}</div>'
                   for h, ps in t["ab_sections"])
    approach = "".join(f'<div class="principle reveal"><span class="ic">{svg(i)}</span><h3>{esc(h)}</h3><p>{esc(x)}</p></div>'
                       for i, h, x in t["ab_approach"])
    quality = "".join(f"<p>{esc(x)}</p>" for x in t["ab_quality"])
    vision = "".join(f"<p>{esc(x)}</p>" for x in t["ab_vision"])
    prods = "".join(f'''<a class="eco-tile" href="{href(lang, p["id"] + "/")}" style="--tint:{p["tint"]};--soft:{p["soft"]}">
          {app_icon(p, 52)}<span class="eco-name">{esc(p[lang]["name"])}</span><span class="eco-cat">{esc(p[lang]["cat"])}</span></a>''' for p in PRODUCTS)
    body = page_header(t["ab_kicker"], t["ab_h1"], t["ab_lead"]) + f'''
<section class="section section-tight">
  <div class="wrap prose-grid">{secs}</div>
</section>
<section class="section section-alt" aria-labelledby="approach-h">
  <div class="wrap">
    <div class="section-head reveal"><h2 id="approach-h">{esc(t["ab_approach_h"])}</h2></div>
    <div class="principles principles-4">{approach}</div>
  </div>
</section>
<section class="section">
  <div class="wrap prose-grid">
    <div class="prose-block reveal"><h2>{esc(t["ab_quality_h"])}</h2>{quality}</div>
    <div class="prose-block reveal"><h2>{esc(t["ab_vision_h"])}</h2>{vision}</div>
  </div>
</section>
<section class="section section-alt" aria-labelledby="ab-products-h">
  <div class="wrap">
    <div class="section-head reveal"><h2 id="ab-products-h">{esc(t["ab_products_h"])}</h2></div>
    <div class="eco-grid eco-grid-row">{prods}</div>
  </div>
</section>
{contact_band(lang, t)}'''
    about = {"@context": "https://schema.org", "@type": "AboutPage", "name": t["ab_title"],
             "description": t["ab_desc"], "url": SITE + href(lang, "about/"), "inLanguage": lang,
             "about": {"@type": "Organization", "name": "VersoHub", "url": SITE + "/"}}
    return document(lang, "about/", t["ab_title"], t["ab_desc"], body, "about",
                    (breadcrumbs(lang, t, [(t["nav"]["about"], "about/")]), about))


def page_support(lang):
    t = T[lang]
    rows = []
    for p in PRODUCTS:
        c = p[lang]
        delete = (delete_link(p, lang, esc(t["su_delete_link"])) if p.get("delete")
                  else f'<a href="#delete">{esc(t["su_delete_in_app"])}</a>')
        rows.append(f'''<tr><th scope="row"><a class="app-cell" href="{href(lang, p["id"] + "/")}">{app_icon(p, 32)}<span>{esc(c["name"])}</span></a></th>
<td data-label="{escape(t["su_col_contact"])}">{mailto(p["support"])}</td>
<td data-label="{escape(t["su_col_privacy"])}"><a href="{href(lang, p["privacy"])}">{esc(t["privacy_policy"])}</a></td>
<td data-label="{escape(t["su_col_delete"])}">{delete}</td></tr>''')
    deletes = "".join(f'<div class="mini reveal"><span class="ic">{svg("trash")}</span><div><h3>{esc(n)}</h3><p>{esc(x)}</p></div></div>'
                      for n, x in t["su_delete"])
    body = page_header(t["su_kicker"], t["su_h1"], t["su_lead"]) + f'''
<section class="section section-tight">
  <div class="wrap">
    <div class="email-card reveal">
      <span class="ic ic-lg">{svg("mail")}</span>
      <div><h2>{esc(t["su_email_h"])}</h2><p>{esc(t["su_email_p"])}</p></div>
      {mailto(EMAIL, "btn btn-primary", f'<span class="ltr">{EMAIL}</span>')}
    </div>
  </div>
</section>
<section class="section section-alt" aria-labelledby="apps-h">
  <div class="wrap">
    <div class="section-head reveal"><h2 id="apps-h">{esc(t["su_apps_h"])}</h2></div>
    <div class="table-wrap reveal">
      <table class="support-table">
        <thead><tr><th scope="col">{esc(t["su_col_app"])}</th><th scope="col">{esc(t["su_col_contact"])}</th><th scope="col">{esc(t["su_col_privacy"])}</th><th scope="col">{esc(t["su_col_delete"])}</th></tr></thead>
        <tbody>{"".join(rows)}</tbody>
      </table>
    </div>
  </div>
</section>
<section class="section" id="delete" aria-labelledby="delete-h">
  <div class="wrap">
    <div class="section-head reveal"><h2 id="delete-h">{esc(t["su_delete_h"])}</h2></div>
    <div class="mini-grid mini-grid-2">{deletes}</div>
    <p class="fine reveal">{esc(t["su_delete_mail"])}</p>
  </div>
</section>
<section class="section section-tight section-alt">
  <div class="wrap legal-links reveal">
    <h2 class="f-h">{esc(t["su_legal_h"])}</h2>
    <a href="{href(lang, "privacy/")}">{esc(t["f_privacy"])}</a><a href="{href(lang, "terms/")}">{esc(t["f_terms"])}</a>
  </div>
</section>'''
    contact = {"@context": "https://schema.org", "@type": "ContactPage", "name": t["su_title"], "url": SITE + href(lang, "support/"),
               "about": {"@type": "Organization", "name": "VersoHub", "email": EMAIL, "url": SITE + "/"}}
    return document(lang, "support/", t["su_title"], t["su_desc"], body, "support",
                    (breadcrumbs(lang, t, [(t["nav"]["support"], "support/")]), contact))


def policy_list(lang, t, key):
    out = []
    for p in PRODUCTS:
        url = p.get(key)
        if url:
            out.append(f'<li><a class="policy" href="{href(lang, url)}">{app_icon(p, 40)}'
                       f'<span><b>{esc(p[lang]["name"])}</b><small>{esc(p[lang]["cat"])} · {esc(t["privacy_policy"] if key == "privacy" else t["terms"])}</small></span>{svg("arrow", "i flip")}</a></li>')
    return '<ul class="policy-list">' + "".join(out) + "</ul>"


def page_privacy(lang):
    t = T[lang]
    body = page_header(t["pv_kicker"], t["pv_h1"], t["pv_lead"]) + f'''
<section class="section section-tight">
  <div class="wrap legal">
    <div class="legal-block reveal"><h2>{esc(t["pv_site_h"])}</h2>{check_list([esc(x) for x in t["pv_site"]])}</div>
    <div class="legal-block reveal"><h2>{esc(t["pv_apps_h"])}</h2><p>{esc(t["pv_apps_p"])}</p><p>{esc(t["pv_external"])}</p>{policy_list(lang, t, "privacy")}
      <p><a class="link-arrow" href="{href(lang, "support/")}#delete">{esc(t["su_delete_h"])}{svg("arrow", "i flip")}</a></p></div>
    <p class="fine">{esc(t["pv_updated"])}</p>
  </div>
</section>'''
    return document(lang, "privacy/", t["pv_title"], t["pv_desc"], body, None,
                    (breadcrumbs(lang, t, [(t["f_privacy"], "privacy/")]),))


def page_terms(lang):
    t = T[lang]
    body = page_header(t["tm_kicker"], t["tm_h1"], t["tm_lead"]) + f'''
<section class="section section-tight">
  <div class="wrap legal">
    <div class="legal-block reveal"><h2>{esc(t["tm_apps_h"])}</h2><p>{esc(t["tm_external"])}</p>{policy_list(lang, t, "terms")}{policy_list(lang, t, "privacy")}
      <p>{esc(t["tm_play"])} {ext("https://play.google.com/about/play-terms/", esc(t["tm_play_link"]))}</p></div>
    <div class="legal-block reveal"><h2>{esc(t["tm_site_h"])}</h2>{"".join(f"<p>{esc(x)}</p>" for x in t["tm_site"])}
      <p>{esc(t["tm_contact"])} {mailto(EMAIL)}</p></div>
    <p class="fine">{esc(t["tm_updated"])}</p>
  </div>
</section>'''
    return document(lang, "terms/", t["tm_title"], t["tm_desc"], body, None,
                    (breadcrumbs(lang, t, [(t["f_terms"], "terms/")]),))


def page_legal(lang, kind, pid):
    """One app legal document (privacy policy or terms) hosted on this site.
    Text lives in legal.py, moved verbatim from the app's previous page."""
    t = T[lang]
    doc = LEGAL[kind][pid]
    c = doc[lang]
    page = f"{kind}/{pid}/"
    parent = {"privacy": t["f_privacy"], "terms": t["f_terms"], "delete": t["su_delete_h"]}[kind]
    parent_page = "support/" if kind == "delete" else kind + "/"
    original_note = ("النسخة السابقة من هذه الصفحة ما زالت متاحة مؤقتاً على الرابط القديم."
                     if lang == "ar" else
                     "The previous copy of this page is still available for the time being at its old link.")
    original = (f'<p class="fine">{esc(original_note)} {ext(doc["original"], '<span class="ltr">' + esc(doc["original"]) + '</span>')}</p>'
                if "original" in doc else "")
    body = page_header(parent, c["title"], c["updated"]) + f"""
<section class="section section-tight">
  <div class="wrap legal">
    <div class="legal-block legal-doc reveal">{c["body"]}
      {original}
    </div>
    <p><a class="link-arrow" href="{href(lang, parent_page)}">{esc(parent)}{svg("arrow", "i flip")}</a></p>
  </div>
</section>"""
    desc = c["title"] + " — VersoHub. " + c["updated"]
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "name": c["title"],
               "description": desc, "url": SITE + href(lang, page), "inLanguage": lang,
               "isPartOf": {"@type": "WebSite", "name": "VersoHub", "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": "VersoHub", "url": SITE + "/"}}
    return document(lang, page, c["title"] + " | VersoHub", desc, body, None,
                    (breadcrumbs(lang, t, [(parent, parent_page), (c["title"], page)]), webpage))


def page_404():
    # One bilingual page: GitHub Pages serves /404.html for every missing path.
    t, te = T["ar"], T["en"]
    body = f'''<section class="page-hero nf">
  <div class="wrap">
    <span class="kicker"><span class="ltr">404</span></span>
    <h1>{esc(t["nf_h1"])}</h1><p class="lead">{esc(t["nf_p"])}</p>
    <p class="lead" lang="en" dir="ltr">{esc(te["nf_h1"])} {esc(te["nf_p"])}</p>
    <div class="actions"><a class="btn btn-primary" href="/">{esc(t["nf_cta"])}</a><a class="btn btn-secondary" href="/en/" lang="en">{esc(te["nf_cta"])}</a></div>
  </div>
</section>'''
    return document("ar", "", t["nf_title"], t["nf_p"], body, None, noindex=True)


# --- sitemap & output ----------------------------------------------------------------------------
def all_pages():
    pages = (["", "products/"] + [f"{p['id']}/" for p in PRODUCTS] + ["about/", "support/", "privacy/", "terms/"]
             + [f"{kind}/{pid}/" for kind in LEGAL for pid in LEGAL[kind]])
    return pages


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in all_pages():
        for lang in LANGS:
            out.append(f'  <url><loc>{SITE}{href(lang, page)}</loc>')
            for l2 in LANGS:
                out.append(f'    <xhtml:link rel="alternate" hreflang="{l2}" href="{SITE}{href(l2, page)}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{href("ar", page)}"/></url>')
    out.append("</urlset>\n")
    return "\n".join(out)


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(line.rstrip() for line in html.split("\n")), encoding="utf-8")


def main():
    n = 0
    for lang in LANGS:
        base = "en/" if lang == "en" else ""
        write(base + "index.html", page_home(lang))
        write(base + "products/index.html", page_products(lang))
        for p in PRODUCTS:
            write(base + f"{p['id']}/index.html", page_product(lang, p))
        write(base + "about/index.html", page_about(lang))
        write(base + "support/index.html", page_support(lang))
        write(base + "privacy/index.html", page_privacy(lang))
        write(base + "terms/index.html", page_terms(lang))
        for kind in LEGAL:
            for pid in LEGAL[kind]:
                write(base + f"{kind}/{pid}/index.html", page_legal(lang, kind, pid))
                n += 1
        n += 10
    write("404.html", page_404())
    write("sitemap.xml", sitemap())
    # Data for tools/og.html, so the share images use the same names and lines as the pages.
    og = {p["id"]: {"tint": p["tint"], "soft": p["soft"], "live": p["status"] == "live",
                    "shot": f'/assets/img/{p["id"]}-{{lang}}-1.webp' if p.get("shots_by_lang") else f'/assets/img/{p["id"]}-shot-1.webp',
                    **{lang: {"name": p[lang]["name"], "cat": p[lang]["cat"], "tagline": p[lang]["tagline"],
                              "foot": T[lang]["on_play"] if p["status"] == "live" else T[lang]["soon"]} for lang in LANGS}}
          for p in PRODUCTS}
    write("tools/og-data.json", json.dumps(og, ensure_ascii=False, indent=1))
    print(f"built {n + 1} pages and sitemap.xml")


if __name__ == "__main__":
    main()
