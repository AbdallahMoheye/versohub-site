---
version: 2
name: VersoHub
description: "VersoHub's design language: light, minimal, premium technology. White and off-white surfaces, near-black ink, one restrained blue accent, hairline borders and soft shadows. Each product keeps its own colour inside the shared system. Arabic-first and fully bidirectional. Source of truth: assets/site.css."

colors:
  bg: "#ffffff"            # page background
  bg-alt: "#f7f8fa"        # alternating sections, page heroes
  bg-sunk: "#f2f4f7"       # chips, hover fills
  ink: "#111827"           # headings, primary buttons, dark CTA band
  ink-2: "#344054"         # strong secondary text
  muted: "#667085"         # body copy on cards, captions (4.5:1+ on bg and bg-alt)
  line: "#eaecf0"          # default border
  line-2: "#d0d5dd"        # emphasised border, secondary buttons
  accent: "#2563eb"        # links, focus ring, kicker, the "Hub" in the wordmark
  accent-soft: "#eff4ff"   # icon wells outside product context

product-colours:           # --tint (text/icons, AA on white) and --soft (panel wash)
  masroof:     { tint: "#1f7a5c", soft: "#eaf6f1" }
  sirr:        { tint: "#5b3fd6", soft: "#f1eefe" }
  ishtirakati: { tint: "#0f766e", soft: "#fff6e5" }
  curadex:     { tint: "#11805f", soft: "#e8f5ef" }
  darsi:       { tint: "#5b43c4", soft: "#f0edfc" }

typography:
  families:
    latin: "Inter (variable), self-hosted"
    arabic: "IBM Plex Sans Arabic (400/500/600/700), self-hosted"
    rule: "English pages list Inter first, Arabic pages Plex Arabic first. Never load fonts from a CDN."
  display: "clamp(2.5rem → 4.5rem), 700, line-height 1.04, tracking -0.035em (Arabic: 0, line-height 1.25)"
  h1: "clamp(2.25rem → 3.75rem)"
  h2: "clamp(1.75rem → 2.75rem)"
  h3: "1.125rem"
  lead: "clamp(1.0625rem → 1.25rem), muted"
  body: "16px mobile, 17px from 600px; line-height 1.65 Latin / 1.8 Arabic"
  kicker: "13px, 600, uppercase, 0.08em tracking, accent or product tint (Arabic: 15px, no uppercase, no tracking)"

spacing: "4px base: 4 8 12 16 20 24 32 40 48 64 96 128. Sections clamp(64px → 112px). Container 1200px + fluid gutter 20–32px."
radius: { xs: 6px, sm: 10px (buttons, inputs), md: 14px, lg: 20px (cards), xl: 28px (panels, product cards), pill: 999px, app-icon: 23% }
elevation:
  xs: "0 1px 2px rgba(16,24,40,.05)"
  sm: "0 1px 3px rgba(16,24,40,.07), 0 1px 2px rgba(16,24,40,.04)"
  md: "0 12px 24px -10px rgba(16,24,40,.12), 0 4px 8px -4px rgba(16,24,40,.05)"
  lg: "0 40px 80px -32px rgba(16,24,40,.22), 0 12px 24px -12px rgba(16,24,40,.08)"
breakpoints: { sm: 600px, md: 760px, nav: 860px, lg: 1000px, xl: 1100px }
motion:
  ease: "cubic-bezier(.2,.7,.2,1)"
  hover: "cards lift 3–4px with a larger shadow; buttons darken; arrows nudge 3px"
  reveal: "fade + 14px rise, 0.7s, once, via IntersectionObserver"
  page: "cross-document View Transitions (220ms) where supported"
  reduced-motion: "all transitions, reveals and view transitions off"
---

## Principles

VersoHub should read as an established product company: calm, precise and trustworthy. Space, type and alignment do the work; colour is rare and meaningful.

- **One accent.** Blue `#2563eb` is for links, focus and small highlights. Primary buttons are ink, not blue.
- **Products keep their identity.** Each product page and card sets `--tint` and `--soft` from the app's icon, so its kicker, checks, icon wells and panels carry its colour while layout, type and spacing stay shared.
- **Real content only.** Real app icons and store screenshots, facts from store listings, READMEs and privacy policies. No invented ratings, numbers, testimonials or company details.

## Layout

- Logical properties only (`margin-inline`, `inset-inline-start`, `text-align: start`). Directional icons get `.flip`.
- Arabic at `/` (`dir="rtl"`), English at `/en/` (`dir="ltr"`); every page has `hreflang` alternates and a language switch.
- Mobile first. Cards become denser under 640px (icon beside title). Navigation collapses into a panel under 860px; without JS the links stay visible.

## Components

Header (sticky, translucent white, hairline once scrolled) · Brand (mark + "Verso**Hub**", always LTR) · Buttons (primary ink, secondary outlined, ghost) · Store button (ink, "Get it on / Google Play"; no Play logo) · Chip ("Coming soon" in amber) · Eco tile (hero ecosystem grid) · Product card (tinted wash, icon, tagline, three checks, whole card clickable) · Product row (products index) · Feature card · Steps · Access panel (CTA + good-to-know + support) · Mini card · CTA band (ink) · Support table (stacks on mobile) · Policy list · Footer (four columns → two).

## Accessibility & performance

Skip link, visible 2px focus ring, `aria-current` in nav, `aria-expanded` and Escape-to-close on the menu, alt text on content images (`alt=""` on decorative icons beside a visible name), contrast AA. No third-party requests; fonts preloaded per language; images WebP with width/height; below-the-fold images lazy.


## Brand B: ecosystem in depth (December 2026)

- **Devices.** `.device` draws a phone around a real app screen. Screens live in `assets/img/screens/` and are cropped from the apps' own Google Play graphics (Masroof's are full screenshots); Curadex's come from curadex.app. Never draw or mock a screen.
- **Per-app personality.** Each app has `tint` (text accents), `soft` (wash), `glow` (the light behind its phones) and `deep` in `content.LOOK`.
- **Home.** Hero headline with the last word in the four-app gradient, a stage of four phones with glass tags, a numbered band linking to each product, then one chapter per product.
- **Product pages.** Two layered screens (`duo`) in the hero, visible on phones too, plus "who it is for".
- **Motion.** Phones rise on load (transform only, so LCP is not delayed); all motion stops under `prefers-reduced-motion`.
