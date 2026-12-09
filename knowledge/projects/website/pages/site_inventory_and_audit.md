---
type: Concept
title: Complete Site Inventory & Baseline Audit Findings
description: Grounded inventory of all 20 pages, 4 posts, visual/builder eras, and live UI/copy/JS audit findings pulled from beerjudgemobile.com on 2026-11-21.
resource: site/site_manifest.json
tags: [inventory, audit, homepage, seo, visual-eras, marketing-guardrails]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T12:13:00-08:00
---

# Complete Site Inventory & Baseline Audit (`2026-11-21`)

## 1. Snapshot Summary (`site/site_manifest.json`)

* **Pages**: `20` (`15` published, `5` drafts)
* **Blog Posts**: `4` (`2` published, `2` drafts)
* **Elementor Templates**: `20` (`#7` `Default Kit`, `#9` & `#12` Headers, `#110` & `#111` Footers, `#40/#54/#62/#129` starter-kit templates, `#610`–`#798` loop items, `#848` carousel)
* **Navigation Menus**: `1` (`Main Menu #5` -> single item `Faq` `#53`)
* **Media Library**: `104` items (`103` images backed up locally under `site/media/uploads/`, `~20 MB`)

---

## 2. Full Pages & Blog Posts Inventory by Visual Era

| ID | Status | Slug / URL | Title | Builder Gen & Visual Era | Lock / Design Notes |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **`#858`** | `publish` | `/` (`elementor-858`) | `Homev2` | **Gen 2 Flexbox/Grid** · *Craft Malt & Hop* (`#F4E9D3` / `#2D1807` / `#E78455` / `#627B72`, `Montserrat` + `Roboto`) | **Active Front Page** (`page_on_front: 858`). Has inline white `"Branding Header"`. |
| **`#1008`** | `publish` | `/app-download/` | `App Download` | **Gen 4 Custom HTML/JS** · White `600px` table (`Arial`, `#D28A5C` btn, `#0056B3` hover) | 🔒 **App-Locked**: QR Label & Invite Deep-Link Router. Has Android `S.browser_fallback_url` JS bug. |
| **`#575`** | `publish` | `/confirmation/` | `Confirmed` | **Gen 1 Section/Col** · Dark photo hero (`#0D1301D1`, `Vollkorn`) + white body | 🔒 **App-Locked**: Supabase Email Confirmation. No top nav bar. |
| **`#3`** | `publish` | `/privacy-policy/` | `Privacy Policy` | **Gen 1 Section/Col** · Dark photo hero + white body (`Vollkorn` / `Roboto Slab`) | 🔒 **App-Locked**: Store Paywall & Resources. No top nav bar. |
| **`#729`** | `publish` | `/terms-of-service/` | `Terms of Service` | **Gen 1 Section/Col** (`elementor_theme`) · Dark photo hero + white body | 🔒 **App-Locked**: Store Paywall & Resources. No top nav bar. |
| **`#889`** | `publish` | `/beer-evaluation-resources/` | `Elementor #889` | **Gen 1 Section/Col** · Simple 2-section page | 🔒 **App-Locked**: App Resources link (needs clean page title instead of `Elementor #889`). |
| **`#528`** | `publish` | `/how-to-brew-resources/` | `How to Brew Resources` | **Gen 1 Section/Col** · Dark photo hero + white body (`Vollkorn`) | 🔒 **App-Locked**: App Resources link. |
| **`#530`** | `publish` | `/home-brew-competition-resources/` | `Home Brew Competition Resources` | **Gen 1 Section/Col** · Dark photo hero + white body (`Vollkorn`) | 🔒 **App-Locked**: App Resources link. |
| **`#532`** | `publish` | `/legal-and-affliations/` | `Legal and Affliations` | **Gen 4 Classic WP HTML** · Plain theme page | 🔒 **App-Locked**: Legacy Resources link (empty SEO meta). |
| `#53` | `publish` | `/faq/` | `Faq` | **Gen 1 Section/Col + `jkit_accordion`** · Dark photo hero + `#E7EBEB` / `#FFFFFF` | Public FAQ ("more will be added as we approach launch"). |
| `#59` | `publish` | `/contact/` | `Contact` | **Gen 1 Section/Col + `form` + `jkit_icon_box`** · `#000`/`#10233B`/`#E7EBEB` (`Vollkorn`, `Roboto Slab`, `Mrs Saint Delafield`) | Contact form + Google Maps ("will be updated as we get closer to launch"). |
| `#534` | `publish` | `/beta-sign-up/` | `Beta Sign Up` | **Gen 3 Elementor v4 Atomic** (`e-flexbox`, `e-heading`, `e-paragraph`) · *Craft Malt & Hop* (`Montserrat` + `Open Sans`) | Legacy beta cohort signup form (`2026-09-07`). |
| `#15` | `publish` | `/home/` | `Home` | **Gen 1 Section/Col + `loop-carousel`** (`Roboto Slab`) | Legacy Oct 2024 homepage ("Brewing for Gold — 2025 Circuit of America"). |
| `#545` | `publish` | `/beta-sign-up-2/` | `Beta Sign Up` | **Gen 4 WP Editor** | Stray duplicate (`Loading…`). |
| `#929` | `publish` | `/beer-evaluation-resources-2/` | `Bee` | **Gen 1 Section/Col** | Stray 1-heading test page (`"Bee"`). |
| `#976` | `publish` | `/brewing-for-gold/` (Post) | `Brewing for Gold` | **Gen 1 Section/Col** · Dark photo hero (`Vollkorn` + `Roboto Slab`) | Published Jan 2025 Circuit of America intro post. |
| `#985` | `publish` | `/mid-january-musings-.../` (Post) | `Mid-January Musings...` | **Gen 1 Section/Col** · Dark photo hero (`Vollkorn` + `Roboto Slab`) | Published Jan 2025 Circuit of America competition post. |
| `#1149` | `draft` | `?page_id=1149` | `Homev2 - A/B Test` | **Gen 2 Flexbox** (`elementor_canvas`) · Cream `#F4E9D3` + Ocean Teal gradient (`#028090 -> #00A896`) | Unpublished Sept 2026 homepage experiment (`9` custom CSS blocks). |
| `#989`, `#994`, `#1129`, `#1144` | `draft` | Draft Pages | `The Bluebonnet...`, `Introducing BeerIQ`, `Elementor #1129`, `#1144` | WP / Elementor Drafts | Unpublished drafts (`#856` & `#978` are empty Elementor post drafts). |

---

## 3. Comprehensive Audit Findings (Prioritized for Feature Branches)

### A. Active Homepage (`#858` `Homev2` — `site/pages/0858-elementor-858/`)
1. **Product-Truth & Brand Guardrail Violations**:
   * Claims `"Instant AI Feedback"`, `"real-time AI-guided sensory feedback"`, `"expert AI analysis on your recipes"`, and `"Real-time ABV, SRM, and IBU calculations"` instead of shipping V1.0.22 capabilities (**Printable QR Bottle Labels, Guided EZ & Pro Sensory Wizards, Batch Consensus & Off-Flavor Radar, 2-Way Brewfather Sync, and Zero-Key BeerSmith Import**).
   * Directly references third-party `BJCP dashboard` / `BJCP scoring` / `BJCP-aligned` in marketing copy (violates `marketing-copy` trademark guardrails).
2. **Broken Bottom Icon-List Widget (`#widget_hab8n74z7` in Final CTA)**:
   * Bullet 1 (`_id: "12c4d9c"`) literally displays placeholder text **`"List Item"`** on the live site!
   * Bullet 3 (`_id: "item_1_unlrbneyk"`) pairs the **Google Play icon (`fab fa-google-play`)** with the text **`"FAQs"`** and links to `/faqs` (mismatched slug vs. `/faq/`).
3. **Missing Android / Google Play Store CTA**:
   * All 3 Download buttons (`#widget_knmg2sgzt`, `#widget_dfkagf29j`, `#widget_a7v5s9o0d`) hard-link only to the Apple App Store (`id6499091510`), omitting Google Play (`com.mycompany.beerjudge`).
4. **Pre-V1 Prototype Hero Screenshot (`#widget_4yzbb2406`)**:
   * Displays `Screenshot-2026-08-30-at-3.21.24-PM.webp` (`ALL | BEER | MEAD | CIDER` pills + `[Sample] Summer Pe... Fruit Cider`) instead of real V1.0.22 `beerjudgemobilev1` screens.
5. **Layout, Typography & SEO Polish**:
   * Exposed `<h1>Homev2</h1>` in DOM (`hide_title` not set in `_elementor_page_settings`).
   * Tablet `typography_line_height_tablet` set to `0.9775em` on Hero `H1`, causing multi-line text collision on iPads.
   * Button contrast: `#FFFFFF` / `#F4E9D3` text on `#E78455` copper fill is `2.6:1–2.9:1` (using `#2D1807` dark stout text or `#BE4B18` fill reaches WCAG AA).
   * Video embed `#56e0549` points to legacy `https://youtu.be/V84DNsN3aa0`.

### B. Site-Wide Navigation, Theme Consistency & `/app-download/`
1. **Missing Global Navbar on All Inner Pages**: Global Header `#9` (`header-2`) has 3 empty columns, so `FAQ`, `Contact`, `Privacy Policy`, `Terms`, and `Resources` have no top logo or navigation link back to `/`.
2. **Android Fallback Bug on `/app-download/` (`#1008`)**: Double-quoted `"S.browser_fallback_url=${encodeURIComponent(marketUrl)};end"` + `marketURL` typo prevents Android Chrome from falling back cleanly to Google Play if the app isn't installed.
3. **Footer (`#110`) & Inner Page Housekeeping**:
   * Footer copyright still reads `"Copyright © 2024"` and omits `Privacy Policy` (`#3`), `Terms of Service` (`#729`), and `Contact` (`#59`).
   * Stray published duplicates `#929` (`"Bee"`) and `#545` (`/beta-sign-up-2/`), plus `"as we approach launch"` pre-launch copy on `FAQ` (`#53`) and `Contact` (`#59`).
