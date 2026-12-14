---
version: 1
name: VersoHub
description: "VersoHub's design language: a calm, dark product-studio look. A near-black green canvas lit by soft teal and violet glows, hairline borders instead of heavy boxes, glassy cards that lift on hover, and one bright mint accent for actions. Arabic-first and fully bidirectional: every layout mirrors for RTL. Source of truth: versohub.net (assets/site.css)."

colors:
  canvas: "#070b0a"          # page background
  canvas-raised: "#0b1110"   # cards, panels
  canvas-hover: "#0f1615"    # card hover: one step up the surface ladder
  surface: "rgba(255,255,255,0.035)"    # subtle fill on canvas
  surface-strong: "rgba(255,255,255,0.06)"  # hover fill
  hairline: "rgba(255,255,255,0.08)"    # default border
  hairline-strong: "rgba(255,255,255,0.14)"  # emphasised border, inputs
  ink: "#eef4f2"             # headings, primary text
  ink-muted: "#a3b3ae"       # body copy, descriptions
  ink-subtle: "#71817c"      # captions, footer, meta
  accent: "#2ee6b0"          # mint: actions, links, focus, checks
  accent-deep: "#17a88a"     # accent in gradients and glows
  violet: "#8b6cff"          # secondary glow, Sirr tint
  amber: "#ffc857"           # Ishtirakati tint
  on-accent: "#03140f"       # text on mint buttons

app-tints:                   # each app's card glow, border-on-hover and check marks (RGB)
  masroof: "46, 230, 176"
  sirr: "139, 108, 255"
  ishtirakati: "255, 200, 87"
  curadex: "64, 196, 150"

gradients:
  headline: "linear-gradient(100deg, #f4fffb 10%, #2ee6b0 55%, #9d86ff 100%)"   # text fill for the key phrase of an H1 only
  primary-button: "linear-gradient(180deg, #3cf0bd, #1fc79a)"
  mark: "linear-gradient(135deg, #2ee6b0, #18a98c 55%, #7b5cff)"               # logo V
  aura: "radial teal (rgba(23,168,138,.55)) top-end + radial violet (rgba(139,108,255,.35)) start, blur 90px"

typography:
  families:
    arabic: "IBM Plex Sans Arabic (400, 500, 600, 700), self-hosted"
    latin: "Inter (variable 100–900), self-hosted"
    rule: "Arabic pages list Plex Arabic first; English pages list Inter first. Never load fonts from a third-party CDN."
  display:   { size: "clamp(40px, 6.2vw, 72px)", weight: 700, lineHeight: 1.2, letterSpacing: "-0.02em (0 in Arabic, lineHeight 1.4)" }
  h2:        { size: "clamp(30px, 4vw, 46px)", weight: 700, lineHeight: 1.2 }
  h3:        { size: "18–22px", weight: 700 }
  lead:      { size: "clamp(17px, 1.6vw, 20px)", weight: 400, color: ink-muted }
  body:      { size: "17px (16px under 560px)", weight: 400, lineHeight: "1.65 Latin / 1.8 Arabic" }
  small:     { size: "13.5–15px", color: ink-subtle }
  kicker:    { size: "13px", weight: 600, transform: uppercase, letterSpacing: "0.12em", color: accent, note: "Arabic: 14px, no uppercase, no tracking" }

rounded:
  sm: 10px      # inputs, small buttons, icon wells
  md: 16px      # small cards, menus
  lg: 20px      # product cards
  xl: 24px      # feature panels (spotlight, contact)
  button: 12px
  pill: 999px   # tags, language switch
  app-icon: "25% of the icon size (e.g. 16px on 64px)"

spacing:
  unit: 4px
  section: "96px vertical (64px on mobile)"
  card-padding: "30px (24px on mobile)"
  grid-gap: 20px
  container: "1160px max, 20px side margins"

elevation:
  card: "inset 0 1px 0 rgba(255,255,255,.04) (no drop shadow: depth comes from the surface ladder)"
  card-hover: "background steps to canvas-hover, border to the tint at 35%, inset top highlight"
  floating: "0 20px 40px -20px rgba(0,0,0,.8), only for the hero icon tiles"
  primary-button: "0 10px 30px -10px rgba(46,230,176,.6), inset 0 1px 0 rgba(255,255,255,.4)"

motion:
  ease: "cubic-bezier(.2, .7, .2, 1)"
  hover-lift: "translateY(-2px) buttons, -3px cards, 0.25–0.35s"
  reveal: "fade + 18px rise on scroll, 0.8s, once"
  ambient: "slow float (7s) on hero tiles, slow conic glow spin (24s)"
  reduced-motion: "all animation and transitions off when prefers-reduced-motion is set"
---

## Overview

VersoHub is a small independent studio that makes everyday apps (home budget, passwords, subscriptions, family health). The look should feel **calm, premium and trustworthy**, closer to Linear or Raycast than to a template: a dark canvas, lots of air, thin borders, and colour used as light rather than as paint. Colour comes from the apps themselves: mint for actions, and each app's own tint for its card.

Arabic is the first language, not a translation. Every page must work right-to-left first and mirror cleanly to left-to-right.

## Colors

- **Canvas** `#070b0a` everywhere; raise cards to `#0b1110`. No light theme for now.
- **Mint** `#2ee6b0` is the only accent for interactive things: primary buttons, focus rings, check marks, the "Hub" in the wordmark. Do not use it for large fills.
- **Glows** (teal, violet) sit behind content as blurred radial gradients, never as solid shapes.
- **Text** uses three steps only: ink, ink-muted, ink-subtle. Keep body copy on ink-muted for comfort.
- **App tints** colour only that app's card glow, hover border, status pill and check icons.

## Typography

- Arabic: IBM Plex Sans Arabic. Latin and numbers in Latin context: Inter. Both self-hosted as woff2 with `font-display: swap`; preload the heading weight of the page's main language.
- One H1 per page. Its key phrase may use the headline gradient; nothing else gets gradient text.
- Arabic headings: no negative letter-spacing, line-height 1.4. Kickers in Arabic are never uppercase or tracked.
- Wrap Latin snippets inside Arabic text (emails, `AES-256-GCM`, domain names) in `<span class="ltr">` so they don't scramble.

## Layout

- Container 1160px, centred. Sections 96px apart. Two-column grids collapse to one column under 860px; the hero and feature panels stack under 980px.
- **Logical properties only**: `margin-inline`, `padding-inline`, `inset-inline-start/end`, `text-align: start`. Never `left`/`right` for layout. Directional icons (arrows) get the `.flip` class so they point the right way in RTL.
- Language: Arabic at `/` (`lang="ar" dir="rtl"`), English at `/en/` (`lang="en" dir="ltr"`), with `hreflang` alternates and a language switch in the nav.

## Components

- **Nav**: sticky, transparent at the top, frosted (`blur 16px`, canvas at 72%) with a hairline once scrolled. Wordmark: mark + "Verso" + mint "Hub", always LTR. On mobile, links collapse into a dropdown panel behind a menu button.
- **Buttons**: primary = mint gradient, dark text, 48px tall, 12px radius; ghost = surface fill + strong hairline. Both lift 2px on hover. Small variant 40px.
- **Store button**: white, dark text, "Get it on / Google Play" in two lines, download icon. Do not draw the Google Play logo.
- **Product card**: 20px radius, tint glow in the top end corner, app icon 64px, name + category, optional status pill (e.g. "Coming soon"), one-line description, three check-mark points, actions at the bottom (store button, website, privacy link).
- **Pillars**: three equal cells separated by 1px hairlines inside one rounded frame.
- **Feature panel (spotlight)**: 24px radius, two glows in opposite corners, copy on one side and a horizontal snap-scrolling strip of real screenshots on the other.
- **Info card**: surface fill, mint icon well (42px, 12px radius), title, muted text.
- **Contact panel**: centred, mint-tinted glow from the top, big primary mailto button, a hairline-separated note underneath.
- **Footer**: four columns (brand, products, privacy policies, company), collapsing to two and then one.

## Content rules

- Use only real facts: features that exist in the app, real store screenshots, real links. **No invented ratings, download counts, testimonials or statistics.**
- Voice: warm, short, plain. Arabic copy is Egyptian colloquial, as in the apps ("بتخلّي", "شوف", "تواصل معانا").
- Every app mention links to its privacy policy.
- Brand line: "Technology that makes everyday life simpler." / «تكنولوجيا بتخلّي حياتك أبسط.»

## Accessibility & performance

- Skip link, visible mint focus ring, `aria-expanded` on the menu button, alt text on content images (decorative ones get `alt=""`).
- Contrast: ink-muted on canvas is the lowest allowed for body text.
- No third-party requests (fonts, analytics, CDNs). Images as WebP with width/height set; lazy-load below the fold.
- Target Lighthouse 90+ on all four categories, mobile and desktop.

## Do / Don't

- Do let space and thin lines do the work; keep one accent colour.
- Do test every page in both Arabic and English, desktop and 390px mobile.
- Do build depth from the surface ladder (canvas → raised → hover) and hairlines, not from drop shadows.
- Don't use stock illustrations, emoji as icons, heavy drop shadows, or solid colour blocks.
- Don't hard-code left/right, and don't mix Arabic and Latin in one run without isolating the Latin part.
