---
type: Architecture Component
title: WordPress Theme, Header/Footer Templates & Media Library
description: Reference for Hello Elementor theme settings, Theme Builder header/footer behavior, all 20 Elementor library templates, navigation menus, and the 104-item media asset catalog.
resource: site/templates/
tags: [hello-elementor, header, footer, templates, menus, logos, screenshots, media]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T12:12:00-08:00
---

# WordPress Theme, Header/Footer Templates & Media Library

## 1. WordPress Core & `Hello Elementor` Settings (`site/settings.json`)

* **Active Theme**: `Hello Elementor` (lightweight unstyled starter theme delegating layout to Elementor Pro Theme Builder).
* **Site Title**: `"Beer Judge Mobile"`
* **Site Tagline (`description`)**: `"Elevate your homebrewing with the Beer Judge Mobile App. Print QR codes for your brews, scan for instant AI-guided feedback, and perfect your recipes today!"` *(Note: legacy `"AI-guided feedback"` phrasing — update alongside Homepage refresh).*
* **Front Page Routing**: `show_on_front: "page"`, **`page_on_front: 858`** (`Homev2`), `page_for_posts: 0` (no dedicated blog archive page assigned).
* **Favicon (`site_icon`)**: Media `#485` (`cropped-Logo-Circle-New.png`, `512×512` bottle-cap crest). `site_logo` is `null`.
* **Page Title Selector**: `h1.entry-title` — because `hello_elementor_settings_page_title` is empty (`""`), any page using the default template without `_elementor_page_settings.hide_title = "yes"` renders WordPress's raw page title above Elementor content (which is why `<h1>Homev2</h1>` currently leaks into the DOM on `/`).
* **WordPress Navigation Menu (`site/menus/menus.json`)**:
  * Single menu **`Main Menu` (`id: 5`, `slug: main-menu`)** containing **only 1 item**: `Faq` (`#638` -> `https://beerjudgemobile.com/faq/`).

---

## 2. Global Header vs. Global Footer Behavior

### 2.1 Global Header (`#9` `header-2`) — Empty Transparent Shell!
> [!IMPORTANT]
> **Why Inner Pages Have No Top Navbar**: Active Theme Builder Header `#9` (`site/templates/0009-header-2/elementor.json`, `elementor_template_type: "header"`) consists of a `full_width` transparent section (`.Custom-Header { position: absolute; z-index: 2; width: 100%; }`) with **three completely empty columns (`elements: []`)** and a faint `1px` bottom hairline (`#FFFFFF26`).
> * **`Homev2` (`#858`)** works around this by embedding its own inline `"Branding Header"` container (`container_ldgbaahxb`) at the top of the page.
> * **All other published pages** (`FAQ`, `Contact`, `Privacy Policy`, `Terms`, `Resources`) render **zero top logo or navigation bar**, relying solely on the Global Footer (`#110`) at the bottom of the page for navigation!
> * Moving or replicating the `"Branding Header"` into Theme Builder Header `#9` (with logo -> `/` + nav links + dual-store CTA) will restore consistent site-wide navigation across every page.

### 2.2 Global Footer (`#110` `footer-2`) — Active Site-Wide Dark Footer
`site/templates/0110-footer-2/elementor.json` (`elementor_template_type: "footer"`, background `#0C0C0C`) renders at the bottom of all standard pages (`template: ""` or `elementor_header_footer`):

* **Column 1 (`3%` spacer)** — Empty desktop left gutter.
* **Column 2 (`60%` width) — `"Quick Links"` (`H4`, `Roboto Slab`, `#FFFFFF`)**:
  1. `Faqs` -> `https://beerjudgemobile.com/index.php/faq/` *(uses legacy `/index.php/faq/` path; resolves to `#53` `/faq/`)*
  2. `Beer Evaluation Resources` -> `https://beerjudgemobile.com/beer-evaluation-resources/` (`#889`)
  3. `How to Brew Resources` -> `https://beerjudgemobile.com/how-to-brew-resources` (`#528`)
  4. `Home Brew Competition Resources` -> `https://beerjudgemobile.com/home-brew-competition-resources` (`#530`)
  5. `Legal` -> `https://beerjudgemobile.com/legal-and-affliations` (`#532`)
  *(Note: Privacy Policy `#3`, Terms of Service `#729`, and Contact `#59` are currently missing from Quick Links!)*
* **Column 3 (`34%` width) — `"Contact Us"` (`H4`, `Roboto Slab`, `#FFFFFF`)**:
  * `info@beerjudgemobile.com` (`jki-envelope-open` icon, unlinked text — can be upgraded to `mailto:info@beerjudgemobile.com`)
  * `Facebook` -> `https://www.facebook.com/people/Beer-Judge-Mobile/61568354198307/`
  * `Instagram` -> `https://www.instagram.com/beerjudgemobile/`
  *(Opportunity: Add `@beer-iq` YouTube channel link once intro videos go live.)*
* **Bottom Bar (`#2281a566`, `1px solid #242424` top border)**:
  * Right-aligned text: `"Copyright © 2024. All Rights Reserved."` *(ready to update to `2026`)*.

---

## 3. Complete Elementor Library Templates Catalog (`20` Items in `site/templates/`)

| ID | Directory | `el_template_type` | Active Role / Status |
| :---: | :--- | :---: | :--- |
| **`#7`** | `0007-default-kit` | `kit` | **Active Global Design Kit** (colors, typography, breakpoints, site metadata). |
| **`#9`** | `0009-header-2` | `header` | **Active Theme Builder Header** (currently 3 empty columns; transparent absolute shell). |
| **`#110`** | `0110-footer-2` | `footer` | **Active Theme Builder Footer** (`#0C0C0C` dark footer with Quick Links & Contact/Socials). |
| `#12` | `0012-header` | `section` | Legacy saved header section (`Mar 2024` starter kit with `logo-FLR3DLN.png` & `jkit_nav_menu`). |
| `#111` | `0111-footer` | `section` | Legacy saved footer section (`May 2024`). |
| `#40` | `0040-home` | `section` | Imported `Mar 2024` craft-brewery ThemeForest/Envato kit homepage template (unused). |
| `#54` | `0054-faq` | `page` | Imported `Mar 2024` kit FAQ template (source for live `#53`). |
| `#62` | `0062-contact` | `page` | Imported `Mar 2024` kit Contact template (source for live `#59`). |
| `#129` | `0129-about-us` | `page` | Imported `Mar 2024` kit About Us template (unused). |
| `#610`–`#798` | `0610`..`0798-elementor-loop-item*` | `loop-item` | **10 Loop Item Templates** (`Jun–Oct 2024`) built for blog/carousel post grids on old Home (`#15`). |
| `#848` | `0848-carousel` | `page` | Saved Loop Carousel template (`Oct 2024`, references `2024/04/2.jpg` & `10.jpg`). |

---

## 4. Brand Assets & Media Library Inventory (`104` Items in `site/media/`)

All `103` image files (`63` JPEG, `35` PNG, `5` WebP; `~20 MB` total; plus `1` non-image `text/plain` attachment `#955`) are backed up locally under `site/media/uploads/` and indexed in `site/media/media_manifest.json`.

### 4.1 Core Brand Logos, Store Badges & App Screenshots

| Media ID | Local Git Path (`site/media/uploads/...`) | Format | Role & Notes |
| :---: | :--- | :---: | :--- |
| **`#959`** | `2024/11/BJM-Banner1-2.png` | PNG | **Primary Horizontal Wordmark** (gold balance scales holding two beer tulips + cream/stout `"BEER JUDGE MOBILE"` vintage lettering). Used in `Homev2` (`#858`) header & `#1149`. |
| **`#485`** | `2024/04/cropped-Logo-Circle-New.png` | PNG | **Site Favicon (`512×512`) & `/app-download/` Crest** (copper bottle-cap seal with scales, barley, hops, `"BEER JUDGE MOBILE · EST2023"`). |
| `#471` / `#469` | `2024/04/Logo-Circle-New.png`, `Logo-Circle.png` | PNG | Uncropped circular bottle-cap crest variants (used on legacy Home `#15`). |
| `#444` | `2024/03/BJM-Banner1.png` | PNG | Earlier horizontal banner variant. |
| **`#480`** | `2024/04/AppStore-btn.png` | PNG | Official **Download on the App Store** badge (`250×75` display on `/app-download/` `#1008` — reusable for Homepage & Header/Footer!). |
| **`#481`** | `2024/04/Playstore-btn.png` | PNG | Official **Get it on Google Play** badge (`250×75` display on `/app-download/` `#1008` — ready to pair alongside App Store on `#858`!). |
| **`#1135`** | `2026/08/Screenshot-2026-08-30-at-3.21.24-PM.webp` | WebP | **Current `Homev2` (`#858`) Hero Phone Screenshot**: Shows an **Aug 2026 pre-V1 prototype** (`History` screen with `ALL | BEER | MEAD | CIDER` pills and `[Sample] Summer Pe... Fruit Cider`). Should be replaced with real V1.0.22 `beerjudgemobilev1` screenshots from `~/marketing`! |

### 4.2 Historical Upload Waves (`media_manifest.json`)
* **`2024/03` (`71` files)**: Initial Envato/starter-kit brewery stock photos (`happy-friends-group-drinking-beer-at-brewery-bar-outdoors.jpg` used as the hero background across all inner pages & blog posts; `Beer-Judge-Mobile-Website-1-1.jpg`..`1-21.jpg` early mockups; starter icons `taste.png`, `farm.png`, `craft-beer.png`).
* **`2024/04` (`20` files)**: Official circular bottle-cap crests (`#469`, `#471`, `#485`), App Store / Play Store badges (`#480`, `#481`), and numbered lifestyle/carousel JPEGs (`1.jpg`–`15.jpg`).
* **`2024/05`–`2024/11` (`6` files)**: Early app screenshots (`#492`, `#643`, `#722`), Elementor post preview (`#727`), and updated horizontal wordmark `BJM-Banner1-2.png` (`#959`).
* **`2025/01` (`5` files)**: Circuit of America (`COA.png` `#1004`) and competition photos (`#977`, `#991`, `#992`, `#1002`) for blog posts `#976` & `#985`.
* **`2026/08` (`1` file)**: `Screenshot-2026-08-30-at-3.21.24-PM.webp` (`#1135`).
