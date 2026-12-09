# Knowledge Changelog

All notable architecture, testing infrastructure, and dataset changes are recorded here in reverse-chronological order conforming to Google's Open Knowledge Format (OKF v0.2).

---

## 2026-12-05 - Added `v1.0.23` Resources & In-App Feedback E2E Suite & Verified `13/13` Android + `13/13` iOS Green (`feat/v1.0.23-feedback-e2e`)

* **Accomplished**:
  * Added `integration_test/resources_and_feedback_e2e_test.dart` (`29` canonical suites total) covering the restyled `v1.0.23` Resources Hub (`Master Homebrewer Program` top card, `Homebrew Competitions`, `Restore Purchases`, `About & Affiliations` + BJCP 2021 disclaimer) and `AppFeedbackSheet` from both Resources Hub (`resources_send_feedback_card`) and Profile Settings (`settings_send_feedback_btn`), registered in `scripts/run_all_tests.sh`, `scripts/run_ios_all_tests.sh`, and `README.md`.
  * Aligned 5 existing E2E suites with live `v1.0.23` & security changes: `history_filters_realtime_and_resources_e2e_test.dart` (`v1.0.23` labels), `monetization_ads_and_paywall_e2e_test.dart` (timestamped `mockPeerEvalId`), `examine_scoresheet_test.dart` (multi-match text finders), `beersmith_e2e_test.dart` (`FontAwesomeIcons.solidStar.data` for `font_awesome_flutter 11.0.0`), and `e2e_full_scenarios_test.dart` (`consumeBankedBeerCredit()` RPC + `StyleSelectorCopyWidget` confirmation).
  * Verified **59/59 Unit**, **26/26 Widget**, **13/13 Android E2E (`Pixel_8_API_37`)**, and **13/13 iOS E2E (`iPhone 18 Pro`)** green against `beerjudgemobilev1` `feat/v1.0.23-resources-feedback` (`d51cc39`).
  * Saved detailed Co-Founder QA Audit Report for Steve to Google Drive (`My Drive/BJM Summary Output/BJM_Steve_QA_Test_Report_2026-12-05.md`).
* **Next Steps**:
  * Merge `feat/v1.0.23-feedback-e2e` → `main` via PR; once Steve deploys `20261129_app_feedback.sql` + `submit-app-feedback`, tighten `resources_and_feedback_e2e_test.dart` to strictly assert `"Thanks for the feedback!"`.

---

## 2026-11-30 - OKF Knowledge Bundle Standardization & Windows Launcher Tracking (`main`)

* **Accomplished**:
  * Standardized all 5 reserved OKF `index.md` files (`knowledge/index.md`, `architecture/index.md`, `dataset/index.md`, `playbooks/index.md`, `setup/index.md`) to pure progressive-disclosure navigation (removed YAML frontmatter and converted broken root-slash `/...` links to portable relative `./...` links).
  * Updated stale monetization summary in `knowledge/architecture/index.md` to reflect the current `2 EZ + 1 Pro + 2 Import` starter allowance, 100% unlocked History, and unified `$0.99` Beer Credits.
  * Replaced hardcoded macOS `file:///Users/happylife/...` path in `knowledge/architecture/request_lifecycle.md` with a portable code reference.
  * Updated test suite inventory counts in `README.md` and `knowledge/index.md` (`27` → `28` suites, adding `test/widget/resources_and_feedback_ui_test.dart`) and tracked `scripts/launch_emulator.bat` as a Windows emulator shortcut.

---

## 2026-11-21 - Migrated Canonical QA Repository to `github.com/beerjudgemobile/automation-testing` (`main`)

* **Accomplished**:
  * Migrated full git history and all `27` secret-scrubbed canonical QA suites (`7` unit, `5` widget, `3` live API, `12` E2E), BeerSmith/Dataset A fixtures, `.qa_secrets.example.json`, and OKF v0.2 documentation from `testing-setup` (`1337b62`) into `github.com/beerjudgemobile/automation-testing` (`main`).
  * Preserved Mac User Setup & onboarding documentation (`docs/mac-user-setup/`) and `scripts/run_full_cross_platform_qa.sh` from `8ae6aec`.
  * Updated `scripts/sync_to_app.sh` with automatic macOS (`~/beerjudgemobilev1`) + Windows (`~/source/repos/beerjudgemobilev1`) app-directory detection.

---

## 2026-11-21 - Canonical QA Repository Consolidation (`main`), Zero-Secret Isolation & Exhaustive P0 + P1 Suites #1–#10 (`27` Canonical Suites)

* **Accomplished**:
  * **Canonical QA Single Source of Truth (`testing-setup` `main` ↔ `beerjudgemobilev1` `main`)**:
    * Fast-forwarded `main` to `ios-testing`, imported all active unit (`test/unit/`), widget (`test/widget/`), live API (`test/live_api/`), integration (`integration_test/`), and BeerSmith fixture (`fixtures/beersmith/`) assets from `beerjudgemobilev1` (`Automation-Testing/*`), and retired false-green/superseded `app_test.dart`, `create_request_test.dart`, and `e2e_ios_scenarios_test.dart`.
    * Created [`scripts/sync_to_app.sh`](../scripts/sync_to_app.sh), [`scripts/run_unit_and_api_tests.sh`](../scripts/run_unit_and_api_tests.sh), [`scripts/seed_beersmith_samples.sh`](../scripts/seed_beersmith_samples.sh), and upgraded [`scripts/run_all_tests.sh`](../scripts/run_all_tests.sh) (`-gpu auto` enforced) + [`scripts/run_ios_all_tests.sh`](../scripts/run_ios_all_tests.sh) (`DeviceHub.app` + Photo Library TCC preservation) so staging and running all `27` suites leaves `beerjudgemobilev1` `main` 100% clean.
  * **100% Hardcoded Secret Scrub & `.qa_secrets.json` Isolation**:
    * Removed all hardcoded QA passwords and Brewfather API keys from every `.dart` and `.md` file across the repository; added tracked [`.qa_secrets.example.json`](../.qa_secrets.example.json) and gitignored `0600` `.qa_secrets.json` auto-loaded via `--dart-define-from-file`.
    * Made [`integration_test/history_navigation_e2e_test.dart`](../integration_test/history_navigation_e2e_test.dart) 100% self-seeding and self-cleaning, eliminating runner ordering dependencies.
  * **Authored & Verified All 10 New P0 + P1 Test Suites (`#1`–`#10`)**:
    1. [`test/live_api/live_rls_and_edge_security_test.dart`](../test/live_api/live_rls_and_edge_security_test.dart) (**P0 #1**): Strict live Supabase Release-Blocker Gate verifying `users_data` RLS credential isolation, `trg_users_data_protect_billing` tamper lockout, `lookup_judge_by_email` RPC, `user_unlocks` re-upsert (`UPDATE` RLS), `consume-beer-credit` cross-user `403`, `admob-ssv-webhook` forged-signature `403`, and `sync-brewfather-feedback` Anonymous Brewer vs. Anonymous Judge masking. Executed live against `ekpozszoqxvhtvdrihww.supabase.co` and flagged all 6 pending items in `STEVE_SUPABASE_HANDOVER.md`.
    2. [`test/unit/brewfather_edge_cases_test.dart`](../test/unit/brewfather_edge_cases_test.dart) (**P0 #2 — PASS**): UTF-8 Basic Auth, `limit=50` + `start_after` pagination (`>50` recipes), `429` retry-after backoff, `401`/`403` handling, score/star boundaries, parent Recipe fallback idempotency, and `EvaluationNotifier` stale ID clearing.
    3. [`test/unit/beersmith_parser_edge_cases_test.dart`](../test/unit/beersmith_parser_edge_cases_test.dart) (**P0 #3 — PASS**): Empty/corrupt/HTML rejection (zero fake `'Imported beer'`), `<STYLE><NAME>` ordering, entity unescaping, UTF-8 BOM / UTF-16 LE/BE / Latin-1 decoding, impossible date rejection (`2026-13-45`), and 100-recipe `<500ms` stress test.
    4. [`test/unit/credit_gate_and_monetization_invariants_test.dart`](../test/unit/credit_gate_and_monetization_invariants_test.dart) (**P0 #4 — PASS**): `AdUnitIds.resolve` release test-ad lockout, `isAuthorizedQaTester` release lockout, `allowCreditAction(consume: false)` cancelled-import protection, honest `RestorePurchaseModalWidget` failure UX, and `360px` `CreditPaywallBottomSheet` variants (`85/85` total fast unit/widget/live-cycle tests passing).
    5. [`integration_test/recipe_import_comprehensive_e2e_test.dart`](../integration_test/recipe_import_comprehensive_e2e_test.dart) (**P0 #5 — PASS on `Pixel_8_API_37`**): Unconfigured Brewfather -> Settings Tab 1 redirect, `Recipes`-only auto-tab, BeerSmith `?` help & invalid/corrupt file guards, stale Brewfather ID clearing, all `SameBeerModalWidget` branches, and `oldBeer` `Batch #7` trigger preservation.
    6. [`integration_test/cross_user_brewfather_and_anonymous_e2e_test.dart`](../integration_test/cross_user_brewfather_and_anonymous_e2e_test.dart) (**P0 #6 — PASS `183s` on `Pixel_8_API_37`**): Email Invite guards (`Request Not Allowed`, `User Not Found`, `Duplicate Entry Detected`, `Send Request`), `Beers to Evaluate` queue, Brewer-Anonymous + Named-Judge vs. Judge-Anonymous (`Provide Anonymous Feedback: Yes`), and live Brewfather 2-way notes verification.
    7. [`integration_test/auth_onboarding_account_lifecycle_e2e_test.dart`](../integration_test/auth_onboarding_account_lifecycle_e2e_test.dart) (**P1 #7 — PASS `133s` on `Pixel_8_API_37`**): Protected-route redirect guard, Signup password mismatch & duplicate-email alerts, Forgot Password screens, wrong-password login guard, Onboarding & `WelcomeAllowanceSheet`, 3-tab `ProfileSettingsCopyWidget` (`Profile` save + DB persistence, `Brewfather API` disconnect cancel safety, `BeerSmith` CTA -> `RequestEvaluationWidget`), and Logout/Re-Login lifecycle.
    8. [`integration_test/evaluations_complete_flows_e2e_test.dart`](../integration_test/evaluations_complete_flows_e2e_test.dart) (**P1 #8 — PASS `166s` on `Pixel_8_API_37`**): Nonexistent QR batch alert (`"Beer doesn't exist"`), EZ SRM color carousel swipe + sensory flow, and 5-step Pro Evaluation (`FaultsModalWidget` multi-select + chip removal on Step 1, Flavor fault on Step 3, out-of-bounds score rejection `13/4/21/6/11` vs. valid `38/50` `Excellent` tier + Supabase `aroma_faults`/`flavor_faults` persistence).
    9. [`integration_test/history_filters_realtime_and_resources_e2e_test.dart`](../integration_test/history_filters_realtime_and_resources_e2e_test.dart) (**P1 #9 — PASS `95s` on `Pixel_8_API_37`**): Independent `Requests` vs. `Feedback` tab search & filter isolation (`EmptyRequestsWidget` / `EmptyFeedbackWidget` zero-crash verification), `PANEL CONSENSUS` (`BatchConsensusSummaryCard`) multi-judge stats, Pull-to-Refresh live row pickup, and `ResourcesCopyWidget` cards.
    10. [`integration_test/monetization_ads_and_paywall_e2e_test.dart`](../integration_test/monetization_ads_and_paywall_e2e_test.dart) (**P1 #10 — PASS `65s` on `Pixel_8_API_37`**): Dashboard Beer Credits bank, `PaywallWidget` `Annual · Save 33%` ↔ `Monthly` toggle, all 4 `CreditPaywallBottomSheet` gated actions (`proRequest`, `proEvaluation`, `recipeImport`, `pdfDownload`), and Volunteer Judge free vs. Brewer persistent `unlockPdfExport`.
  * **Production App Bugs Uncovered & Fixed in `beerjudgemobilev1`**: Caught and resolved **8 real production bugs** during live suite runs (`AlertDialog` `FFButtonWidget` intrinsic-dimension crash, pre-migration `batches.brewfather_batch_id` insert guard, EZ/Pro Email Invite judge anonymity & counter reset, `restorePurchases()` non-store exception guard, `EmptyRequestsWidget` + `EmptyFeedbackWidget` infinite-height `ListView` crashes, `LoginEmailPassWidget` / `ProfileSettingsCopyWidget` unmounted `BuildContext` redirects, and `FlutterFlowCheckboxGroup` label tap targets).

---

## 2026-11-07 - Recommendations #1–#7, Settings Pill Switcher & iOS Multi-Test TCC Preservation (`ios-testing`)

* **Accomplished**:
  * Updated [`scripts/run_all_tests.sh`](../scripts/run_all_tests.sh) to accept multiple test files (`"$@"`) and updated [`scripts/run_ios_all_tests.sh`](../scripts/run_ios_all_tests.sh) to pre-install `Runner.app` and grant `photos-add` / `photos` TCC permissions before each `flutter test` invocation so multi-file iOS runs preserve Photo Library access without SpringBoard permission dialogs.
  * Extended [`integration_test/examine_scoresheet_test.dart`](../integration_test/examine_scoresheet_test.dart) to visibly verify **Pull-to-Refresh** (`HistoryWidget`), **`PANEL CONSENSUS` (`BatchConsensusSummaryCard`)**, **`PaywallWidget` `Annual · Save 33%` ↔ `Monthly` toggle**, **`WelcomeAllowanceSheet`**, and user-scoped `SharedPreferences` unlock cleanup.
  * Updated [`integration_test/e2e_ios_scenarios_test.dart`](../integration_test/e2e_ios_scenarios_test.dart) Phase 1 to verify the **`Brewfather` | `BeerSmith / XML`** segmented provider switcher on `ProfileSettingsCopyWidget` (`API Integrations` tab) — confirming Brewfather renders cleanly by default (`Test Connection`), switching to `BeerSmith / XML` reveals `BeerSmith & BeerXML` + `No API Key Needed`, and switching back restores `Brewfather`.
  * Updated [`HANDOVER.md`](../HANDOVER.md) with all 7 architectural upgrades, the Settings provider switcher, `43/43` unit & widget tests, and cross-platform E2E test matrices.
  * **Live Cross-Platform E2E Verification (`4/4` PASS)**:
    * **iOS Simulator (`iPhone 18 Pro`)**: `examine_scoresheet_test.dart` (`02:14` PASS) + `e2e_ios_scenarios_test.dart` (`02:28` PASS).
    * **Android Emulator (`Pixel_8_API_37`)**: `examine_scoresheet_test.dart` (`02:19` PASS) + `e2e_ios_scenarios_test.dart` (`02:31` PASS).

---

## 2026-11-07 - Relaxed History Monetization Spec & Test Alignment (`ios-testing`)

* **Accomplished**:
  * Updated [`knowledge/architecture/monetization.md`](architecture/monetization.md), [`HANDOVER.md`](../HANDOVER.md), and [`integration_test/examine_scoresheet_test.dart`](../integration_test/examine_scoresheet_test.dart) to reflect the rebalanced History monetization rules:
    * **PDF Export**: 100% free & instant for volunteer judges (`Feedback` tab / `judge_id == currentUserUid`); 1 video ad or 1 Beer Credit (or Pro) for brewers exporting received reviews.
    * **Brewery Archive**: Expanded active unlocked window from 3 to **5 recent brews** (unfiltered rank), with 1 video ad or 1 Beer Credit permanently unlocking an archived brew alongside Pro.
    * **Review Reveal**: Expanded free window from 3 to **5 reviews per batch**, with 1 video ad per review or **1 Beer Credit to unlock the entire batch**.
    * **Ad Density**: Removed every-5th-card in-feed banners in History, keeping only the single bottom anchored banner.
  * **Live E2E Verification**:
    * **iOS Simulator (`iPhone 18 Pro Max`)**: `HEADLESS=1 ./scripts/run_ios_all_tests.sh --device "iPhone 18 Pro Max" integration_test/examine_scoresheet_test.dart` — **PASS (`01:09 +1: All tests passed!`)**.
    * **Android Emulator (`Pixel_8_API_37`)**: `./scripts/run_all_tests.sh integration_test/examine_scoresheet_test.dart` — **PASS (`00:57 +1: All tests passed!`)**.

---

## 2026-11-01 - Complete End-to-End iOS Scenarios Suite (`4/4` Parity on `ios-testing`)

* **Accomplished**:
  * **Comprehensive E2E iOS Suite (`integration_test/e2e_ios_scenarios_test.dart`)**:
    * Phase 1: Verified Beer Credit balance read/increment/restore (`getBeerCreditBalance()` / `earnBeerCredit()`), Dashboard Credit Bank UI, and `ProfileSettingsCopyWidget` (`API Integrations` tab -> Brewfather `Test Connection` & `BeerSmith & BeerXML` card).
    * Phase 2: Verified `parseAllBeerSmithRecipes` + `showBeerSmithImportSheet` (`Import Recipe` for `21A · American IPA`), Anonymous Feedback Request switch (`Brewer anonymous` / `Location anonymous`, zero CoreLocation prompts), `Download QR` saving PNG to iOS Photo Library (`Code saved successfully` via `Gal.putImageBytes` with `NSPhotoLibraryAddUsageDescription` in `Info.plist`), and `SameBeerModalWidget` (`Create Batch #2`).
    * Phase 3: Verified complete 4-step EZ Sensory Review flow (`Provide Feedback` -> `Start Evaluation` -> Judge Profile -> Appearance -> Aroma & Flavor -> 4-Star Overall Impression -> `FeedbackSummaryEZWidget` -> `Finish` persisting `status = 'DONE'` in Supabase).
    * Phase 4: Verified 50-point BJCP Pro Scoresheet (`FeedbackSummaryProWidget` -> `41/50`, `Excellent` tier badge, and all 5 scrollable BJCP category tabs: `Aroma`, `Appearance`, `Flavor`, `Mouthfeel`, `Overall impression`).
  * **Runner & App Hardening**:
    * Updated `scripts/run_ios_all_tests.sh` to pre-grant iOS Simulator `photos-add` and `photos` TCC permissions via `xcrun simctl privacy` and execute all **4** iOS integration suites by default (`4/4`).
    * Caught and fixed two real iOS app bugs in `beerjudgemobilev1`: missing `NSPhotoLibraryAddUsageDescription` in `ios/Runner/Info.plist` and a 36px `RenderFlex` bottom overflow in `lib/custom_code/widgets/qr_code_generator.dart`.

---

## 2026-11-01 - iOS Simulator Test Automation Parity (Xcode 27.2 & iOS 27.2)

* **Accomplished**:
  * **Turnkey iOS Automation Scripts (`scripts/`)**:
    * Authored `scripts/setup_ios_simulator.sh`: Verifies full Xcode 27.2 installation, CocoaPods (`1.17.0`), `iOS 27.2` Simulator runtime, `iPhone 18 Pro` simulator provisioning, and `flutter config --no-enable-swift-package-manager` alignment.
    * Authored `scripts/run_ios_smoke_test.sh`: Resolves & boots `iPhone 18 Pro` (or `--device`), opens `DeviceHub.app` / `Simulator.app`, syncs `smoke_test.dart`, and executes the smoke test.
    * Authored `scripts/run_ios_all_tests.sh`: Syncs and executes all 3 integration test suites sequentially on iOS Simulator (supporting `HEADLESS=1` and `--device`).
    * Added `--ios` / `ios` flag delegation to `scripts/run_smoke_test.sh` and `scripts/run_all_tests.sh`.
  * **Cross-Platform Integration Test Hardening (`integration_test/`)**:
    * Replaced `tester.pageBack()` calls on modal bottom sheets (`CreditPaywallBottomSheet` / `_PdfExportGateBottomSheet`) with cross-platform `NavigatorState.maybePop()` (`dismissModal`), preventing `CupertinoNavigationBarBackButton` lookup failures on iOS.
    * Updated `examine_scoresheet_test.dart` to target the `Feedback` tab and `BeersEvaluatedCardCopyWidget` directly rather than generic `InkWell` iteration (preventing unintended rewarded video ad triggers).
  * **Live Verification**:
    * **3/3 Suites Passed (`ALL iOS TESTS PASSED! (3/3)`)** on iOS 27.2 Simulator (`smoke_test.dart`, `examine_scoresheet_test.dart`, `create_request_test.dart`).
    * `flutter analyze integration_test/` passed with **0 issues**.
  * **OKF v0.2 Documentation**:
    * Authored [`knowledge/setup/ios_simulator.md`](setup/ios_simulator.md) and updated `knowledge/setup/index.md`, `knowledge/playbooks/smoke_test_runbook.md`, `knowledge/index.md`, `README.md`, `.cursorrules`, and `.cursor/rules/testing-environment.mdc`.

---

## 2026-10-11 - Test Automation Expansion (Scoresheets, Requests, & Seeder)

* **Accomplished**:
  * **Test Suites Implemented**:
    * Authored `integration_test/examine_scoresheet_test.dart`: End-to-end integration test validating the inspection of EZ and Pro scoresheets, enforcement of the 3-beer active history limit, Brewery Archive lock overlays, and the 3-ad printable PDF export gate.
    * Authored `integration_test/create_request_test.dart`: Integration test validating EZ vs PRO feedback request creation, lifetime free allowance checks (2 EZ, 1 PRO), and touchpoint paywalls.
  * **Unified Test Runner**:
    * Created `scripts/run_all_tests.sh`: Automatically synchronizes all integration tests into `beerjudgemobilev1/integration_test/` and executes the full suite on the Pixel 8 API 37 emulator.
  * **Canonical Fixtures & Seeder**:
    * Created `knowledge/dataset/dataset_a_fixtures.json`: Structured JSON capturing Ben's account, *Czech Trail Boss* (11 reviews), and Steve Sarkisian certified scoresheet baseline.
    * Created `scripts/seed_test_data.sh`: One-click verification and seeder script for Dataset A baseline.
* **Current State**:
  * All 3 core automated test playbooks now have corresponding executable Flutter integration tests.
  * Working trees clean and documented under Google OKF v0.2.

---

## 2026-10-11 - Scoresheet Architecture, Feedback Request Lifecycle, & Test Data Portability

* **Accomplished**:
  * **Test Data Deep Dive**:
    * Analyzed *Czech Trail Boss* (`4c8fd49b-...`) in Dataset A, confirming 18 evaluation records and 11 community evaluations from 10 distinct brewers (ratings 1–5 stars with distinct qualitative feedback).
    * Formalized the dual evaluation standard: **EZ-Eval** (1–5 star community feedback) vs **Pro-Eval** (50-point BJCP certified scoresheets from judges like Steve Sarkisian with scores 37–46).
  * **Architecture Specifications Added**:
    * Authored [`knowledge/architecture/scoresheets.md`](architecture/scoresheets.md): Comprehensive breakdown of `FeedbackSummaryProWidget` (5 BJCP category tabs: Aroma /12, Appearance /3, Flavor /20, Mouthfeel /5, Overall /10, tier badges, fault matrix, PDF generation) and `FeedbackSummaryEZWidget` (1–5 stars, tasting notes, PDF summary).
    * Authored [`knowledge/architecture/request_lifecycle.md`](architecture/request_lifecycle.md): Detailed lifecycle of creating feedback requests in `RequestEvaluationWidget`, covering EZ vs Pro selection, paywall credit verification (`ensureCreditOrPaywall`), database writes (`beers`, `batches`, draft `evaluations`), and dynamic short link generation.
  * **Data Portability Architecture**:
    * Authored [`knowledge/dataset/data_portability.md`](dataset/data_portability.md): Outlining portable fixture packaging (`fixtures/dataset_a/`), one-click CLI database seeders (`seed_test_data.sh`), and offline Supabase Docker execution to ensure test isolation for all engineers.
  * **Operational Test Playbooks Added**:
    * Authored [`knowledge/playbooks/examine_scoresheets_playbook.md`](playbooks/examine_scoresheets_playbook.md): Step-by-step verification procedure for inspecting both EZ and Pro BJCP scoresheets.
    * Authored [`knowledge/playbooks/create_request_playbook.md`](playbooks/create_request_playbook.md): Step-by-step verification procedure for creating EZ and Pro requests.
  * **Monetization & Community Economy Specification Added**:
    * Authored [`knowledge/architecture/monetization.md`](architecture/monetization.md): Documented the 3-batch lifetime allowance for free EZ requests, the "Review Reveal" friction mechanic (2–3 rewarded video ads to unlock 1 individual review beyond #3), authentic craft community messaging, and IAP pricing ($0.99 EZ credit, $1.49 Pro credit, $39.99/yr Pro sub).
* **Current State**:
  * Knowledge bundle 100% updated and aligned with Google OKF v0.2 standard.
  * Master Portfolio Index synchronized.
* **Next Steps**:
  * Implement automated integration test suites for examining scoresheets and creating requests.
  * Package fixture files in `fixtures/dataset_a/` and create `scripts/seed_test_data.sh`.

---

## 2026-10-11 - Testing Infrastructure Genesis & Dataset A Standardization

* **Accomplished**:
  * Established canonical `testing-setup` repository (`github.com/beerjudgemobile/testing-setup`) for turnkey test automation, emulator lifecycle, and MCP tooling.
  * Formally evaluated candidate Supabase accounts and locked in **Dataset A** ("Ben" - UUID `fc7645e7-e8ab-4c93-bba3-a13ced7af08d`) with 64 beers, 132 evaluations, and 50 multi-judge peer evaluations.
  * Implemented and verified comprehensive 6-stage Flutter integration smoke test (`integration_test/smoke_test.dart`).
  * Created turnkey shell automation: `setup_emulator.sh`, `setup_mcp.sh`, `run_smoke_test.sh`.
  * Authored Cursor rules (`.cursorrules` and `.cursor/rules/testing-environment.mdc`).
