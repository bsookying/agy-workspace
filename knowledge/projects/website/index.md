---
okf_version: "0.2"
type: Knowledge Bundle
title: Beer Judge Mobile Website Knowledge Bundle
description: Canonical Google OKF v0.2 documentation for beerjudgemobile.com (WordPress, Elementor Pro, AIOSEO, theme & brand tokens, Git <-> WP synchronization, and mobile-app deep-link route contracts).
tags: [knowledge-bundle, okf, website, wordpress, elementor, design-system, aioseo, deep-links]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T21:23:00-08:00
---

# Beer Judge Mobile Website — Knowledge Bundle (`beerjudgemobile.com`)

Canonical **Google OKF v0.2** documentation for **`https://beerjudgemobile.com`**, governing Git-backed content/layout management, Elementor Pro design tokens & templates, SEO & brand compliance, and mobile-app URL contracts.

## Navigation & Domains

* [Theme, Colors, Typography & Design System](/knowledge/design/index.md): Visual architecture, brand colors, font scales, global templates, and media library.
  * [Color Palette, Global Tokens & Cross-Platform Alignment](/knowledge/design/color_palette_and_tokens.md): Elementor `Default Kit` (`#7`) global color tokens, crest-sampled Craft Malt & Hop palette, hardcoded page/legacy colors, and alignment against `beerjudgemobilev1` WCAG AA/AAA mobile tokens.
  * [Typography, Responsive Grid & UI Component System](/knowledge/design/typography_and_components.md): Global vs. per-page font families (`Roboto Slab`, `Montserrat`, `Roboto`, `Open Sans`, `Vollkorn`, `Heebo`), type scales, responsive breakpoints, Elementor v3/v4 builder generations, and button/card/frame specs.
  * [WordPress Theme, Header/Footer Templates & Media Library](/knowledge/design/theme_templates_and_media.md): `Hello Elementor` settings, empty global Header (`#9`) vs. inline Homepage header, active dark Footer (`#110`), all 20 Elementor templates, and the 104-item logo/screenshot/photo media catalog.
* [Architecture & Sync Engine](/knowledge/architecture/index.md): How WordPress + Elementor Pro round-trips cleanly with Git, GitHub, and the BJM Marketing Engine.
  * [Marketing-to-Website Pipeline & Workstream 2 (`Homepage #858`) Blueprint](/knowledge/architecture/marketing_to_website_pipeline.md): How `beerjudgemobile.com` reuses vetted `~/marketing` screenshots, copy pillars, and `@beer-iq` YouTube videos inside the 6-stage multi-channel flywheel.
  * [Git ↔ WordPress Sync, Drift Guard & Draft Workflow](/knowledge/architecture/git_wp_sync_workflow.md): Architecture of `scripts/wp_sync.py`, `Option C` hybrid image backup, remote drift detection, `[DRAFT PREVIEW]` staging, and rollback snapshots.
  * [Mobile-App Critical Route Registry](/knowledge/architecture/app_linked_routes.md): The 8 hard-locked URLs referenced directly by `beerjudgemobilev1` (QR bottle labels, Supabase auth confirmation, App Store / Play Store paywall links, and in-app Resources).
  * [QR Bottle Scan Flow, Universal Links Audit & Co-Founder Summary for Steve](/knowledge/architecture/qr_deep_links_and_steve_summary.md): Ground-truth state of iOS Universal Links & Android App Links, `GoRouter` route-casing findings, and Phase 1–3 UX recommendations for Ben & Steve.
* [Pages, Templates & Baseline Audit](/knowledge/pages/index.md): Full inventory of all 20 pages, 4 posts, visual eras, and plain-English fix roadmap.
  * [Website Issues, Plain-English Context & Fixes Roadmap](/knowledge/pages/issues_and_fixes_roadmap.md): Plain-English guide to every live issue on `beerjudgemobile.com`, what visitors currently see, why it is an issue, and what each fix addresses.
  * [Complete Site Inventory & Baseline Audit Findings](/knowledge/pages/site_inventory_and_audit.md): Page-by-page breakdown with builder/visual-era tags, active Homepage (`#858`) widget map, newly uncovered live UI/JS bugs, and V1.0.22 refresh priorities.
* [Testing & Operational Playbooks](/knowledge/playbooks/index.md): Cross-OS QA automation, draft preview screenshots, and live smoke verification.
  * [Website 3-Tier Testing, Preview & Verification Workflow](/knowledge/playbooks/website_testing_workflow.md): End-to-end automated testing pipeline (`./test_site.sh` / `test_site.bat`) covering Tier 1 offline static/QR/guardrail checks, Tier 2 Headless Chrome 3-viewport WordPress Draft Previews, and Tier 3 live post-publish smoke verification.

## History & Logs

* [Website Session Log & Changelog](/knowledge/log.md): Reverse-chronological log of site pulls, design audits, branches, and live promotions.
