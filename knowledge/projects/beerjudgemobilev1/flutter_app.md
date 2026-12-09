---
type: Flutter Application
title: Beer Judge Mobile Architecture & Backend Overview
description: Core Flutter 3.47 mobile architecture, WCAG AA/AAA design system tokens, Supabase RLS/RPC/Edge Function backend, Realtime sync, and cross-platform QA test suite layout.
tags: [flutter, mobile, android, ios, supabase, rls, edge-functions, realtime, accessibility, qa]
status: stable
generated:
  by: antigravity
  at: 2026-11-30T17:28:00-08:00
---

# Beer Judge Mobile — Application & Backend Overview

Beer Judge Mobile (`beer_judge_mobile_2_n_e_w`) is a cross-platform Flutter 3.47 sensory evaluation and peer-feedback application for homebrewers, craft brewers, and certified beer judges across Android and iOS.

## Repository Structure

* `lib/`
  * `flutter_flow/` — Global theme & WCAG 2.1 AA/AAA design tokens (`flutter_flow_theme.dart`), GoRouter navigation, RevenueCat (`revenue_cat_util.dart`), and AdMob (`admob_util.dart`) utilities.
  * `custom_code/actions/` — Business logic actions including `credit_gate.dart` (tri-tier monetization, Beer Credit banking, cloud-synced unlocks, 100% unlocked History & batch reviews, and `isAuthorizedQaTester()`), `brewfather_api.dart` + `export_brewfather_comment.dart` (Brewfather REST v2 import & 2-way sync), `beer_smith_xml_parser.dart` (`.bsmx` & BeerXML parser), `lookup_judge_by_email.dart` (privacy-safe RPC wrapper), and PDF scoresheet generators (`create_p_d_f_pro_score.dart`, `create_p_d_f_e_z_score.dart`).
  * `new_u_i/` — Pages (`dashboard`, `history`, `request_evaluation`, `request_summary`, `profile_settings_copy` 3-tab settings, `paywall`, `on_boarding`, 3-step EZ & 5-step Pro evaluation wizards) and reusable cards/modals (`BatchConsensusSummaryCard`, `CreditPaywallBottomSheet`, `WelcomeAllowanceSheet`, `BrewfatherImportSheet`, `BeerSmithImportSheet`).
* `supabase/`
  * `migrations/`
    * `20260922_add_brewfather_recipe_id.sql` — Adds `brewfather_recipe_id` to `public.beers` (consolidated from legacy `supabase_migrations/`).
    * `20260923_v1_import_credits.sql` — Adds Brewfather credential/batch columns and starter allowance counters across `users_data`, `evaluations`, and `batches`.
    * `20261107_security_rls_and_judge_lookup.sql` — Enforces owner-only RLS (`auth.uid() = id`) on `public.users_data`, sets `security_invoker = true` on `public.user_view`, exposes `public.public_judge_profiles` (honoring `share_contact_info`), and defines `public.lookup_judge_by_email(target_email)` (`SECURITY DEFINER`) so judge invites never expose `brewfather_api_key` or private contact fields.
    * `20261107_user_unlocks_sync.sql` — Creates RLS-protected `public.user_unlocks` (`archive_beer`, `pdf_export`, `evaluation`, `review_batch`) for cross-device and reinstall-resilient persistence of Beer Credit and Rewarded Ad unlocks.
    * `20261120_secure_credit_ledger.sql` — Server-side atomic credit ledger, idempotent `grant_purchased_credits` / `consume_beer_credit` RPCs, and AdMob SSV nonce deduplication.
  * `functions/`
    * `admob-ssv-webhook/` — ECDSA-verified AdMob Server-Side Verification webhook granting rewarded Beer Credits.
    * `consume-beer-credit/` — Authenticated Deno Edge Function atomically deducting a Beer Credit and recording cloud unlocks.
    * `grant-purchased-credits/` — Authenticated Deno Edge Function crediting verified consumables.
    * `sync-brewfather-feedback/` — Deno Edge Function resolving the **brewer's** Brewfather credentials server-side so peer and anonymous judge reviews sync tasting notes and 1–5 star ratings back to the brewer's Brewfather batch without exposing API keys to judges.
* `test/` — Organized into 3 deterministic sub-suites (`57/57` passing):
  * `test/unit/` (`31` tests across `beersmith_test.dart`, `import_parsers_test.dart`, `duplicate_beer_test.dart`, and `security_brewfather_theme_test.dart`).
  * `test/widget/` (`24` tests across `pro_evaluation_flow_test.dart`, `history_monetization_test.dart`, `settings_integrations_ui_test.dart`, `recommendations_4_to_7_test.dart`, and `widget_test.dart`).
  * `test/live_api/` (`2` full-cycle live Supabase + Brewfather API suites: `live_brewfather_full_cycle_test.dart` and `live_master_scenarios_api_test.dart`).
* `integration_test/` — Full end-to-end device suites (`e2e_full_scenarios_test.dart`, `examine_scoresheet_test.dart`, `create_request_test.dart`, `smoke_test.dart`) covering both iOS Simulator (`iPhone 18 Pro`) and Android Emulator (`Pixel_8_API_37`).
* `testing/` — Cross-Platform QA Hub containing runner scripts (`testing/scripts/`) and platform-split verification reports (`testing/results/shared/`, `testing/results/ios/`, `testing/results/android/`).

## Accessibility & Design System (`LightModeTheme`)

* **Root WCAG 2.1 AA/AAA Palette**:
  * `primary`: `#BE4B18` (`4.99:1` on white) — accessible rich copper for light-surface buttons, links, and active indicators (`#F49D6B` warm amber is preserved specifically on `#332211` dark espresso headers and auth hero surfaces).
  * `primaryText`: `#1C1917` (`17.49:1` AAA).
  * `secondaryText`: `#57504A` (`7.92:1` AAA).
  * `secondary`: `#3D6155` (`6.85:1` AA).
* **Dashboard Beer Credits & `+ Earn (30s Ad)` Ergonomics**:
  * The `+ Earn (30s Ad)` button inside the dark `#332211` Beer Credits banner uses a high-contrast dark espresso font (`#1F140E`) on a warm light cream pill (`#FDF1E6`) with a `#D99B72` border (`>11:1` AAA contrast), constrained to `maxWidth: 148.0` alongside an `Expanded` left label column so it never overlaps on `360px` phones or `1.2x` font scales.
* **Typography & Modal Ergonomics**:
  * Minimum `14px` body (`bodyMedium`), `16px` primary reading copy (`bodyLarge`), `w500+` labels (zero ultra-thin `w300` hairlines), and solid `#2B1B12` / `#B54414` `48dp–52dp` modal CTAs tested down to `360px` width without `RenderFlex` overflow.

## Realtime & Performance Patterns

* **Parallelized Queries**: `DashboardWidget` and `HistoryWidget` execute independent Supabase, RevenueCat, and `syncUserUnlocksFromCloud()` reads concurrently via `Future.wait`.
* **Pull-to-Refresh & Live Realtime**: `HistoryWidget` (`Requests` & `Feedback` tabs) and `RequestSummaryWidget` support `RefreshIndicator` pull-to-refresh, and `RequestSummaryWidget` subscribes to a Supabase Realtime `PostgresChangeFilter` channel on `evaluations` (`batch_id = widget.batchId`) to auto-update `BatchConsensusSummaryCard` and review cards live as judges finish scoring.
* **Style Confirmation for Imported Recipes (`StyleSelectorCopyWidget`)**: New beers imported via BeerSmith (`.bsmx`/`.xml`) or Brewfather always route through `StyleSelectorCopyWidget` with the imported BJCP style pinned at the top of the `Classic Style` list, enabling brewers to either confirm the suggested Classic Style (`Select Style`), pick a different Classic Style if the recipe file had an inaccurate style code, or switch to the `Free Style` tab.
* **History & Scoresheet Navigation Ergonomics**: `BatchModalWidget` auto-dismisses before pushing `RequestSummaryWidget`; `RequestSummaryWidget` includes a top-right `Home` button and a persistent bottom bar (`Back to History` + `Home`); and `FeedbackSummaryProWidget` / `FeedbackSummaryEZWidget` render context-aware bottom actions (`Finish` when submitting a `DRAFT` evaluation, or `Back to Feedback` + `Home` when viewing a completed `DONE` evaluation from History).
