---
type: Design System Specification
title: Color Palette, Global Tokens & Cross-Platform Alignment
description: Complete inventory of Elementor Default Kit (#7) global color tokens, crest-derived brand colors, legacy template colors, and alignment with the beerjudgemobilev1 mobile app palette.
resource: site/templates/0007-default-kit/meta.json
tags: [colors, palette, tokens, elementor-kit, wcag, brand]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T12:12:00-08:00
---

# Color Palette, Global Tokens & Cross-Platform Alignment

The visual palette of **`https://beerjudgemobile.com`** is anchored by Elementor's **`Default Kit` (`#7`)** (`site/templates/0007-default-kit/meta.json`, last updated `2026-08-10`), whose custom colors were sampled directly from the official **Beer Judge Mobile Bottle-Cap Crest** (`site/media/uploads/2024/04/cropped-Logo-Circle-New.png`) and **Horizontal Scales Wordmark** (`site/media/uploads/2024/11/BJM-Banner1-2.png`).

Because pages were built across three waves (`Mar–Nov 2024`, `Jan–Apr 2025`, and `Aug–Sep 2026`), several inner pages and legacy templates also contain hardcoded hex/rgba colors outside the Global Kit.

---

## 1. Elementor Global Color Tokens (`Default Kit #7`)

Defined in `_elementor_page_settings.system_colors` and `_elementor_page_settings.custom_colors` and referenced across Elementor JSON via `"globals/colors?id=<token>"`:

### 1.1 System Colors (`system_colors`)

| Token ID | Kit Label | Hex | Swatch Role & Live Usage |
| :--- | :--- | :---: | :--- |
| `primary` | `Primary` | `#000000` | Pure black; default heading fallback on older 2024–2025 Elementor v3 pages (`#15`, `#53`, `#59`, `#528`, `#530`, `#575`, `#729`). |
| `secondary` | `Secondary` | `#000000` | Pure black; secondary widget fallback on 2024 templates. |
| `text` | `Text` | `#000000` | Pure black; default body text fallback on 2024–2025 inner pages. |
| **`accent`** | **`Accent`** | **`#E78455`** | **Copper / Terracotta Amber** (sampled from bottle-cap rim). Primary CTA button fills, `"SMART EVALUATION TOOLS"` eyebrow text, stacked feature-icon circles, and footer chevron/social icon accents. |

### 1.2 Custom Brand Colors (`custom_colors`) — The "Craft Malt & Hop" Palette

> [!NOTE]
> Every custom color in `Default Kit #7` is still named `"New Item #1"`–`"New Item #6"` in Elementor (`#2` was deleted). Renaming these labels in `meta.json` (without changing their `_id` keys!) is safe and will make Elementor's editor self-documenting.

| Token ID | Current Kit Label | Recommended Semantic Name | Hex | Brand Origin & Live Usage on `Homev2` (`#858`) & `Beta Sign Up` (`#534`) |
| :--- | :--- | :--- | :---: | :--- |
| `e9fa657` | `New Item #1` | **Surface White** | `#FFFFFF` | Top `"Branding Header"` bar background, nav `"DOWNLOAD"` button text, and Footer (`#110`) headings/links. |
| `70d050b` | `New Item #3` | **Hop Sage Green** | `#627B72` | Sampled from crest hop bines & Aug 2026 app pills. Used for `Homev2` Final CTA section background (`container_kqgjspd06`), smartphone mockup `12px` border (`widget_4yzbb2406`), and primary button hover fill. |
| `ef79954` | `New Item #4` | **Warm Malt Cream** | `#F4E9D3` | Sampled from crest interior & wordmark fill. Primary canvas background for `Homev2` Hero & App Features sections, header `1px` bottom border, pill button text, and stacked icon foregrounds. |
| `3c98634` | `New Item #5` | **Cool Mist Gray** | `#E7EBEB` | Feature card surface fill & `1px` border on `Homev2` (`QR Code Printing`, `Instant AI Feedback`, `Recipe Perfection`), Final CTA subtitle text, and `Contact` (`#59`) input/card surfaces. |
| `b6f3a24` | `New Item #6` | **Roasted Stout Brown** | `#2D1807` | Sampled from crest banner ribbon & dark espresso app bar. Primary ink color for `H1`–`H3` headings, body copy on cream/mist backgrounds, Final CTA button text/hover fill, and button drop shadows (`rgba(45, 24, 7, 0.2)`). |

---

## 2. Page-Specific & Legacy Hardcoded Colors Across the Site

Outside `Default Kit #7`, four distinct color groups appear in page/template JSON and HTML:

### A. Active Global Footer (`#110` `footer-2`) — Dark Brewhouse Charcoal
* `#0C0C0C` — Full-width footer section background (`#1dbc4554`).
* `#242424` — `1px` top divider line above copyright bar (`#2281a566`).
* `#FFFFFF` / `globals/colors?id=e9fa657` — `"Quick Links"`, `"Contact Us"`, link labels, and copyright text.
* `#E78455` / `globals/colors?id=accent` — Right-angle list chevrons, envelope/Facebook/Instagram icons, and link hover color.
* `#A4A4A4` — Muted gray secondary footer text editor color.

### B. Published Inner Pages (`#3`, `#53`, `#59`, `#528`, `#530`, `#575`, `#729`) & Blog Posts (`#976`, `#985`)
* `#0D1301D1` (`rgba(13, 19, 1, 0.82)`) + `rgba(0,0,0,0.5)` — Dark forest/stout overlay over the stock hero photo (`happy-friends-group-drinking-beer-at-brewery-bar-outdoors.jpg`) at the top of inner pages and blog posts.
* `#FFFFFF` — Centered white `H2` hero banner title (`Vollkorn` serif) and main content body background.
* `#10233B` — Dark navy accent on `Contact` (`#59`) social/icon boxes.
* `#F2295B` — **47 occurrences across 2024–2025 pages & templates**: Elementor / JetSticky's stock magenta default (`jet_sticky_section_sticky_background_color_b: "#f2295b"`). Inactive unless sticky gradients are toggled on, except where inherited by unstyled starter-kit widgets.

### C. `/app-download/` QR Deep-Link Router (`#1008` `content.html`)
* `#FFFFFF` (`#fff`) — Centered `600px` table background.
* `#000000` (`#000`) — Heading & subheader text.
* `#D28A5C` — `"Open App Now"` button fill (warm copper, slightly lighter/muted vs. `#E78455`) with `0 2px 5px rgba(0,0,0,0.2)` shadow.
* `#0056B3` — `"Open App Now"` `:hover` color (generic Bootstrap blue — off-brand vs. Hop Sage `#627B72` or Stout `#2D1807`).

### D. Unpublished Drafts & Unused 2024 Starter-Kit Templates
* **`Homev2 - A/B Test` (`#1149`, `draft`)**: Introduces an experimental **Ocean Teal Gradient** (`linear-gradient(135deg, #028090 0%, #00A896 100%)`) alongside `#F4E9D3` cream and `rgba(231, 132, 85, 0.12)` tinted copper badges.
* **Unused March 2024 Theme-Kit Templates (`#40` Home, `#54` FAQ, `#62` Contact, `#129` About Us)**: Retain third-party brewery template colors (`#1C1B1F` charcoal, `#F3C037` / `#FCBC45` / `#FF7F00` golden yellow-orange, `#B8EA3F` lime, `#7FC6A4` mint) and broken global color IDs (`cccc4ad`, `af1e197`, `723681b`, `7482b76`) that no longer exist in `Default Kit #7`.

---

## 3. Contrast & Cross-Platform Alignment (`beerjudgemobile.com` vs. `beerjudgemobilev1`)

Comparing the website's `Default Kit #7` against the shipping **`beerjudgemobilev1` (v1.0.22)** WCAG 2.1 AA/AAA mobile app tokens (`lib/flutter_flow/flutter_flow_theme.dart`):

| Semantic Role | Website (`beerjudgemobile.com`) | Mobile App (`beerjudgemobilev1`) | WCAG Contrast / Alignment Notes |
| :--- | :--- | :--- | :--- |
| **Primary Brand Copper** | `#E78455` (`accent`) | `#BE4B18` (`primary` light) / `#F49D6B` (on dark) | ⚠️ **Accessibility Gap on Website**: `#E78455` with `#FFFFFF` or `#F4E9D3` button text yields ~`2.6:1`–`2.9:1` contrast (below WCAG AA `4.5:1` for normal text). Pairing `#E78455` with dark `#2D1807` text (as done on `Homev2` Final CTA `#widget_a7v5s9o0d`, `5.9:1`) or darkening button fills toward `#BE4B18` (`4.99:1` with white) passes WCAG AA. |
| **Dark Espresso / Stout** | `#2D1807` (`b6f3a24`) | `#332211` (headers) / `#1C1917` (`primaryText`) | ✅ **Aligned**: `#2D1807` on `#F4E9D3` (`12.8:1`) and `#E7EBEB` (`13.4:1`) achieves **WCAG AAA** readability. |
| **Warm Cream / Parchment** | `#F4E9D3` (`ef79954`) | `#FDF1E6` (cream pills / warm surfaces) | ✅ **Aligned**: Website uses a slightly richer malt-parchment tone matching the crest illustration. |
| **Secondary Hop Sage** | `#627B72` (`70d050b`) | `#3D6155` (`secondary` AA) | ⚠️ **Mild Contrast Check**: `#F4E9D3` text on `#627B72` (`container_kqgjspd06` Final CTA) yields ~`3.8:1` (passes AA Large Text `3.0:1` for the `3.5rem` heading, borderline for `1.25rem` body copy; darkening sage slightly toward `#3D6155` raises body text above `5.5:1` AA). |
| **Card / Neutral Mist** | `#E7EBEB` (`3c98634`) | `#F5F2EF` / `#FFFFFF` | ✅ **Clean**: Crisp card separation against `#F4E9D3` cream canvas. |
