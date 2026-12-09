---
type: Design System Specification
title: Typography, Responsive Grid & UI Component System
description: Specification of global vs. local font families, heading/body scales, Elementor v3/v4 layout containers, breakpoints, and UI widget styling across beerjudgemobile.com.
resource: site/pages/0858-elementor-858/elementor.json
tags: [typography, fonts, layout, breakpoints, buttons, cards, elementor-v4]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T12:12:00-08:00
---

# Typography, Responsive Grid & UI Component System

## 1. Font Families — Global Kit vs. Per-Page Reality

Although `Default Kit` (`#7`) declares **`Roboto Slab`** for all four global typography slots, newer 2026 pages override `typography_typography: "custom"` on every widget, resulting in **four distinct font pairings** across live URLs:

| Scope / Era | Heading Font | Body / UI Font | Accent / Specialty Font | Pages Using This Pairing |
| :--- | :--- | :--- | :--- | :--- |
| **Global Kit Default (`#7`)** | `Roboto Slab` (`600`) | `Roboto Slab` (`400`) | `Roboto Slab` (`500`) | Global fallback + Footer (`#110` headings). |
| **2026 Live Homepage (`#858`) & A/B Draft (`#1149`)** | **`Montserrat`** (`700`–`800`) | **`Roboto`** (`400`, `700` nav btn) | `Montserrat` (`600`–`700` uppercase eyebrows & pill CTAs) | `/` (`Homev2` `#858`), `?page_id=1149`. |
| **2026 Elementor v4 Atomic (`#534`)** | **`Montserrat`** (`700`–`800`) | **`Open Sans`** (`400`) | `Montserrat` (form labels & submit button) | `/beta-sign-up/` (`#534`). |
| **2024–2025 Inner Pages & Blog Posts** | **`Vollkorn`** (serif hero `H2`) & **`Roboto Slab`** | **`Roboto Slab`** (`400`) & **`Heebo`** (`400` accordions/lists) | `Mrs Saint Delafield` (script accent on `#59`), `Source Sans Pro` (post meta) | `/faq/` (`#53`), `/contact/` (`#59`), `/privacy-policy/` (`#3`), `/terms-of-service/` (`#729`), `/confirmation/` (`#575`), Resources (`#528`, `#530`, `#889`), Posts (`#976`, `#985`), Footer (`#110` links). |
| **QR Deep-Link Router (`#1008`)** | **`Arial, sans-serif`** (`bold`) | **`Arial, sans-serif`** | — | `/app-download/` (`#1008`). |

---

## 2. Active Homepage (`#858` `Homev2`) Type Scale

| Element Role | Tag | Font Family | Weight | Desktop Size | Line Height (Desktop) | Tablet Line-Height Quirk | Letter Spacing / Case |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **Hero Title & Final CTA** | `h1` / `h2` | `Montserrat` | `800` (ExtraBold) | `3.5 rem` (`56px`) | `1.15 em` / `1.20 em` | ⚠️ `0.9775 em` / `1.02 em` | Normal |
| **Section Heading** | `h2` | `Montserrat` | `800` (ExtraBold) | `2.5 rem` (`40px`) | Default | Default | Normal |
| **Feature Card Title** | `h3` | `Montserrat` | `700` (Bold) | `1.4 rem` (`22.4px`) | Default | Default | Normal |
| **Section Eyebrow** | `span` | `Montserrat` | `700` (Bold) | `0.9 rem` (`14.4px`) | Default | Default | `3px` (`2.55px` tablet) · `UPPERCASE` |
| **Hero & Final CTA Lead** | `p` | `Roboto` | `400` (Regular) | `1.25 rem` (`20px`) | `1.60 em` | `1.36 em` | Normal |
| **Section Subtitle** | `p` | `Roboto` | `400` (Regular) | `1.10 rem` (`17.6px`) | `1.60 em` | `1.36 em` | Normal |
| **Feature Card Body** | `p` | `Roboto` | `400` (Regular) | `1.00 rem` (`16px`) | `1.50 em` | `1.275 em` | Normal |
| **Primary Pill CTA** | `a` | `Montserrat` | `700` (Bold) | `1.20–1.30 rem` | `1.0 em` | — | `UPPERCASE` (on Final CTA) |
| **Header Nav Button** | `a` | `Roboto` | `700` (Bold) | `0.85 rem` (`13.6px`) | `1.0 em` | — | `0.5px` · `UPPERCASE` |

> [!WARNING]
> **Tablet Line-Height Compression Bug on `#858`**: Whoever generated `Homev2` auto-scaled tablet metrics by `0.85×`—including unitless `em` line-heights (`1.15em → 0.9775em` on Hero `H1` and `1.5em → 1.275em` on body text). Because `em` is already relative to font size, `0.9775em` causes multi-line `H1` ascenders/descenders to collide on iPad/tablet viewports (`768px–1024px`). Remove `typography_line_height_tablet` overrides when refreshing `#858`.

---

## 3. Breakpoints, Containers & Four Builder Generations

### 3.1 Global Breakpoints (`Default Kit #7`)
* **Mobile**: `< 768px`
* **Tablet (`viewport_md`)**: `768px – 1024px`
* **Desktop (`viewport_lg`)**: `>= 1025px`
* **Standard Max Content Widths**:
  * `1200px` — `Homev2` (`#858`) Hero inner row & App Features container; Footer (`#110`) inner row.
  * `1170px` — Footer (`#110`) outer wrapper & copyright bar; 2024 Elementor sections.
  * `1300px` — Global Header (`#9`) shell.
  * `800px` — `Homev2` (`#858`) centered Final CTA column (`container_lu5pizkxo`).
  * `600px` — `/app-download/` (`#1008`) centered HTML table.

### 3.2 Four Co-Existing Page Builder Architectures

 When editing pages in Git (`site/pages/<id>-<slug>/`), always match the architecture used by that page:

1. **Generation 1 — Legacy Elementor v3 `section` / `column` + `jkit_*` (`2024–2025`)**:
   * **Used by**: Global Header (`#9`), Global Footer (`#110`), `FAQ` (`#53`), `Contact` (`#59`), `Privacy Policy` (`#3`), `Terms` (`#729`), `Confirmed` (`#575`), Resources (`#528`, `#530`, `#889`), old `Home` (`#15`), and Blog Posts (`#976`, `#985`).
   * **Characteristics**: Uses `"elType": "section"` -> `"elType": "column"` -> `"elType": "widget"`, plus third-party **Jeg Elementor Kit** widgets (`jkit_accordion`, `jkit_icon_box`, `jkit_nav_menu`, `jkit_video_button`, `jkit_heading`) and **JetSticky** section attributes (`jet_sticky_*`).
2. **Generation 2 — Modern Elementor Flexbox & CSS Grid `container` (`Aug–Sep 2026`)**:
   * **Used by**: Live Homepage `Homev2` (`#858`) and draft `Homev2 - A/B Test` (`#1149`).
   * **Characteristics**: Clean `"elType": "container"` (`flex_direction: row|column` or `container_type: "grid"`), zero `jkit_*` or `jet_sticky_*` bloat, `rem`-based spacing (`padding: 5rem–8rem 2rem`, `flex_gap: 1.5rem–2.5rem`). Note: on `#858`, the 3-card feature grid (`container_aqnei8wjb`) sets `"grid_column": 1` on each child card rather than `grid_columns_grid: 3`—verify 3-column desktop vs. 1-column mobile rendering during refresh.
3. **Generation 3 — Elementor v4 Atomic Elements (`Sep 2026`)**:
   * **Used by**: `Beta Sign Up` (`#534`).
   * **Characteristics**: Uses Elementor 4.x atomic schema (`"elType": "e-flexbox"`, `"widgetType": "e-heading"`, `"widgetType": "e-paragraph"`) with typed value objects (`{"$$type": "size", "value": {"size": 3, "unit": "rem"}}`) and `styles.<classId>.variants` arrays instead of legacy `settings` keys.
4. **Generation 4 — Raw WordPress Gutenberg / Custom HTML**:
   * **Used by**: `/app-download/` (`#1008` — Elementor wrapper around a single `widget:html` block mirrored in `content.html`), `/legal-and-affliations/` (`#532` — classic WP HTML), and drafts `#989`, `#994`.

---

## 4. Core UI Component Recipes (Live `Homev2` `#858`)

* **Top Branding Bar (`container_ldgbaahxb`)**:
  * Full-width row, `justify-content: space-between`, `align-items: center`, `padding: 1.5rem 3rem`, `#FFFFFF` background, `1px solid #F4E9D3` bottom border.
  * Left: `BJM-Banner1-2.png` wordmark · Right: Compact square-cornered button (`border-radius: 4px`, `padding: 0.7rem 1.5rem`, `#E78455` fill -> `#627B72` hover, `#FFFFFF` `0.85rem` bold uppercase `Roboto`).
* **Primary Pill CTA Buttons (`#widget_dfkagf29j` & `#widget_a7v5s9o0d`)**:
  * Pill radius `50px`, generous padding (`18px 40px` Hero; `20px 48px` Final CTA), `Montserrat` `700` `1.2rem–1.3rem`.
  * Hero CTA: `#E78455` fill + `#F4E9D3` text + right arrow (`fas fa-arrow-down`), hover `#627B72`, shadow `0 8px 24px 0 rgba(45, 24, 7, 0.2)`.
  * Final CTA (on `#627B72` sage background): `#E78455` fill + `#2D1807` dark stout text, hover `#2D1807` fill + `#F4E9D3` text, shadow `0 8px 24px -4px #2D1807`.
* **Feature Cards (`container_jllm891yl`, `container_q5781an9w`, `container_8wcxps4g4`)**:
  * `#E7EBEB` fill, `1px solid #E7EBEB` border, `12px` border-radius, `padding: 2.5rem 2rem`, centered vertical stack.
  * Stacked circular FontAwesome icon (`view: "stacked"`, `32px` glyph, `#E78455` circle background + `#F4E9D3` icon color) + `Montserrat` `1.4rem` `H3` + `Roboto` `1.0rem` description in `#2D1807`.
* **Smartphone Mockup Frame (`#widget_4yzbb2406`)**:
  * `280px × 560px` (`1:2` aspect ratio, `object-fit: cover`), `12px solid #627B72` border, `40px` rounded corners simulating a phone bezel.
* **Inner-Page Hero Banner (`#3`, `#53`, `#59`, `#528`, `#530`, `#575`, `#729`)**:
  * Full-bleed section (`padding: 200px 0 140px` desktop, `160px 0 120px` tablet, `130px 10px 60px` mobile) with `happy-friends-group-drinking-beer-at-brewery-bar-outdoors.jpg` (`cover`, Ken Burns enabled) + `0.65` dark overlay (`#0D1301D1`) and centered white `Vollkorn` `H2` title.
