---
type: Architecture & Content Blueprint
title: Marketing-to-Website Asset Pipeline & Homepage (#858) Strategy
description: Defines how beerjudgemobile.com reuses vetted screenshots, copy pillars, and @beer-iq videos from ~/marketing, and maps out the section-by-section blueprint for Workstream 2 (Homepage #858).
resource: site/pages/0858-elementor-858/elementor.json
tags: [homepage, marketing-integration, youtube, facebook, grain-to-glass, conversion]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T14:33:00-08:00
---

# Marketing-to-Website Pipeline & Workstream 2 (`Homepage #858`) Blueprint

> **Master Ecosystem Reference (`beerjudgemobile/marketing`)**: See [`~/marketing/knowledge/playbooks/unified_marketing_and_channel_engine.md`](../../../marketing/knowledge/playbooks/unified_marketing_and_channel_engine.md) (`github.com/beerjudgemobile/marketing`) for the complete 6-stage architecture connecting **Marketing Ideas → `BJM Marketing Studio` → YouTube (`@beer-iq`) & Facebook (`mcp-fb-page`) → `beerjudgemobile.com` → App Store / Google Play**.

---

## 1. The Core Thought Process Behind Workstream 2 (`Homepage #858`)

Right now, our **Facebook Video Ads (`Concepts 1–3`)**, **Facebook Community Queue (`20` posts)**, and **YouTube Deep-Dive Series (`Ep 01`–`Ep 07`)** tell a cohesive, authentic homebrewer story — while the live website Homepage (`#858`) tells a completely disconnected, AI-generated story (*"Instant AI Feedback"*, *"ABV/SRM/IBU calculator"*, *"local taproom"*, Apple-only buttons, and a `[Sample] Fruit Cider` prototype screenshot).

**The #1 rule of conversion ("Message & Visual Scent")**:
When a brewer watches a 45-second video on Facebook or YouTube and clicks through to `https://beerjudgemobile.com`, the Homepage must immediately feel like **walking into the front door of the exact same brewhouse**:
1. **Same Problem → Category Hook**:
   * You dial in your recipe, mash, fermentation, and packaging — then pour a glass for friends and all you get back is *"…It's good."*
   * **Beer Judge Mobile is your Grain-to-Glass Feedback System** (available today on iOS & Android).
2. **Zero Duplicate Asset Work ("Build in `~/marketing`, Showcase on `~/website`")**:
   * Rather than taking one-off screenshots for WordPress, the website pulls directly from the vetted `9:41` `iPhone 18 Pro` & `Pixel 8` captures and `@beer-iq` YouTube videos already produced in `/Users/happylife/marketing`.
3. **Exact Product-Truth & Monetization Parity**:
   * Honours all 7 `marketing-copy` guardrails: Brewfather has 1-tap cloud import **+ automatic `Batch #` Recipe Notes writeback**, BeerSmith has **zero-key `.bsmx` / BeerXML file import** (no fake 2-way claim), evaluating a fellow brewer's beer never hits a paywall, and new brewers get their **first few batches on us** (`2 EZ + 1 Pro` requests + `2` recipe imports) before `$0.99` Beer Credits or `$4.99/mo` / `$39.99/yr` Brewer Pro.

---

## 2. Exact Asset Map: `~/marketing` Collateral → `beerjudgemobile.com`

| Website Section (`#858` / Inner Pages) | Source Asset in `/Users/happylife/marketing/` | How It Connects Across Channels |
| :--- | :--- | :--- |
| **Hero Phone Showcase (`#858`)** | Lossless `9:41` captures from `campaigns/grain-to-glass-fb/shots/` & `campaigns/week-01..03/` (e.g. `Batch Consensus 43.5/50` or `Centennial West Coast IPA · Batch #4` QR Request + Dashboard) | Matches the exact phone screens viewers just saw in Facebook Ads `Concept 1–3` and YouTube `Ep 01–06`. |
| **Overview Video (`#858` `#56e0549`)** | Currently `youtu.be/V84DNsN3aa0` -> ready to swap 1-line URL to Flagship Website Intro (`render_video1_website_intro.py`) or `Concept 1 / Ep 01` once published to `@beer-iq` (`publish_ledger.json`). | Uploaded via `youtube-manager` -> Video ID drops directly into Elementor video widget `#56e0549`. |
| **Card 1: QR Request Labels & Blind Flights** | Aligned with **YouTube `Ep 01` & `Ep 05`** + `scene_blonde_ale_bottle_qr_vertical.jpg` | *"Create QR Request Labels, stick on a bottle or growler, and share at Homebrew Share or blind club nights."* |
| **Card 2: Guided EZ & Pro Sensory Wizards** | Aligned with **YouTube `Ep 02`** (`45s EZ` `1–5 ★` vs. `5-step 50-pt Pro` + voice-to-text mic + off-flavor tags) | *"Guided prompts walk tasters through aroma, flavor, and quick ratings — more than a polite 'it's good.'"* |
| **Card 3: Batch Consensus & History Drawer** | Aligned with **Facebook `Concept 2`** & **YouTube `Ep 03` / `Ep 06`** (`Batch #1: 36.5 -> Batch #2: 43.5`, fault counts) | *"See if your hop, mash, or yeast tweak on Batch #2 actually improved the beer instead of guessing."* |
| **Card 4: NEW — Brewfather & BeerSmith Sync** | Aligned with **Facebook `Concept 3`** & **YouTube `Ep 04`** (`02_brewfather_cloud_sheet.png` + BeerSmith `.bsmx`) | *"1-tap Brewfather import with automatic Batch # feedback writeback to Recipe Notes, plus zero-key BeerSmith (.bsmx / BeerXML) import."* |
| **Brewer Pricing Strip (`#858` & `FAQ #53`)** | Aligned with **YouTube `Ep 07`** & `beerjudgemobilev1/knowledge/app/monetization.md` | **Start Free** (*First 3 batches on us: 2 EZ + 1 Pro + 2 Imports*; rating others' beer is always free) · **Pay-As-You-Brew** (`$0.99` Beer Credit) · **Brewer Pro** (`$4.99/mo` *"Less than a pint!"* or `$39.99/yr` *Save 33%*). |
| **`FAQ` (`#53`) & `Resources` (`#889`) Video Embeds** *(Optional)* | `@beer-iq` **YouTube `Ep 01`–`Ep 07`** | Turns `Resources` and `FAQ` into rich multimedia learning hubs powered by `@beer-iq`! |

---

## 3. Locked Workstream 2 (`Homepage #858`) Spec & Staged Draft (`#1170`)

Resolved via `/grill-me` alignment (`2026-11-21`) and staged to WordPress Draft **`#1170`** (`https://beerjudgemobile.com/?page_id=1170&preview=true`, local preview `testing/results/preview-858.html`):

1. **Top Navigation Bar (`container_ldgbaahxb`)**:
   - Prototyped directly on `#858` (`[BJM Banner Logo 245px -> /] | Features (#features) · Resources (/beer-evaluation-resources/) · FAQ (/faq/) · Contact (/contact/) | [Get the App -> #download]` in WCAG AA `#BE4B18`), ready to lift into Global Header `#9` in Workstream 3.
2. **Hero (`container_hpisng7nu`)**:
   - **Category-First `H1`**: *"Your Grain-to-Glass Homebrew Feedback System."* (tablet/mobile line-height fixed to `>= 1.15em`).
   - **Subcopy**: Opens with the fellow-brewer `"…It's good."` tension, introducing QR Request Labels on bottles/growlers, guided prompts, and batch tracking.
   - **Store Badges**: Official side-by-side Apple App Store (`#480` -> `id6499091510`) and Google Play (`#481` -> `com.mycompany.beerjudge`) badges.
   - **2-Phone "Cause & Payoff" Showcase**: Uploaded from `~/marketing/campaigns/grain-to-glass-fb/shots/` to WordPress Media:
     - **Media `#1168`** (`c3_shot_qr_batch4-scaled.png`): *1. Stick & Share QR* (`Centennial West Coast IPA · Batch #4`).
     - **Media `#1169`** (`c3_shot_consensus_batch4-scaled.png`): *2. See Batch Consensus* (`43.5 / 50` across 3 tasters).
3. **4 Feature Pillars (`#features` — `2×2` Grid)**:
   - *QR Request Labels & Blind Flights* · *Guided EZ & Pro Sensory Wizards* · *Batch Consensus & History Drawer* · *NEW: Brewfather & BeerSmith Sync*.
4. **Walkthrough Video (`See Beer Judge Mobile in Action`)**:
   - Boxed to `900px` max-width in a stout-bordered `16:9` frame below `#features`, keeping `https://youtu.be/V84DNsN3aa0` until swapped with `@beer-iq`'s `video01_website_intro.mp4`.
5. **Transparent 3-Card `"Simple Brewer Plans"` Strip (`grid_rows_grid: 1`)**:
   - **Rate Friends' Beers** (`100% Free Always`) · **First Few Batches on Us** (`2 Free EZ + 1 Free Pro + 2 Free Brewfather Imports`) · **Keep the Kettle Boiling** (`$0.99` Beer Credit / `$2.49` 3-pack, or **Pro Unlimited** at `$4.99/mo` *"Less than a pint!"* / `$39.99/yr` *Save 33%*).
6. **Final CTA (`#download`)**:
   - Dark Roasted Stout (`#2D1807`) banner, side-by-side App Store & Google Play badges, and cleaned bottom links (`FAQ -> /faq/`, `Resources`, `Contact` — zero `"List Item"` or `/faqs`).

### Co-Founder Summary for Steve (Workstream 2 — Homepage `#858`)
- **Current State (Live Today)**: `https://beerjudgemobile.com/` (`Homev2` `#858`) still displays Elementor AI placeholder copy (*"Instant AI Feedback"*, *"ABV, SRM, and IBU calculations"*, *"local taproom"*, `"BJCP"` trademarks, `"List Item"` bullet), links only to the Apple App Store (no Google Play button), and shows an old Aug 2026 `Fruit Cider` prototype screen.
- **What Changes (Staged in WP Draft `#1170` on `fix/website-v1-updates`)**: Replaces all AI placeholder copy with accurate V1.0.22 *Grain-to-Glass Feedback System* messaging matching our Facebook & YouTube campaigns, uploads real `Batch #4` QR + `43.5/50` Consensus screenshots (`#1168`, `#1169`), adds side-by-side Apple App Store + Google Play badges, adds the transparent 3-card Brewer Plans strip, fixes iPad heading line-heights & WCAG AA button contrast, and sets `hide_title: "yes"` + clean AIOSEO metadata (`11/17` automated site checks now passing ✅; zero backend/Supabase/app changes required).
- **Why / How It Improves Things**: Brewers clicking through from Facebook ads, YouTube (`@beer-iq`), or organic search immediately see the real V1.0.22 app, accurate Brewfather 2-way notes sync & BeerSmith import details, upfront free starter allowance pricing, and a working Google Play download path for Android users.

---

## 4. Proposed Automation Bridge (`scripts/sync_marketing_assets.py` — Optional Enhancement)

Whenever we refresh screenshots or publish a new video in `~/marketing`, a lightweight local helper script in `~/website/scripts/` can automate the handoff into `~/website`:
1. Copy selected hero/feature PNGs from `~/marketing/...` (or shared Google Drive `BJM Marketing/2026 Studio & Campaigns/`), optimize them to crisp `.webp`/`.png`, upload to WordPress Media via `wp_upload_media`, and update `media_manifest.json`.
2. Read published `@beer-iq` YouTube Video IDs from `publish_ledger.json` and update video widget URLs in `site/pages/.../elementor.json`.
3. Automatically run `./test_site.sh local` -> `./wp_sync.sh stage-draft` -> `./test_site.sh preview` so the updated website preview pops open at `http://localhost:8788/dashboard.html` for Ben & Steve sign-off.
