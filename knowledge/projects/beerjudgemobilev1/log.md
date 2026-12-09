# Knowledge Bundle Update Log

## 2026-12-05 - Cross-Platform Android & iOS Full E2E Verification (`13/13` Green), UI Overflow Fixes & Steve QA Report (`feat/v1.0.23-resources-feedback`)

* **Verified Build**: `1.0.22+137` on branch `feat/v1.0.23-resources-feedback` (`d51cc39`), tested via canonical `beerjudgemobile/automation-testing` (`feat/v1.0.23-feedback-e2e`, `8e402b5`, `29` suites) on **Google Pixel 8 Emulator (`Pixel_8_API_37`, API 37)** and **iPhone 18 Pro Simulator** (`41` CocoaPods synced for `purchases_flutter: 10.13.1`).
* **Test Results**:
  * **Unit**: `59/59 PASS` · **Widget**: `26/26 PASS` (incl. `resources_and_feedback_ui_test.dart`).
  * **Android E2E**: `13/13 PASS` (incl. new `integration_test/resources_and_feedback_e2e_test.dart`).
  * **iOS E2E**: `13/13 PASS` (`0` failures on first run).
  * **Live Supabase API & RLS**: `6/8 PASS` (all 4 Master Scenarios, Brewfather 2-way writeback, `trg_users_data_protect_billing` tamper block & Edge Functions passed; `20261107_security_rls_and_judge_lookup.sql` still pending for Steve).
* **App Fixes Shipped (`d51cc39`)**:
  1. `lib/new_u_i/style_selector_copy/style_selector_copy_widget.dart`: Wrapped Free Style tab `Column` in `SingleChildScrollView` (fixed `5.8px` Android keyboard overflow).
  2. `lib/custom_code/widgets/qr_code_generator.dart`: Switched to `SingleChildScrollView` + fixed `180×180` `QRCode` box (fixed `11px` overflow & `0px` QR collapse on long beer names/Free Style descriptions).
  3. `lib/new_u_i/components/cards/evaluation_detail_card_copy/evaluation_detail_card_copy_widget.dart`: Added defensive `overallScore ?? totalScore ?? 0` fallback for EZ 5-star cards.
  4. `ios/Podfile.lock`: Synced RevenueCat CocoaPods for `purchases_flutter: 10.13.1`.
* **Co-Founder Report Saved to Google Drive**: `My Drive/BJM Summary Output/BJM_Steve_QA_Test_Report_2026-12-05.md` (full 10-area functional audit matrix, 29-script inventory, 7 physical-device manual checks, and Steve's 3 remaining Supabase backend items).
* **Next Steps**:
  1. Open PRs to merge `feat/v1.0.23-resources-feedback` (`beerjudgemobilev1`) and `feat/v1.0.23-feedback-e2e` (`automation-testing`) into `main` when ready.
  2. Have Steve apply `20261107_security_rls_and_judge_lookup.sql`, confirm `batches.brewfather_batch_id` + `/functions/v1/reset_password` OTP, and deploy `20261129_app_feedback.sql` + `submit-app-feedback` (then tighten `resources_and_feedback_e2e_test.dart` to strictly assert live DB insert).
  3. Complete the 7-item physical-device manual release sign-off before App Store / Play Store submission.

## 2026-11-30 - Repository Cleanup & OKF Knowledge Bundle Standardization (`main`)

* **Cleanup**:
  * Removed superseded Sept 2026 untracked generator scripts (`generate_full_audit.py`, `generate_knowledge.py`, `generate_missing_knowledge.py`), legacy handoff/pitch drafts (`STEVE_MASTER_HANDOFF.md`, `V1_MONETIZATION_PITCH.md`), and stale non-OKF stubs (`knowledge/index.local.bak`, `knowledge/core/`, `knowledge/specs/`, empty `knowledge/summaries/`).
  * Removed unreferenced tracked clutter (`scratch.dart`, `BJM_V1_Monetization_Strategy.md`).
  * Consolidated orphan `supabase_migrations/add_brewfather_recipe_id.sql` into `supabase/migrations/20260922_add_brewfather_recipe_id.sql`.
* **OKF Standardization**:
  * Standardized `knowledge/index.md`, `knowledge/app/index.md`, and `knowledge/playbooks/index.md` as clean progressive-disclosure indexes with relative links (no frontmatter on reserved `index.md` files).
  * Updated `knowledge/flutter_app.md` to reflect all canonical `supabase/migrations/` and `supabase/functions/` modules.
  * Replaced default FlutterFlow boilerplate in `README.md` with a concise project overview linking directly to the OKF Knowledge Bundle and handover docs.

## 2026-11-29 - Pre-Release Code Review, P0/P1 Hardening & `release/v1.0.22-build-137` Merge (`main`)

* **Context**: Conducted a full 4-track pre-release code review (Monetization & Release Config, Security & Supabase Backend, Core User Flows & Integrations, Static Analysis), verified live Supabase deployment status, fixed all app-side P0 blockers + high-impact P1 issues (`fa4271e`), and merged `origin/release/v1.0.22-build-137` (`02e42d2`: `1.0.22+137` build bump, `enable-swift-package-manager: false`, hardened `InlineBannerAdWidget`).
* **App-Side P0/P1 Fixes (`fa4271e`, 22 files)**:
  1. **RevenueCat Cold-Start & Apple Sign-In Identity Sync** (`main.dart`, `revenue_cat_util.dart`, `sign_in_with_apple.dart`): Sync `appUserID` at initialize, auth stream updates, and Apple Sign-In; guard anonymous `logOut()`; migrate deprecated SDK calls; gate `debugLogEnabled: !kReleaseMode`.
  2. **Cold-Launch `purchasePackage()` & Package Alignment** (`revenue_cat_util.dart`, `credit_paywall_bottom_sheet.dart`): Fetch offerings on demand, align `$rc_annual`/`$rc_monthly` with `sub_pro_annual`/`sub_pro_monthly`, fall back to cached `CustomerInfo` on `isEntitled` timeout, and stop popping a second paywall on user purchase cancellation.
  3. **Fail-Closed Credit Gate & No Premature Credit Burn** (`credit_gate.dart`, `request_evaluation_widget.dart`, `credit_paywall_bottom_sheet.dart`): Fail closed on Supabase query errors; pre-check credits non-destructively before `SameBeerModalWidget`; add `_isBusy` double-tap locks; stop unlocking PDFs on SSV timeout; add Apple 3.1.2 auto-renewal disclosure, Restore, Privacy & Terms links to `_AnnualUpsellSheet`.
  4. **Cross-Account Session Isolation & Apple Re-Auth Deadlock** (`credit_gate.dart`, `supabase_auth_manager.dart`, `delete_account_modal_widget.dart`, `on_boarding_widget.dart`): Stop writing unscoped unlock keys; wipe local unlocks & transient `FFAppState` on sign-out/delete; show Name field whenever `FFAppState().name.trim().isEmpty`.
  5. **Core Crash & Integration Hardening** (`evaluation_start_beer_widget.dart`, `get_long_link_from_short_link.dart`, `beer_inforamtion_classic_modal_widget.dart`, `batch_modal_widget.dart`, `request_evaluation_widget.dart`, `export_brewfather_comment.dart`, `brewfather_api.dart`, `qr_code_generator.dart`, `history_widget.dart`, `request_summary_widget.dart`, `beer_smith_xml_parser.dart`, `nav.dart`): Fixed `evalAnonymous!` crash + brewer anonymity check, QR UUID validation & `-1` cancel handling, bottom-sheet pop ordering, `evaluationProvider.reset()`, date-picker cancel preservation, Brewfather `try/catch` + 12s HTTP timeouts, `QrCodeGenerator` mounted guard, `History` `try/catch/finally`, `RequestSummary` `main=true` filter, BeerSmith `F_S_CATEGORY_NUMBER` precedence, and `debugLogDiagnostics: !kReleaseMode`.
* **Verification & Live Supabase Status**:
  * `flutter analyze --no-pub`: **0 errors** (`25` warnings/infos); `test/unit` + `test/widget`: **83/83 passing**; `live_master_scenarios_api_test.dart`: **4/4 passing** (`21s`).
  * Live Supabase (`ekpozszoqxvhtvdrihww.supabase.co`): `20261120_secure_credit_ledger.sql`, `20261107_user_unlocks_sync.sql`, and all 4 Edge Functions (`sync-brewfather-feedback`, `consume-beer-credit`, `grant-purchased-credits`, ECDSA `admob-ssv-webhook`) confirmed **LIVE**; `batches.brewfather_batch_id` and `20261107_security_rls_and_judge_lookup.sql` still pending for Steve.
  * Updated stale `Automation-Testing/*` doc pointers in `STEVE_RELEASE_NOTES.md` and `supabase/STEVE_SUPABASE_HANDOVER.md` to [`beerjudgemobile/automation-testing`](https://github.com/beerjudgemobile/automation-testing).
* **Additional Store-Readiness Polish (`1.0.22+137`)**:
  1. **iOS App Store Metadata & Privacy Manifest** (`ios/Runner/Info.plist`, `ios/Runner/PrivacyInfo.xcprivacy`): Renamed `CFBundleName` from `Beer Judge Mobile 2 NEW` to `Beer Judge Mobile`, added `NSUserTrackingUsageDescription`, and populated Apple's required Privacy Manifest (`NSPrivacyCollectedDataTypes` + `NSPrivacyAccessedAPITypes` `CA92.1`/`C617.1`/`35F9.1`/`E174.1`).
  2. **Strict Zero-Ad BJCP Safe-Zone Compliance** (`feedback_summary_e_z_widget.dart`, `feedback_summary_pro_widget.dart`, `overall_impression_ez_copy_widget.dart`, `overalll_impresion_pro_widget.dart`): Removed all banner ads (`InlineBannerAdWidget`) and interstitial ad calls (`showInterstitialAd`) from evaluation and scoresheet summary screens where BJCP style guidelines are referenced — passive banners now appear strictly on **Dashboard** and **History** only (`monetization.md` §7.1 & §7.2).
  3. **Reactive Pro Entitlements** (`revenue_cat_util.dart`, `inline_banner_ad_widget.dart`): Added `revenue_cat.isProNotifier` so active ad banners dispose and hide immediately when a user upgrades to Pro mid-session.
  4. **BJCP Style Guidelines Attribution Card** (`profile_settings_copy_widget.dart`, `ebd9c8f`): Added an **About & Style Guidelines** card at the bottom of the `Profile` tab displaying the **Copyright 2021** permission notice and clickable `https://www.bjcp.org` link per BJCP usage policy.
* **Session Handover (`2026-11-29`)**:
  * **Current State**: Both `origin/main` and `origin/release/v1.0.22-build-137` synced cleanly (`1.0.22+137`), `flutter analyze --no-pub` **0 errors**, `83/83` offline unit/widget tests passing, `4/4` live API master scenarios passing.
  * **Next Steps (Tomorrow on macOS)**:
    1. **Pull latest on Mac**: `git pull` in `beerjudgemobilev1` (`main`, `release/v1.0.22-build-137`, and `feat/v1.0.23-resources-feedback`) and `automation-testing` (`main`), plus `python3 ~/knowledge/scripts/sync_agy.py pull`.
    2. **Sync `ios/Podfile.lock`**: Run `cd ios && pod update PurchasesHybridCommon PurchasesHybridCommonUI RevenueCat` so CocoaPods matches `purchases_flutter: 10.13.1`.
    3. **Run Full Cross-Platform E2E Suite (Android + iOS)**: Execute `./scripts/run_full_cross_platform_qa.sh` from `~/automation-testing` on both Android (`Pixel_8_API_37`) and iOS (`iPhone 18 Pro` Simulator) to verify `1.0.22+137` (and preview `feat/v1.0.23-resources-feedback`).
    4. **Steve's Supabase DB Items**: Confirm Steve applied `batches.brewfather_batch_id` + `20261107_security_rls_and_judge_lookup.sql` (and server-side OTP on `/functions/v1/reset_password`), then re-run `live_rls_and_edge_security_test.dart` for `6/6` green.
* **Planned for `v1.0.23` (Documented in `STEVE_RELEASE_NOTES.md`)**:
  * **Universal Links / App Links** (`apple-app-site-association` + `assetlinks.json` + Associated Domains / verified intent filters).
  * **Native Supabase Auth Password Recovery** (replacing legacy `authentication_codes` + `/functions/v1/reset_password`).
  * **Dedicated QA/Dev Supabase Environment** (isolating automated QA from production).

---

## 2026-11-21 - Release-Prep Roll-Up (`release/v1.0.22-build-137` for PR into `main`)

* **Branch Policy**: Per team rule, all changes are committed and pushed to dedicated branches (`release/v1.0.22-build-137` and `Automation-Testing/*`) rather than directly to `main`, then merged into `main` later via PR.
* **Rolled Up from `origin/v1plusAPIs` (`5c5ad7a`) & `Automation-Testing/*` (`21c5d38`)**:
  1. **`pubspec.yaml` Build Number & SwiftPM Config**: Bumped `version:` from `1.0.22+77` to **`1.0.22+137`** (above Steve's last `1.0.22+136` store upload on `v1plusAPIs`) and added `flutter.config.enable-swift-package-manager: false` so `pod install` with `google_mobile_ads 6.0.0` + `webview_flutter_wkwebview` succeeds automatically on fresh macOS builds.
  2. **Anchored Banner Dispose & Height Guard ([`inline_banner_ad_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/components/inline_banner_ad_widget.dart))**: Merged Steve's `_disposed`, `_loadGeneration`, `_loadingAd`, and `ClipRect` height clamping (`32..0.2*screenHeight`, fallback `50.0`) with `main`'s release-safe `AdUnitIds.banner` lookup.
  3. **Updated Handover Links ([`STEVE_RELEASE_NOTES.md`](file:///Users/happylife/beerjudgemobilev1/STEVE_RELEASE_NOTES.md), [`STEVE_SUPABASE_HANDOVER.md`](file:///Users/happylife/beerjudgemobilev1/supabase/STEVE_SUPABASE_HANDOVER.md))**: Synced links to point Steve to `Automation-Testing/*` (`testing/STEVE_RUNNING_SUMMARY.md`, `testing/STEVE_QA_TEST_GUIDE.md`, and QA env item C) instead of the archived `~/testing-setup` directory.

---

## 2026-11-21 - 8 Production Resiliency, Layout & Lifecycle Fixes Uncovered by Canonical P0 + P1 QA Suites (`main`)

* **Context**: Consolidated all `27` automated QA suites (`7` unit, `5` widget, `3` live API/security, `12` on-device E2E) onto `testing-setup` (`main`) (`integration_test` added to `dev_dependencies` and staged QA paths added to `.gitignore` on `beerjudgemobilev1` `main`) and executed all 10 new P0 + P1 suites (`#1`–`#10`) against live Supabase + Android `Pixel_8_API_37`.
* **Production Bugs Caught & Fixed (`8` Total)**:
  1. **`Brewfather Not Connected` `AlertDialog` Crash ([`request_evaluation_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart))**: Replaced `FFButtonWidget` inside `AlertDialog.actions` with standard `ElevatedButton`, fixing a `LayoutBuilder does not support returning intrinsic dimensions` crash whenever an unconfigured user tapped `Brewfather`.
  2. **Email Invite Judge Anonymity & Counter Reset ([`request_feedback_summary_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/request_feedback_summary/request_feedback_summary_widget.dart))**: Fixed both EZ and Pro `Send Request` handlers so inviting a judge on an Anonymous Brewer batch initializes the judge's `DRAFT` row with `'anonymus': false` and `'type': styleType ?? 'CLASSIC'` (instead of pre-setting judge anonymity from brewer anonymity or writing `evaluationStyle` into `type`), and resets `_model.addedUsers = []` / `_model.counter = 0` on the EZ branch.
  3. **Pre-Migration `batches.brewfather_batch_id` Resiliency ([`request_evaluation_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart))**: Moved `brewfather_batch_id` out of `BatchesTable().insert` into post-insert `_tryAttachBrewfatherToBatch()`, preventing PostgREST `400` failures prior to Steve applying `ALTER TABLE public.batches ADD COLUMN brewfather_batch_id`.
  4. **Safe `restorePurchases()` Exception Guard ([`revenue_cat_util.dart`](file:///Users/happylife/beerjudgemobilev1/lib/flutter_flow/revenue_cat_util.dart))**: Widened `on PlatformException catch` to `catch (e)` so uninitialized/non-store platforms return `false` cleanly instead of throwing `MissingPluginException`.
  5. **History `EmptyRequestsWidget` Infinite-Height `ListView` Crash ([`empty_requests_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/empty/empty_requests/empty_requests_widget.dart))**: Changed outer `Container` `height: double.infinity` to `height: 240.0`, fixing a `BoxConstraints forces an infinite height` crash whenever `HistoryWidget`'s `Requests` tab is empty or filtered/searched to zero items.
  6. **History `EmptyFeedbackWidget` Infinite-Height `ListView` Crash ([`empty_feedback_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/empty/empty_feedback/empty_feedback_widget.dart))**: Applied the matching `height: 240.0` fix on `HistoryWidget`'s `Feedback` tab empty state.
  7. **Unmounted `BuildContext` Redirect Guards on Login & Logout ([`login_email_pass_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/login/login_email_pass/login_email_pass_widget.dart), [`profile_settings_copy_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/profile_settings_copy/profile_settings_copy_widget.dart))**: Added `if (!context.mounted) return;` checks after `authManager.signInWithEmail`, `GetProfileDataCall.call`, and `authManager.signOut` so `GoRouter` auth-stream redirects never trigger `"Looking up a deactivated widget's ancestor is unsafe"`.
  8. **Clickable Checkbox Group Labels for Faults & Style Filters ([`flutter_flow_checkbox_group.dart`](file:///Users/happylife/beerjudgemobilev1/lib/flutter_flow/flutter_flow_checkbox_group.dart))**: Wrapped the `Expanded` option text label in `GestureDetector(behavior: HitTestBehavior.opaque)` with `6px` vertical touch padding so tapping off-flavor names in `FaultsModalWidget` or style filters in `HistoryWidget` toggles the checkbox cleanly.
* **Live Supabase Status**: `live_rls_and_edge_security_test.dart` confirmed that `ekpozszoqxvhtvdrihww.supabase.co` still needs Steve to execute [`supabase/STEVE_SUPABASE_HANDOVER.md`](file:///Users/happylife/beerjudgemobilev1/supabase/STEVE_SUPABASE_HANDOVER.md) (§2–§6 migrations + Edge Function deploys + `/functions/v1/reset_password` server-side OTP check).

---

## 2026-11-20 - Pre-Release P0/P1 Security & Recipe Import Fixes (`fix/p0-p1-release-blockers`)

* **Context**: Exhaustive pre-release QA audit of `lib/`, `supabase/`, and all QA suites before the Recipe Import release.
* **P0 fixed**:
  1. **Server-authoritative Beer Credits** ([`20261120_secure_credit_ledger.sql`](file:///Users/happylife/beerjudgemobilev1/supabase/migrations/20261120_secure_credit_ledger.sql)): guard trigger blocks client writes to `beer_credits` / `plan` / usage counters; append-only `beer_credit_ledger`; atomic `consume_beer_credit` + `increment_usage_counter` RPCs; service-role-only `grant_beer_credits`; server-allowlisted QA RPCs; `user_unlocks` UPDATE policy.
  2. **`admob-ssv-webhook`**: Google ECDSA signature verification + `transaction_id` replay protection; credits the Supabase UID passed as SSV `userId`.
  3. **`consume-beer-credit`**: requires a real user JWT and only spends the caller's own credits.
  4. **New `grant-purchased-credits`**: credits purchases only after server-side RevenueCat verification (idempotent per transaction).
  5. **Ads**: new [`ad_unit_ids.dart`](file:///Users/happylife/beerjudgemobilev1/lib/flutter_flow/ad_unit_ids.dart) — release builds can never show Google test ads; Dashboard banner hidden for Pro; rewarded-ad timeout now covers loading only (not the 30s watch).
  6. **Cancelled recipe import no longer burns a Beer Credit** (`allowCreditAction(consume: false)` pre-check; charge in `_chargeRecipeImport()` after a recipe is picked).
* **P1 fixed**: `oldBeer` (History → Create new batch) `batch_number` trigger preservation; `brewfather_batch_id` persisted on all new `batches` rows; `sync-brewfather-feedback` (`batch_number` column, `beers.brewfather_recipe_id` fallback, 401/403 handling, UTF-8 Basic auth); Anonymous **Request** no longer masks a named **judge**; Brewfather recipes/batches paginate past the API's 10-item default; BeerSmith parser returns no recipes for empty/corrupt files (no fake "Imported beer"), unescapes entities, rejects impossible dates, handles UTF-8 BOM / UTF-16; Delete Account signs out + clears local unlock caches; History Feedback-tab filter state; Restore Purchases reports real outcome and re-syncs credits/unlocks.
* **Audit false positive**: `StyleSelectorCopyWidget` `.order('batch_created_at')` already sorts descending (postgrest-dart default `ascending: false`); made explicit.
* **Verification**: `flutter analyze` 0 errors; all 56 existing QA unit/widget tests pass; 8 new parser/ad-guard sanity checks pass.
* **Deploy**: see §6 of [`STEVE_SUPABASE_HANDOVER.md`](file:///Users/happylife/beerjudgemobilev1/supabase/STEVE_SUPABASE_HANDOVER.md) (migration + secrets + AdMob SSV + `--dart-define-from-file=admob.release.json`).
* **Next**: Step B — merge into `Automation-Testing/*`, build P0→P1 test suites, scrub hardcoded secrets, fix runner ordering / `-gpu auto`.

---

## 2026-11-16 - BeerSmith E2E Suite, `StyleSelectorCopyWidget` Classic/Free Style Confirmation & History/Scoresheet Navigation Ergonomics (`main` & `Automation-Testing/*`)

* **Accomplished**:
  1. **Always Route New Imported Beers Through `StyleSelectorCopyWidget` ([`request_evaluation_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart), [`style_selector_copy_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/style_selector_copy/style_selector_copy_widget.dart))**:
     - Updated `_createBrandNewBeer()` in `RequestEvaluationWidget` so new beers imported from BeerSmith or Brewfather always route to `StyleSelectorCopyWidget` rather than auto-skipping style confirmation.
     - On `StyleSelectorCopyWidget`, the imported recipe's BJCP style (e.g., `21A · American IPA` or `16B · Oatmeal Stout`) is pinned to the top of the `Classic Style` list so the brewer can confirm it in 1 tap (`Select Style`), pick a different Classic Style if the recipe had the wrong style number, or switch to the **`Free Style`** tab and enter a Free Style description.
  2. **Post-Insert `batches.batch_number` Preservation & Multi-Recipe `.bsmx` Material Fix ([`request_evaluation_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart), [`beersmith_import_sheet.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/components/modals/beersmith_import_sheet.dart))**:
     - Added a post-insert `BatchesTable().update({'batch_number': desiredBatchNo})` check in `_createBrandNewBeer()` and `_createBatchForExistingBeer()` so Supabase's `BEFORE INSERT` trigger on `public.batches` never resets an imported or manually entered `Batch #` (such as `Batch #3`) back to `1`.
     - Replaced the outer `Container` in `showBeerSmithImportSheet` (`beersmith_import_sheet.dart`) with a `Material` surface (`clipBehavior: Clip.antiAlias`) so `ListTile` items in multi-recipe `.bsmx` files render ink splashes cleanly with zero Flutter framework assertions.
  3. **History, `RequestSummaryWidget` & `FeedbackSummaryPro/EZ` Navigation Ergonomics ([`batch_modal_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/components/modals/batch_modal/batch_modal_widget.dart), [`request_summary_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/request_summary/request_summary_widget.dart), [`feedback_summary_pro_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/p_r_oeval/feedback_summary_pro/feedback_summary_pro_widget.dart), [`feedback_summary_e_z_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/e_zeval/feedback_summary_e_z/feedback_summary_e_z_widget.dart))**:
     - Updated `BatchModalWidget` (`Reprint Labels` drawer) to auto-pop (`Navigator.of(context).pop()`) before pushing `RequestSummaryWidget`, eliminating the leftover modal popup when navigating back to `History`.
     - Added a visible top-right `Home` icon button (`Icons.home_outlined`) and a persistent bottom bar (`Back to History` + `Home`) on `RequestSummaryWidget` across both the `Request Summary` and `Feedback list` tabs.
     - Updated `FeedbackSummaryProWidget` and `FeedbackSummaryEZWidget` with a top-right `Home` icon button and context-aware bottom actions: when viewing a completed evaluation from History (`status == 'DONE'`), they render **`Back to Feedback`** (`context.safePop()`) and **`Home`** (`context.goNamed(DashboardWidget.routeName)`), while preserving **`Finish`** when submitting a new `DRAFT` evaluation.
  4. **Turnkey BeerSmith Sample Fixtures & E2E Suites (`testing/fixtures/beersmith/`, [`seed_beersmith_samples.sh`](file:///Users/happylife/beerjudgemobilev1/testing/scripts/seed_beersmith_samples.sh), [`beersmith_e2e_test.dart`](file:///Users/happylife/beerjudgemobilev1/integration_test/beersmith_e2e_test.dart), [`history_navigation_e2e_test.dart`](file:///Users/happylife/beerjudgemobilev1/integration_test/history_navigation_e2e_test.dart))**:
     - Added `west_coast_ipa_batch1.bsmx`, `bohemian_pilsner_batch2.xml`, and `homebrew_club_flight_pack.bsmx` plus automatic device seeding in `run_app.sh` and `seed_beersmith_samples.sh`.
     - Verified both `integration_test/beersmith_e2e_test.dart` (full 2-label EZ Anonymous Free Style + Pro Classic Style creation, History QR Reprint check, judge scanning, and History review check) and `integration_test/history_navigation_e2e_test.dart` (fast 25s History -> Reprint QR -> EZ & Pro Scoresheets -> `Back to Feedback` -> `Back to History` -> `Home` check) on **both Android (`emulator-5554` / `Pixel_8_API_37`) and iOS (`iPhone 18 Pro` Simulator `E15869F7-6FB3-4CEC-8FB7-CBF1BD06C4DD`)**.
     - Added [`STEVE_RELEASE_NOTES.md`](file:///Users/happylife/beerjudgemobilev1/STEVE_RELEASE_NOTES.md) at the repository root on `main` (`0006001`) and updated [`run_ios_suite.sh`](file:///Users/happylife/beerjudgemobilev1/testing/scripts/run_ios_suite.sh) & [`run_android_suite.sh`](file:///Users/happylife/beerjudgemobilev1/testing/scripts/run_android_suite.sh) on `Automation-Testing/ios-testing` & `Automation-Testing/android-testing` (`6e28083`).

---

## 2026-11-15 - Evening Session Wrap-up: Clean Branch Separation (`main` vs `Automation-Testing/*`), Supabase Admin Handover, `BeerSmith` Button Rename & Stale Draft Cleanup

* **Accomplished**:
  1. **Branch Reorganization (`main` vs. `Automation-Testing/android-testing` & `Automation-Testing/ios-testing`)**:
     - Separated clean production app code (`lib/`, `supabase/`, `android/`, `ios/`, `knowledge/`) onto **`origin/main`** (`26691e2`) with zero QA test harness clutter.
     - Grouped the full cross-platform QA suites (`testing/`, `integration_test/`, `test/`) under the **`Automation-Testing/`** branch namespace (**`origin/Automation-Testing/android-testing`** and **`origin/Automation-Testing/ios-testing`**) and deleted the old root-level `qa-testing` and `ios-testing` branches on GitHub.
  2. **Supabase Admin Handover for Steve ([`STEVE_SUPABASE_HANDOVER.md`](file:///Users/happylife/beerjudgemobilev1/supabase/STEVE_SUPABASE_HANDOVER.md))**:
     - Authored a complete Cursor-ready handover guide covering the 3 SQL migrations (`20260923_v1_import_credits.sql`, `20261107_security_rls_and_judge_lookup.sql`, `20261107_user_unlocks_sync.sql`), view column updates (`new_evaluation_view` / `user_view`), and deployment of the 3 Edge Functions (`sync-brewfather-feedback`, `consume-beer-credit`, `admob-ssv-webhook`).
  3. **UI Polish — Renamed `'Upload BeerSmith File'` to `'BeerSmith'` ([`request_evaluation_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart))**:
     - Renamed the import button on `RequestEvaluationWidget` from `'Upload BeerSmith File'` to `'BeerSmith'` (matching `'Brewfather'` right next to it) so it never truncates on narrow screens.
  4. **Stale Draft Cleanup & Full History Verification in [`brewfather_pro_e2e_test.dart`](file:///Users/happylife/beerjudgemobilev1/integration_test/brewfather_pro_e2e_test.dart)**:
     - Added cleanup of stale `status = 'DRAFT'` evaluations in `new_evaluation_view` (such as leftover `"Happy Lite"` drafts) and extended Step 4 to walk through `Evaluation History -> Sample Blonde Ale -> Batch: 1 -> Feedback list -> Homebrew Mike's Scoresheet`.
* **Next Steps (Resume Point)**:
  1. **Anonymous Request & Anonymous Judge Feedback E2E Coverage**:
     - Extend `brewfather_pro_e2e_test.dart` so one of the fellow homebrewers submits feedback with `Provide Anonymous Feedback: Yes` (`Anonymous Judge` in Brewfather notes and `Anonymous` in `Feedback list`) and add an Anonymous Request (`Switch` ON) batch verification.
  2. **Steve's Supabase Deployment**:
     - Have Steve run [`supabase/STEVE_SUPABASE_HANDOVER.md`](file:///Users/happylife/beerjudgemobilev1/supabase/STEVE_SUPABASE_HANDOVER.md) in Cursor to deploy `sync-brewfather-feedback` and apply the RLS/unlock migrations.

---

## 2026-11-15 - Batch # Capture, Duplicate-Batch Re-use Modal & 3-Judge EZ Bottle Label Brewfather E2E (`qa-testing` / `ios-testing`)

* **Accomplished**:
  1. **Visible `Batch #` Capture & Duplicate-Batch Anchoring ([`request_evaluation_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart), [`same_beer_modal_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/components/modals/same_beer_modal/same_beer_modal_widget.dart))**:
     - Unhid the **`Batch #`** input field on `RequestEvaluationWidget` (defaulting to `'1'`, auto-populated with `batchNo` when importing a Brewfather Batch or BeerSmith recipe, and synced to `evaluationProvider.batchNumber`).
     - Added `_openExistingBatchSummary()` and `onUseExistingBatch` to `SameBeerModalWidget` so when a beer name already exists and the requested `Batch #` already exists (e.g., `Batch #1`), the brewer can either re-use the existing `Batch #1` QR label (`Use Existing Batch #1 Label`) or create the next batch (`Batch #2`).
  2. **Batch-Anchored Brewfather 2-Way Feedback Summary Format & Parent Recipe Notes Write-Back ([`brewfather_api.dart`](file:///Users/happylife/beerjudgemobilev1/lib/custom_code/actions/brewfather_api.dart), [`export_brewfather_comment.dart`](file:///Users/happylife/beerjudgemobilev1/lib/custom_code/actions/export_brewfather_comment.dart), [`sync-brewfather-feedback/index.ts`](file:///Users/happylife/beerjudgemobilev1/supabase/functions/sync-brewfather-feedback/index.ts))**:
     - Updated `BrewfatherApiService.buildFeedbackMarkdown()` and `bjcpDescriptorForScore()` to format outbound feedback notes with the batch number, judge name, summary score/rating, and clickable scoresheet link:
       - **Pro (`/50`)**: `🍺 **Beer Judge Mobile Feedback** from **<Judge>** for **Batch #<N>** — **Summary Score: <score>/50 (<BJCP Descriptor>)**: [View Official Scoresheet](<link>)`
       - **EZ (`/5 ★`)**: `🍺 **Beer Judge Mobile Feedback** from **<Judge>** for **Batch #<N>** — **Summary Rating: <stars>/5 ★**: [View Official Scoresheet](<link>)`
     - Updated `BrewfatherApiService.syncBatchFeedback()` and `sync-brewfather-feedback/index.ts` so when `PATCH /v2/batches/:id` returns `"Nothing to update"` (because Brewfather Public API v2 restricts Batch `PATCH` to `status` and `measured*` fields), it extracts `recipe._id` and `batchNo` from `GET /v2/batches/:id` and writes the batch-anchored feedback note to the parent Recipe's `notes` via `PATCH /v2/recipes/:id`.
     - Updated `FeedbackSummaryEZWidget` and `FeedbackSummaryProWidget` to `await exportBrewfatherCommentIfLinked(..., batchNumber: bodyNewEvaluationViewRow.batchNumber)` on `Finish`.
  3. **Real-Life 3-Judge EZ Bottle Label E2E Scenario ([`brewfather_pro_e2e_test.dart`](file:///Users/happylife/beerjudgemobilev1/integration_test/brewfather_pro_e2e_test.dart))**:
     - Executed and verified the full multi-judge EZ bottle label workflow on the Android Emulator (`emulator-5554`): marked `Sample Blonde Ale` (`Batch #1`, `onGE8wi1OtFBqihpcsBaC98JQKgnum`) as `Completed` in Brewfather, imported `Sample Blonde Ale` (`Batch #1`) into Beer Judge Mobile, generated and downloaded a single `Batch #1` EZ Bottle QR Label (`ba44a40e-7c23-43c1-aa68-c46af03365e3`), had 3 fellow homebrewers (`Homebrew Mike` `5/5 ★`, `Cascade Sarah` `4/5 ★`, `Malty Dave` `5/5 ★`) scan that same `Batch #1` QR label via `Provide Feedback -> Scan`, and verified all 3 feedback links live in Brewfather under `Recipes -> Sample Blonde Ale -> Notes`.

---

## 2026-11-15 - Session Wrap-up (`qa-testing` / `ios-testing`)

* **Accomplished**:
  1. **Cross-Platform QA Hub (`testing/`) & Master Scenarios Matrix**:
     - Created the `qa-testing` branch and organized `test/` into `test/unit/` (`31` tests), `test/widget/` (`24` tests), and `test/live_api/` (`2` full-cycle live suites), plus platform-split reports (`testing/results/shared/`, `testing/results/ios/`, `testing/results/android/`) and runner scripts (`testing/scripts/`).
     - Upgraded [`live_master_scenarios_api_test.dart`](file:///Users/happylife/beerjudgemobilev1/test/live_api/live_master_scenarios_api_test.dart) and [`e2e_full_scenarios_test.dart`](file:///Users/happylife/beerjudgemobilev1/integration_test/e2e_full_scenarios_test.dart) to cover the full 2×2 matrix of **EZ vs. Pro** × **Classic Style (`CLASSIC`) vs. Free Style (`FREE`)** across both Request Feedback and Provide Feedback, Simulated QR Code Scanning (`MethodChannel('flutter_barcode_scanner')`), Pro (`/50`) & EZ (`/5 ★`) PDF generation (`fill_pdf_new`) + email delivery (`send_mail`), and 100% unlocked History (`Requests` tab + Reprint QR + `Feedback list` + `Feedback` tab).
  2. **Dashboard Beer Credits & `+ Earn (30s Ad)` Contrast + Overlap Fix ([`dashboard_widget.dart`](file:///Users/happylife/beerjudgemobilev1/lib/new_u_i/pages/home/dashboard/dashboard_widget.dart))**:
     - Updated `+ Earn (30s Ad)` to use dark espresso text (`#1F140E`) on a warm light cream background (`#FDF1E6`) with a `#D99B72` border (`>11:1` AAA contrast), constrained to `maxWidth: 148.0` alongside an `Expanded` Beer Credits column (`0` overflow at `360px` width and `1.2x` font scale).
  3. **Live Brewfather Recipe Import -> Pro Evaluation (`44/50`) & BJCP `categoryNumber` Fix ([`brewfather_api.dart`](file:///Users/happylife/beerjudgemobilev1/lib/custom_code/actions/brewfather_api.dart), [`live_brewfather_full_cycle_test.dart`](file:///Users/happylife/beerjudgemobilev1/test/live_api/live_brewfather_full_cycle_test.dart))**:
     - Fixed `styleIdFromBrewfatherStyle()` to prioritize `style['categoryNumber']` (`"18"`) over `style['category']` (`"Pale American Ale"`), resolving live Brewfather `"Sample Blonde Ale"` (`id: default-ae116202f1f0fd4eba78ca3297751b71`) to BJCP **`18A` (`Blonde Ale`)**.
     - Created and preserved the live Brewfather Pro Request & `44/50` Pro Evaluation in Supabase (`beerId: 29201869-d2d3-44fb-a9b1-79567920397f`, `batchId: 50e76913-ce60-4c5d-91fe-1c62f13770b6`, `judgeEvalId: 46896f74-ab61-4510-98b9-e9087322c223`), generated its public PDF scoresheet (`evaluation_46896f74-ab61-4510-98b9-e9087322c223.pdf`, `HTTP 200`), and sent the scoresheet email (`send_mail`, `HTTP 200`).
* **Current State**:
  - **Active Branches**: `qa-testing` and `ios-testing` (both synced and pushed to `origin`).
  - **Build & Test Health**: `flutter analyze` clean; **`57/57`** unit, widget, and live API tests passing (`./testing/scripts/run_unit_and_api_tests.sh`).
  - **Background Daemons**: `0` running (`yt_studio.sh` stopped cleanly).
* **Next Steps (Resume Point)**:
  1. **Live Brewfather Batch `tasteNotes` / `tasteRating` Write-Back Verification**:
     - In [Brewfather](https://web.brewfather.app), open **Recipes -> `"Sample Blonde Ale"`** and click **"Brew"** to create **Batch #1** (and confirm the Brewfather API key has the **Edit Batches** scope enabled).
     - Run:
       ```bash
       flutter test test/live_api/live_brewfather_full_cycle_test.dart --dart-define=KEEP_TEST_DATA=true --reporter expanded
       ```
       to write `tasteNotes` (`"Feedback received from Big Belly Ben. Score: 44/50 - [Link to Feedback](...)"`) and `tasteRating` (`4`) directly into the live Brewfather Batch's **Tasting Notes** box and verify it in the Brewfather UI.

---

## 2026-11-15 - 3-Tab Profile Settings, 2-Way Brewfather Sync, 5-Step Pro Evaluation Suite & 100% Unlocked History (`qa-testing` / `ios-testing`)

* **Brewfather Recipe Import -> Pro Evaluation Full-Cycle & BJCP `categoryNumber` Fix (`brewfather_api.dart`, `test/live_api/live_brewfather_full_cycle_test.dart`, `integration_test/e2e_full_scenarios_test.dart`, `test/unit/import_parsers_test.dart`)**:
  - Fixed `styleIdFromBrewfatherStyle()` in `lib/custom_code/actions/brewfather_api.dart` to prioritize `style['categoryNumber']` (`"18"`) over `style['category']` (`"Pale American Ale"`), ensuring live Brewfather API v2 recipes (such as `"Sample Blonde Ale"`) resolve to BJCP `18A` (`Blonde Ale`) rather than `"PaleAmericanAleA"`.
  - Upgraded `test/live_api/live_brewfather_full_cycle_test.dart` to connect to the live Brewfather account, import `"Sample Blonde Ale"` (`id=default-ae116202f1f0fd4eba78ca3297751b71`, `styleId=18A`), create a linked **Pro Request** (`evaluation_style='PRO'`, `style_type='CLASSIC'`, `main=true`, `status='DONE'`), verify QR short-link resolution, complete a **5-Step Pro Evaluation** (`11 + 3 + 18 + 4 + 8 = 44/50`, `main=false`, `status='DONE'`), generate & verify the public Pro Scoresheet PDF (`fill_pdf_new` -> `evaluation_46896f74-ab61-4510-98b9-e9087322c223.pdf`, `2,014,753 bytes`, `HTTP 200`), send the Pro Scoresheet email (`send_mail`, `HTTP 200`), execute 2-way Brewfather sync, and verify all History views (`beer_requests_view`, `new_evaluation_view`, `history_evaluation_view`).
  - Added Phase `2C` to `integration_test/e2e_full_scenarios_test.dart` to tap the `Brewfather` button on `RequestEvaluationWidget`, select `"Sample Blonde Ale"` from `showBrewfatherImportSheet`, switch to `Pro Evaluation`, and create the Pro Classic Request end-to-end.
* **Dashboard Beer Credits & `+ Earn (30s Ad)` Button Contrast + Layout Overlap Fix (`dashboard_widget.dart`, `test/widget/settings_integrations_ui_test.dart`)**:
  - Updated the `+ Earn (30s Ad)` button on `DashboardWidget` to use a crisp dark espresso font (`#1F140E`) on a warm light cream background (`#FDF1E6`) with a subtle border (`#D99B72`, `1.2px`), achieving >11:1 WCAG AAA contrast.
  - Prevented horizontal overlap/crowding inside the Beer Credits container on narrow phones (`360px`) and elevated system font scales (`1.2x`) by wrapping the left `Row`/`Column` in `Expanded` with ellipsis truncation and constraining the `+ Earn (30s Ad)` button (`maxWidth: 148.0`), plus wrapping header greeting, 2×2 grid card labels, and footer text in `Flexible` (`57/57` unit, widget & live API tests passing).
* **Master Scenarios Matrix Upgrade (`test/live_api/live_master_scenarios_api_test.dart`, `integration_test/e2e_full_scenarios_test.dart`, `integration_test/examine_scoresheet_test.dart`, `style_selector_copy_widget.dart`, `beer_inforamtion_classic_modal_widget.dart`)**:
  - Upgraded the QA test suite to cover the full 2×2 matrix of **EZ vs. Pro** × **Classic Style (`CLASSIC`) vs. Free Style (`FREE`)** across both **Request Feedback** and **Provide Feedback**.
  - Added **Simulated QR Code Scanning** (`MethodChannel('flutter_barcode_scanner')` -> `scanBarcode`) in `integration_test/e2e_full_scenarios_test.dart` so tapping **`Scan`** on `EvaluationStartBeerWidget` returns the brewer's generated QR URL (`https://beerjudgemobile.com/app-download/?page=EVAL&id=<batchId>`), exercising `getLongLinkFromShortLink` -> `batchFromUrl` -> `NewEvaluationViewTable` -> `EvaluationsTable().insert` (`status='DRAFT'`) -> `StartEvaluationModalWidget` (`Start Evaluation`).
  - Verified both **Pro** (`/50`) and **EZ** (`/5 ★`) scoresheet PDF generation (`fill_pdf_new` -> `https://ekpozszoqxvhtvdrihww.supabase.co/storage/v1/object/public/PDF/output/evaluation_<id>.pdf`, `HTTP 200`) and email delivery (`send_mail`, `HTTP 200`) across all 4 matrix combinations (`EZ Classic`, `EZ Free`, `Pro Classic`, `Pro Free`).
  - Verified end-to-end **History (`Requests` & `Feedback` tabs)**: `Requests` tab (`beer_requests_view`) -> `BatchModalWidget` (`Reprint Labels` / `beer_batches`) -> `RequestSummaryWidget` (`Request Summary` tab with `QrCodeGenerator` + `Download QR` / `Share link` for reprinting labels, and `Feedback list` tab with `BatchConsensusSummaryCard` + all received reviews), and `Feedback` tab (`history_evaluation_view`) listing all evaluations previously provided by the judge.
  - Replaced blocking `getCurrentUserLocation` calls in `StyleSelectorCopyWidget` (`Free Style`) and `BeerInforamtionClassicModalWidget` (`Classic Style`) with `getNonIntrusiveUserLocation()` so style selection never triggers a blocking OS location permission dialog during automated E2E runs (`56/56` unit, widget & live API tests passing).
* **Cross-Platform QA Hub & Organized Test Hierarchy (`testing/`, `test/unit/`, `test/widget/`, `test/live_api/`, `integration_test/e2e_full_scenarios_test.dart`)**:
  - Created the `qa-testing` branch and organized `test/` into three clean sub-suites: `test/unit/` (parsers, duplicate batch math, security RLS, Brewfather mocks & WCAG AA theme), `test/widget/` (`360px` & iPhone UI widget tests for 5-step Pro Evaluation, History monetization, 3-Tab Settings, and Cloud Unlocks/Consensus), and `test/live_api/` (`live_brewfather_full_cycle_test.dart`).
  - Renamed `integration_test/e2e_ios_scenarios_test.dart` to `integration_test/e2e_full_scenarios_test.dart` and created `testing/` with executable runner scripts (`run_unit_and_api_tests.sh`, `run_ios_suite.sh`, `run_android_suite.sh`, `run_full_cross_platform_qa.sh`), platform-split reports (`testing/results/shared/`, `testing/results/ios/`, `testing/results/android/`), and the Master Verification Matrix at `testing/README.md`.
* **Live Brewfather Full-Cycle Test Suite & Recipe-to-Batch Resolution (`test/live_api/live_brewfather_full_cycle_test.dart`, `brewfather_api.dart`, `request_evaluation_widget.dart`, `supabase/functions/sync-brewfather-feedback/index.ts`, `test/unit/security_brewfather_theme_test.dart`)**:
  - Created `test/live_brewfather_full_cycle_test.dart` that authenticates with live Supabase (`ben+tester2@beerjudgemobile.com`), loads stored Brewfather credentials from `users_data`, verifies `BrewfatherApiService.testConnection()`, fetches live Batches & Recipes (`"Sample Blonde Ale"` `18A` and `"Happy Lite"`), creates linked `beers`, `batches`, and `evaluations` (`brewfather_batch_id`) in Supabase, completes a 5-step Pro Evaluation (`11 + 3 + 18 + 4 + 8 = 44/50`, `status='DONE'`), executes outbound 2-way sync against `api.brewfather.app/v2`, and cleans up all test rows (`55/55` tests passing).
  - Removed `'brewfather_batch_id'` from `BatchesTable().insert` in `request_evaluation_widget.dart` after verifying against live Supabase PostgREST that `public.evaluations` is the canonical table storing `brewfather_batch_id`.
  - Added `_findBatchIdForRecipe()` in `BrewfatherApiService.syncBatchFeedback` and `sync-brewfather-feedback/index.ts` so if a brewer imports a Brewfather Recipe ID and later brews a Batch of that Recipe in Brewfather, 2-way sync automatically resolves the brewed Batch (`recipe._id == recipeId`) and writes `tasteNotes` / `tasteRating` to `PATCH /v2/batches/{matchedBatchId}`. When no Batch has been brewed yet in Brewfather, `_syncRecipeFeedback` gracefully handles `HTTP 403` on read-only `/v2/recipes/{id}` without throwing a false `Unauthorized` exception.
* **5-Step Pro Evaluation UI Fixes & Automated Test Suite (`overalll_impresion_pro_widget.dart`, `describe_flavor_pro_widget.dart`, `describe_aroma_pro_widget.dart`, `describe_appearance_pro_widget.dart`, `test/pro_evaluation_flow_test.dart`, `integration_test/e2e_ios_scenarios_test.dart`, `test/widget_test.dart`)**:
  - Fixed copy-paste header bug in `OveralllImpresionProWidget` where the top bar displayed `'Describe the Mouthfeel'` instead of `'Overall Impression'`, and added a `'Back'` button to the bottom bar matching steps 1–4.
  - Fixed `'null/50'` initial score display and `360px` horizontal `Row` overflow in `OveralllImpresionProWidget` by rendering `'${_model.score ?? 0}/50'` inside a `Wrap`.
  - Fixed copy-paste hint text on `DescribeFlavorProWidget` (`'Comment on aroma'` -> `'Comment on flavor'`).
  - Created `test/pro_evaluation_flow_test.dart` covering all 5 Pro Evaluation steps on a `360px × 800px` viewport (`DescribeAromaProWidget`, `DescribeAppearanceProWidget`, `DescribeFlavorProWidget`, `DescribeMouthfeelProWidget`, `OveralllImpresionProWidget`), fault toggle gating, `/12`, `/3`, `/20`, `/5`, `/10` score bounds, and live `/50` score calculation, and expanded Phase 4 of `integration_test/e2e_ios_scenarios_test.dart` to walk interactively through all 5 steps (**`54/54` tests passing**).
* **2-Way Brewfather Sync Hardening & Automated Test Verification (`evaluation_state.dart`, `request_evaluation_widget.dart`, `style_selector_copy_widget.dart`, `beer_inforamtion_classic_modal_widget.dart`, `request_feedback_summary_widget.dart`, `evaluation_start_beer_widget.dart`, `brewfather_api.dart`, `export_brewfather_comment.dart`, `supabase/functions/sync-brewfather-feedback/index.ts`, `test/security_brewfather_theme_test.dart`, `integration_test/e2e_ios_scenarios_test.dart`, `knowledge/app/brewfather_integration.md`)**:
  - Added `effectiveBrewfatherId` (`brewfatherBatchId ?? brewfatherRecipeId`) and `clearBrewfatherIds()` to `EvaluationNotifier`, clearing stale Brewfather IDs when importing a BeerSmith XML file or initializing `RequestEvaluationWidget`.
  - Fixed `BatchesTable().insert` and `EvaluationsTable().insert` across all creation paths (`oldBeer`, `_createBatchForExistingBeer`, `_createBrandNewBeer`, `StyleSelectorCopyWidget` Free Style, `BeerInforamtionClassicModalWidget` Classic Style, `RequestFeedbackSummaryWidget` Email Invites, and `EvaluationStartBeerWidget` QR scans) so `brewfather_batch_id` is persisted onto both `batches` and `evaluations` for both Brewfather Batches and Brewfather Recipes.
  - Added sibling-evaluation fallback resolution in `exportBrewfatherCommentIfLinked` and `sync-brewfather-feedback`, plus duplicate-note idempotency and injectable `httpClient` in `BrewfatherApiService.syncBatchFeedback`.
  - Expanded `test/security_brewfather_theme_test.dart` and `integration_test/e2e_ios_scenarios_test.dart` to test 1-way batch/recipe import, `EvaluationNotifier` state transitions, 2-way `PATCH /v2/batches/{id}` sync (PRO `/50` and EZ `/5 ★`), duplicate-note idempotency, and `404` -> `PATCH /v2/recipes/{id}` fallback (`47/47` unit/widget tests passing).
* **3-Tab Profile Settings (`profile_settings_copy_widget.dart`, `test/settings_integrations_ui_test.dart`, `knowledge/app/settings.md`)**:
  - Split `ProfileSettingsCopyWidget` into 3 top-level tabs (`Profile` | `Brewfather API` | `BeerSmith`) so the `Brewfather API` tab (`tab: 1`) has 100% of the screen with zero BeerSmith content, and `BeerSmith` (`tab: 2`) lives on its own dedicated top-level tab.
* **Removed History Archive & Review Reveal Locks (`credit_gate.dart`, `history_widget.dart`, `request_summary_widget.dart`, `paywall_widget.dart`, `test/history_monetization_test.dart`, `knowledge/app/monetization.md`)**:
  - Removed the `Brewery Archive · Tap to Unlock` lock overlay on `HistoryWidget` (`Requests` tab) and updated `isArchiveBeerUnlocked()` to always return `true` so every brew a user creates stays permanently open, searchable, and comparable in History.
  - Updated `isReviewUnlocked()` and `RequestSummaryWidget._loadFeedbackList()` so **100% of received reviews** on any created batch (`indices 0..N`) are immediately visible and included in `BatchConsensusSummaryCard` with zero post-batch review locks.
  - Updated `PaywallWidget`'s `FREE` tier feature list from `'5 Recent Brews in Active History'` to `'Full Evaluation & Brew History'`.
  - **Verification**: `flutter analyze` passed with **0 issues**; **43/43** project unit & widget tests passing.

## 2026-11-07 - Settings Integrations Provider Pill Switcher & Point-of-Use BeerSmith Help (`ios-testing`)

* **Decluttered `API Integrations` Tab (`profile_settings_copy_widget.dart`, `request_evaluation_widget.dart`, `test/settings_integrations_ui_test.dart`)**:
  - Replaced stacked Brewfather + BeerSmith cards in `ProfileSettingsCopyWidget` (`API Integrations` tab) with a segmented **`Brewfather` | `BeerSmith / XML`** pill switcher (`_selectedIntegrationIndex`), giving **Brewfather** 100% of the viewport by default with zero BeerSmith crowding.
  - Streamlined `_buildBrewfatherCard`: cached `_userViewFuture` in `initState` to eliminate reload flashes on `setState`, hid `Disconnect Brewfather` when credentials are empty, and turned `Where do I find my User ID & API Key?` into a state-aware collapsible accordion (auto-expanded on first setup, auto-collapsed once credentials exist).
  - Upgraded the **`BeerSmith / XML`** view with a `No API Key Needed` badge, 3-step `.bsmx` / BeerXML `.xml` export guide, and a direct **`Create Request & Upload File`** CTA, plus added a `?` export-help bottom sheet (`_showBeerSmithExportHelpSheet`) beside **`Upload BeerSmith File`** on `RequestEvaluationWidget`.
  - **Verification**: `43/43` unit & widget tests passing (including `360px` viewport assertions in `test/settings_integrations_ui_test.dart`).

## 2026-11-07 - Cloud-Synced Unlocks, Batch Consensus Card, Unified Paywall Toggle & Realtime UX (`ios-testing`)

* **4. Cloud-Synced Paid Unlocks (`supabase/migrations/20261107_user_unlocks_sync.sql`, `credit_gate.dart`, `dashboard_widget.dart`, `history_widget.dart`, `request_summary_widget.dart`)**:
  - Added RLS-protected `public.user_unlocks` table (`user_id`, `unlock_type`, `target_id`) and `syncUserUnlocksFromCloud()` + `_persistCloudUnlock()` in `credit_gate.dart`.
  - Maintained user-scoped (`<key>_<uid>`) and legacy `SharedPreferences` local caching so paid Beer Credit and Rewarded Ad unlocks (`archive_beer`, `pdf_export`, `evaluation`, `review_batch`) render instantaneously offline while surviving app reinstalls and syncing across iPhone, iPad, and Android.
* **5. Batch Sensory Consensus Summary Card (`batch_consensus_summary_card.dart`, `request_summary_widget.dart`)**:
  - Added `BatchConsensusSummaryCard` (`BatchConsensusStats.fromEvaluations`) at the top of `RequestSummaryWidget`'s `Feedback list` tab.
  - Displays panel-wide mean score (`/50` + quality tier for PRO; `/5 ★` + tier for EZ), 5-category sensory sub-score chips (`Aroma /12`, `Appear. /3`, `Flavor /20`, `Mouthfeel /5`, `Overall /10`), deduplicated flagged off-flavor counts (e.g., `Diacetyl (2)`), and an explicit indicator when locked #6+ reviews are excluded.
* **6. Unified Paywall Flows (`welcome_allowance_sheet.dart`, `on_boarding_widget.dart`, `paywall_widget.dart`)**:
  - Replaced `RevenueCatUI.presentPaywallIfNeeded('pro')` at the end of `OnBoardingWidget` with `showWelcomeAllowanceSheet(context)` (`WelcomeAllowanceSheet`), welcoming brewers with *"Judging Others’ Beer is 100% Free Forever"* and *"3 Free Batches on the House"* (`0` `"BJCP"` references).
  - Upgraded `PaywallWidget` with a segmented `Monthly` (`$4.99 / Month`) | `Annual · Save 33%` (`$39.99 / Year ($3.33/mo)`) toggle wired to `annual` / `monthly` RevenueCat packages.
* **7. Parallelized Startup/History Queries, Pull-to-Refresh & Live Realtime Updates (`dashboard_widget.dart`, `history_widget.dart`, `request_summary_widget.dart`)**:
  - Parallelized sequential Supabase + RevenueCat + cloud-unlock calls via `Future.wait` in `DashboardWidget` and `HistoryWidget._loadHistoryData()`.
  - Added `RefreshIndicator` pull-to-refresh on both `HistoryWidget` tabs (`Requests` & `Feedback`) and `RequestSummaryWidget` (`Feedback list`).
  - Subscribed `RequestSummaryWidget` to a Supabase Realtime `PostgresChangeFilter` channel (`evaluations` filtered by `batch_id`) that auto-refreshes consensus stats + review cards and displays a floating toast when a judge submits a `DONE` evaluation.
  - **Verification**: `flutter analyze` passed with **0 issues** across all modified/created files; **42/42** unit & widget tests passing (`test/recommendations_4_to_7_test.dart`, `test/security_brewfather_theme_test.dart`, `test/history_monetization_test.dart`, `test/beersmith_test.dart`, `test/import_parsers_test.dart`, `test/duplicate_beer_test.dart`); **4/4 live E2E integration suites passed** across **iOS Simulator (`iPhone 18 Pro`)** (`examine_scoresheet_test.dart` `02:14` + `e2e_ios_scenarios_test.dart` `02:28`) and **Android Emulator (`Pixel_8_API_37`)** (`examine_scoresheet_test.dart` `02:19` + `e2e_ios_scenarios_test.dart` `02:31`), including wrapping decorative `Pro_art.svg` / `Free_art.svg` overlays in `IgnorePointer` on `PaywallWidget` so touches pass cleanly to the `Annual · Save 33%` toggle.

## 2026-11-07 - Security Hardening, 2-Way Brewfather Sync Fix, & Global WCAG AA Theme Upgrade (`ios-testing`)

* **1. `users_data` RLS Lockdown, Safe Judge Email Lookup, & QA Tester Gate (`supabase/migrations/20261107_security_rls_and_judge_lookup.sql`, `lookup_judge_by_email.dart`, `request_feedback_summary_widget.dart`, `credit_gate.dart`)**:
  - Added idempotent SQL migration locking `public.users_data` RLS strictly to `auth.uid() = id`, setting `security_invoker = true` on `public.user_view`, creating `public.public_judge_profiles` (honoring `share_contact_info`), and adding `SECURITY DEFINER` RPC `public.lookup_judge_by_email(target_email)` returning only `{id, name, email, club, bjcp_id, rank_id}` (never `brewfather_api_key`, `phone`, or billing fields).
  - Updated all 4 email-invite queries in `RequestFeedbackSummaryWidget` to call `lookupJudgeByEmail()`.
  - Replaced loose `currentUserEmail.contains('tester')` checks in `credit_gate.dart` with `isAuthorizedQaTester()`, which unconditionally returns `false` in `kReleaseMode` and restricts non-release bypasses to exact allowlisted QA emails (`ben+tester1@beerjudgemobile.com`, `ben+tester2@beerjudgemobile.com`).
* **2. Fixed 2-Way Brewfather Feedback Sync (`supabase/functions/sync-brewfather-feedback/index.ts`, `export_brewfather_comment.dart`, `brewfather_api.dart`, `feedback_summary_pro_widget.dart`, `feedback_summary_e_z_widget.dart`)**:
  - Added `sync-brewfather-feedback` Supabase Edge Function so completed peer evaluations resolve the **brewer's** Brewfather API credentials privately server-side instead of reading the judge's `currentUserUid` row.
  - Fixed `FeedbackSummaryProWidget` passing `overallScore` (`/10` impression sub-score) instead of `totalScore` (`/50` total score).
  - Added `evaluationStyle` (`'PRO'` vs `'EZ'`) support to `BrewfatherApiService.convertScoreToStars()` and `buildFeedbackMarkdown()` so 5-point EZ ratings sync as `1–5` stars (`Rating: X/5 ★`) instead of `0` stars (`Score: X/50`), and honored `evalAnonymous` / `anonymus`.
* **3. Global Root Theme Contrast & Typography Upgrade (`flutter_flow_theme.dart`, `dashboard_widget.dart`, `login_widget.dart`, `signup_widget.dart`)**:
  - Upgraded `LightModeTheme` root tokens to WCAG 2.1 AA/AAA (`primary: #BE4B18` `4.99:1` on white, `primaryText: #1C1917` `17.49:1`, `secondaryText: #57504A` `7.92:1`, `secondary: #3D6155` `6.85:1`) while preserving bright warm amber (`#F49D6B`) on `#332211` dark espresso headers/landing screens.
  - Upgraded `ThemeTypography` across the app (`bodyLarge: 16px`, `bodyMedium: 14px`, `bodySmall: 12.5px w500`, `titleSmall: 14px w600`, `labelLarge/Medium/Small: w500`), eliminating `10–12px` washed-out `#A7A7A7` and ultra-thin `w300` hairlines.
  - **Verification**: `flutter analyze` passed with **0 issues**; **32/32** unit & widget tests passing (`test/security_brewfather_theme_test.dart`, `test/history_monetization_test.dart`, `test/beersmith_test.dart`, `test/import_parsers_test.dart`, `test/duplicate_beer_test.dart`).

## 2026-11-07 - Community-Balanced History Monetization Overhaul (`ios-testing`)

* **Relaxed & Rebalanced History Monetization (`credit_gate.dart`, `history_widget.dart`, `credit_paywall_bottom_sheet.dart`, `evaluation_detail_card_copy_widget.dart`, `feedback_summary_e_z_widget.dart`, `feedback_summary_pro_widget.dart`)**:
  - **Volunteer Judge PDF Exports — 100% Free**: Removed the 3-ad `_PdfExportGateBottomSheet` from the History `Feedback` tab (`_downloadHistoryPdf`), honoring *"Reviewers Never Pay"*. Added `ensureBrewerPdfUnlocked()` on `FeedbackSummaryEZWidget` and `FeedbackSummaryProWidget` so volunteer judges (`judge_id == currentUserUid`) export/share 100% free, while brewers exporting received reviews unlock permanently per evaluation via **1 video ad**, **1 Beer Credit** (banked or purchased), or **Pro**.
  - **Brewery Archive Expanded to 5 Active Brews + Flexible Unlock**: Increased `kActiveBreweryWindow` from `3` to `5`, computed against the unfiltered `_model.getReqests` list (closing the search/style-filter index bypass). Brews #6+ (`Brewery Archive · Tap to Unlock`) can now be permanently unlocked per `beer_id` via **1 video ad** or **1 Beer Credit**, alongside **Go Pro (`$4.99/mo` / `$39.99/yr`)** for the full cellar.
  - **Review Reveal Expanded to 5 Free Reviews + 1-Ad / Whole-Batch Credit Unlock**: Increased `kFreeReviewsPerBatch` from `3` to `5`. Reviews #6+ unlock permanently with **1 video ad** (single review), **1 Beer Credit** (unlocks the entire `batch_id` across all sibling cards via `didUpdateWidget`), or **Pro** (`CreditAction.reviewReveal`).
  - **Removed In-Feed History Banners**: Deleted `_historyItemWithAd` so History displays only the single clean anchored 50px bottom banner (`InlineBannerAdWidget`).
  - **WCAG AA+ Typography & Solid Dark Buttons Across All Ad, Paywall & Popup Modals**: Upgraded `CreditPaywallBottomSheet`, `_AnnualUpsellSheet`, `PaywallWidget`, `RestorePurchaseModalWidget`, `EvaluationDetailCardCopyWidget`, `DashboardWidget` Beer Credit pill, `HistoryWidget` locked archive pill, `SameBeerModalWidget`, `StartEvaluationModalWidget`, `DeleteAccountModalWidget`, `DialogExitWidget`, `DialogFinishEvalWidget`, `GoBackModalWidget`, `BrewfatherImportSheet`, and `BeerSmithImportSheet` from low-contrast `12px` `#A7A7A7` / `accent3` (`2.1:1`) defaults to `20px–21px` `w800` `#111111` titles, `16px` `w500` `#111111` body copy, and full-height `48dp–52dp` solid `#2B1B12` (dark espresso) / `#B54414` (deep copper) buttons with `16px` `w700` `Colors.white` text.
  - **Verification**: `flutter analyze` passed with **0 issues**; **25/25** unit & widget tests passing (including 360px narrow-viewport overflow & contrast assertions in `test/history_monetization_test.dart`); full E2E `integration_test/examine_scoresheet_test.dart` passed on **iOS Simulator (`iPhone 18 Pro Max`, `01:10 +1: All tests passed!`)** and **Android Emulator (`Pixel_8_API_37`, `00:57 +1: All tests passed!`)**.

## 2026-11-01 - Complete End-to-End iOS Scenario Parity & iOS Bug Fixes (`ios-testing`)

* **Full E2E iOS Verification (`integration_test/e2e_ios_scenarios_test.dart` — 4/4 Suites Passing)**:
  - **Credit Banking & Brewfather API Integrations**: Verified `getBeerCreditBalance()` / `earnBeerCredit()` Supabase persistence, Dashboard Credit Bank pill UI, and `ProfileSettingsCopyWidget` two-tab UI (`Profile Information` + `API Integrations` -> Brewfather `Test Connection` & `BeerSmith & BeerXML` card).
  - **BeerSmith XML Import, Anonymous Request, iOS Photo Save & Duplicate Batch `#2`**: Parsed BeerXML (`21A · American IPA`), verified `showBeerSmithImportSheet` (`Import Recipe`), toggled Anonymous ON (confirming zero CoreLocation prompts and `Brewer anonymous` / `Location anonymous` rendering), verified no literal `"null"` in style formatting and clean `'-'` unset dates, verified **Download QR** saving PNG to iOS Simulator Photo Library (`Code saved successfully` via `Gal.putImageBytes`), and verified `SameBeerModalWidget` (`Duplicate Beer Name` -> `Create Batch #2`).
  - **4-Step EZ Sensory Review Flow (`Provide Feedback` -> `DONE`)**: Verified `EvaluationStartBeerWidget` -> `StartEvaluationModalWidget` (`Start Evaluation`) -> Judge Profile (`Continue`) -> `DescribeAppearanceEzWidget` -> `DescribeAromaFlavorEzWidget` -> `OverallImpressionEzCopyWidget` (4-star rating + comment -> `Next`) -> `FeedbackSummaryEZWidget` -> `Finish`, confirming `status = 'DONE'` and `overall_score = 4` persisted in Supabase.
  - **Pro 5-Tab BJCP Scoresheet Deep-Dive (`FeedbackSummaryProWidget`)**: Verified `41/50` (`Excellent` tier badge) and tapped through all 5 BJCP category tabs (`Aroma`, `Appearance`, `Flavor`, `Mouthfeel`, `Overall impression`) on iOS Simulator.
* **iOS Bugs Caught & Fixed**:
  - **Missing iOS Photo Library Usage Description (`ios/Runner/Info.plist`)**: Added `NSPhotoLibraryAddUsageDescription` so `Gal.requestAccess()` / `Gal.putImageBytes()` in `lib/custom_code/actions/widget_to_image.dart` saves QR codes to the iOS Photo Library instead of aborting with a native TCC `SIGABRT` crash.
  - **iPhone Safe-Area `RenderFlex` Overflow (`lib/custom_code/widgets/qr_code_generator.dart`)**: Fixed a 36px bottom `RenderFlex` overflow on iOS `RequestFeedbackSummaryWidget` by clamping `QrCodeGenerator`'s `ConstrainedBox` height/width to incoming parent constraints via `LayoutBuilder` + `Flexible`.

## 2026-11-01 - macOS 27.2 Upgrade, Xcode 27.2 Toolchain, & Live iOS Simulator Launch

* **OS & Xcode 27.2 Completion (Track A)**:
  - Verified host upgrade to **macOS 27.2** (`Build 26B123`, Apple M5 `arm64`) and installed **Xcode 27.2** (`Build 27B52`) + `mas` (`7.0.0`).
  - Configured active developer directory (`/Applications/Xcode.app/Contents/Developer`), accepted Xcode license, and ran `xcodebuild -runFirstLaunch`; verified `flutter doctor -v` passes with **0 issues**.
  - Resolved Flutter 3.47 SwiftPM vs. CocoaPods plugin conflict (`google_mobile_ads` vs. `webview_flutter_wkwebview`) by disabling SwiftPM (`flutter config --no-enable-swift-package-manager`) and installing all 41 CocoaPods cleanly in `ios/`.
  - Booted **iPhone 18 Pro** (`E15869F7-6FB3-4CEC-8FB7-CBF1BD06C4DD`, iOS 27.2 runtime), opened Xcode 27's `DeviceHub.app` GUI, built `Runner.app`, and verified live Impeller (Metal) launch to the **Welcome to Beer Judge** screen.
  - Added canonical OKF v0.2 playbook: [knowledge/playbooks/ios_simulator_setup.md](/knowledge/playbooks/ios_simulator_setup.md).
* **Unified Cross-Platform Launcher & Shutdown Scripts**:
  - Extended `run_app.sh` to support `--ios` / `ios` (auto-detecting and booting `iPhone 18 Pro` via `xcrun simctl`, opening `DeviceHub.app` / `Simulator.app`, and running `flutter run`) while preserving default Android (`Pixel_8_API_37`) behavior.
  - Extended `stop_app.sh` to gracefully terminate `com.mycompany.beerjudge` and shut down booted iOS Simulators (`xcrun simctl shutdown all`) alongside Android emulators and Gradle daemons.
* **iOS Critical-Path Smoke Test Verification**:
  - Executed `integration_test/smoke_test.dart` on **iPhone 18 Pro (iOS 27.2)**: **100% pass (`00:41 +1: All tests passed!`)**.
  - Verified Supabase email login (`ben+tester2@beerjudgemobile.com`), native iOS AdMob `BannerAd` loading, Dashboard 4-card grid, Request Feedback, Beer Evaluation Resources, Evaluation History tabs, and Profile Settings navigation.

## 2026-11-01 - iOS Simulator Setup (Track A) & macOS Toolchain Preparation

* **Toolchain & Dependency Setup**:
  - Installed CocoaPods `1.17.0` (with `ruby 4.0.9` and `openssl@4`) via Homebrew; verified green checkmark in `flutter doctor -v`.
  - Diagnosed Xcode App Store download prerequisite: System is on macOS `26.2` (Darwin `25C56`); the current App Store Xcode release requires macOS `26.6+`.
  - Directed user to execute Option 1: Initiated `macOS Tahoe 26.7.2` update via System Settings > Software Update.
  - Post-reboot resumption path: Install Xcode from App Store, link developer directory (`xcode-select`), install CocoaPods pods (`pod install`), boot iOS Simulator (`open -a Simulator`), and run `flutter run -d iPhone`.

## 2026-11-01 - End-to-End Verification of Core Testing Scenarios & Paywall Gating Fixes

* **Accomplished Live Verification on Android Emulator (`emulator-5554`)**:
  - **Scenario 1 (Earn Beer Credit via Rewarded Ad)**: Verified AdMob 30-second rewarded video test ad flow; confirmed dashboard header balance immediately incremented from 0 to 1 Beer Credit upon completion.
  - **Scenario 2 (Brewfather Recipe Import & Request Creation)**: Tested Brewfather recipe auto-import ("Happy Lite"); resolved Supabase insert column schema mismatch; generated 7B Altbier evaluation request with dynamic QR code and shareable evaluation link. Added 4th brew ("Cellar Quad 2026") to verify archive limit.
  - **Scenario 5 (Sensory Review Flow / Provide Feedback)**: Stepped through complete sensory evaluation workflow, submitting Appearance, Aroma, Flavor notes, and a 4-star overall score.
  - **Scenario 3 (Scoresheet Deep-Dives)**:
    - *EZ Scoresheet*: Verified `FeedbackSummaryEZWidget` rendering evaluator details, SRM color badge, notes, and 4-star rating.
    - *Pro BJCP Scoresheet*: Verified `FeedbackSummaryProWidget` displaying Certified evaluator rank badge, 5 BJCP scoring categories (Aroma `/12`, Appearance `/3`, Flavor `/20`, Mouthfeel `/5`, Overall `/10` = 50 total score), and Problematic tier badge.
  - **Scenario 4 (Monetization Paywalls)**:
    - *Touchpoint 5 (Brewery Archive Cellar Limit)*: Confirmed 4th brew card ("Big BenS Stout") displays `🔒 Brewery Archive (Pro)` lock overlay; tapping it successfully triggers the "Unlock your cellar" Go Pro paywall bottom sheet.
    - *Touchpoint 4 (PDF Scoresheet Export)*: Tapped the evaluation PDF button; verified `_PdfExportGateBottomSheet` ("Your brew deserves to be on paper.") opens cleanly with `Go Pro — $4.99/mo` and `Watch 3 Quick Ads (Free)` options.

* **Bug Fixes & Hardening**:
  - **Feedback Card Layout Crash**: Fixed `RenderFlex children have non-zero flex but incoming width constraints are unbounded` by wrapping the item detail `Column` inside an `Expanded` in `lib/new_u_i/components/cards/beers_evaluated_card_copy/beers_evaluated_card_copy_widget.dart`.
  - **Production Paywall Enforcement**: Removed developer email test bypasses in `lib/new_u_i/pages/history/history_widget.dart` (`_downloadHistoryPdf`) and `lib/custom_code/actions/credit_gate.dart`, guaranteeing standard non-Pro users hit the 3-ad PDF export gate and the cellar limit paywall.
  - **Database Insert Schema Alignment**: Removed nonexistent `brewfather_recipe_id` and `brewfather_batch_id` column insertions in `lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart`.
  - **Rewarded Ad Verification Decoupling**: Decoupled asynchronous RevenueCat server verification polling in `lib/flutter_flow/admob_util.dart` so ad dismissals resolve promptly without UI lockup.
  - **RevenueCat Timeout Protection**: Added a 2-second timeout and try/catch around `isEntitled('pro')` in `lib/flutter_flow/revenue_cat_util.dart` to prevent emulator initialization hangs.

## 2026-10-10 - Session Setup & Build Audit

* **Environment Setup**:
  - Installed Flutter SDK (3.47.7), Android Studio, `android-commandlinetools`, and OpenJDK 21 (LTS).
  - Accepted all Android SDK licenses and linked SDK and JDK paths in Flutter configuration and `~/.zshrc`.
  - Booted and verified Android emulator `Medium_Phone_API_37.0` (Android 17 / API 37).
  - Created executable launcher script `run_app.sh` to automate emulator startup and `flutter run`.

* **Build Fixes (Monetization Audit)**:
  - Fixed `lib/flutter_flow/revenue_cat_util.dart`: `Purchases.purchasePackage()` now assigns `customerInfo` via `purchaseResult.customerInfo` to match RevenueCat SDK 10.x.
  - Fixed syntax in `lib/new_u_i/pages/p_r_oeval/overalll_impresion_pro/overalll_impresion_pro_widget.dart`: Moved `await admob.showInterstitialAd();` prior to `context.pushNamed()`.
  - Fixed syntax in `lib/new_u_i/pages/e_zeval/overall_impression_ez_copy/overall_impression_ez_copy_widget.dart`: Moved `await admob.showInterstitialAd();` prior to `context.pushNamed()`.
  - Verified debug build success: `build/app/outputs/flutter-apk/app-debug.apk` built cleanly in 86s.

* **OKF Standard**:
  - Upgraded `knowledge/index.md` to OKF v0.2 specification compliance (`okf_version: "0.2"`).
  - Created global OKF skill (`~/.gemini/config/skills/okf/SKILL.md`) and global rules (`~/.gemini/config/GEMINI.md`) supporting `/update` and `/wrapup` commands across all projects.

* **Monetization Architecture Consensus (/grill-me)**:
  - Replaced the 30-minute pass with discrete 1-Action Beer Credits (1 Rewarded Ad = 1 Beer Credit).
  - Adopted 100% free and unlimited EZ evaluations & peer feedback to accelerate viral referral loops.
  - Aligned on a symmetric 3-free allowance for Pro Evaluations, Pro Requests, Pro Feedback, Recipe Imports, and PDF Exports.
  - Shifted Pro Evaluation credit verification from post-flight to pre-flight to prevent user frustration.
  - Enabled unlimited ad banking with a persistent header credit badge (`🍺 X Credits [+]`).
  - Enforced strict BJCP legal compliance: ZERO advertisements on any BJCP style guide or resource screens.
  - Formulated subscription value proposition: "$4.99/mo (less than a pint!) or $39.99/yr (Best Value)".
  - Documented canonical specification in [knowledge/app/monetization.md](/knowledge/app/monetization.md).

* **Implementation of Tri-Tier Monetization & Beer Credits (Phases 1, 2, & 3)**:
  - **Phase 1 (Gate Logic)**: Extended `credit_gate.dart` with `CreditAction.proFeedback`, `earnBeerCredit()`, and `getBeerCreditBalance()`. Integrated pre-flight gate check in `start_evaluation_modal_widget.dart` and Pro peer feedback gate in `dialog_finish_eval_widget.dart`.
  - **Phase 2 (UI Banking)**: Added interactive `🍺 X Credits [+]` badge in `dashboard_widget.dart` header. Updated `credit_paywall_bottom_sheet.dart` copy ("$4.99/mo or $39.99/yr") and wired "+1 Beer Credit" rewarded ad banking.
  - **Phase 3 (Banner Ads & Compliance)**: Rendered `InlineBannerAdWidget` in `dashboard_widget.dart` and `history_widget.dart`. Strictly maintained zero ads on BJCP resource views.
  - Verified APK build: Clean build in 6.1s (`✓ Built build/app/outputs/flutter-apk/app-debug.apk`).

* **Brewfather Import Pre-Check & Sheet Navigation Fixes**:
  - **Credential Pre-Check**: Shifted credential validation before the paywall gate in `_importFromBrewfather()` (`request_evaluation_widget.dart`). If credentials are missing, an `AlertDialog` prompts the user with clear "Cancel" and "Configure in Settings" options instead of triggering a paywall or dead-end redirect.
  - **Sheet Exit & Cancellation**: Added a top title bar Close (`X`) button and a bottom full-width `Cancel` button to `brewfather_import_sheet.dart`, allowing users to dismiss the sheet with a single tap.
  - **Smart Default Tab & Counters**: Updated `brewfather_import_sheet.dart` to display item counts on tabs (`Batches (0)`, `Recipes (2)`) and automatically default to the Recipes tab when Batches is empty.
  - **Profile Settings Navigation**: Added an active Close (`X`) button and an outlined bottom `Cancel` button to `profile_settings_copy_widget.dart` with safe pop and dashboard fallback.
  - **Live Verification**: Rebuilt debug APK in 7.0s and updated live on the emulator.



## 2026-10-10 - Session Wrap-up: Settings Two-Tab Architecture, Brewfather Cloud Sync, & Monetization Hardening

* **Accomplished**:
  - **Profile Settings Two-Tab Layout**:
    - Refactored `profile_settings_copy_widget.dart` with a top `TabBar` into `Profile Information` and `API Integrations` tabs.
    - Used persistent `late TabController _tabController` with `SingleTickerProviderStateMixin` to prevent tab view resets during asynchronous state updates and SnackBar triggers.
    - Implemented a dedicated Brewfather Integration Card featuring inline status badge (`✔ Connected` / `Not Connected`), masked API key field with eye toggle, Test Connection button, Save button, Disconnect button, and step-by-step credential instructions.
    - Added BeerSmith & BeerXML informational card clarifying file-based import mechanics without requiring cloud API credentials.
    - Configured deep link route support via `tab: '1'` query parameter from Request Evaluation and modals.
  - **Live Verification on Android Emulator (`emulator-5554`)**:
    - Tested live Brewfather API connection against `GET https://api.brewfather.app/v2/batches?limit=1`. Confirmed HTTP 200, successfully updating the inline status badge to green `✔ Connected` and displaying a confirmation SnackBar.
    - Verified Disconnect Brewfather confirmation dialog preventing accidental credential loss.
    - Verified password visibility toggle functionality.
  - **Brewfather Import Sheet & UX Fail-Safe Upgrades**:
    - Replaced hard redirects with upfront credential checking on `_importFromBrewfather()` in `request_evaluation_widget.dart`, preventing dead-ends.
    - Added explicit top Close (`X`) and bottom full-width `Cancel` buttons to `brewfather_import_sheet.dart`.
    - Added item count indicators to tabs (`Batches (0)`, `Recipes (2)`) and automatic default to Recipes tab when Batches is empty.
  - **Beer Credits & Monetization Display**:
    - Added interactive Beer Credits Stat Card on Dashboard (`dashboard_widget.dart`) with `+ Earn (30s Ad)`.
    - Integrated banner ads on EZ and Pro evaluation summary screens (`feedback_summary_e_z_widget.dart` and `feedback_summary_pro_widget.dart`).
    - Enforced zero commercial ads on BJCP style guidelines and educational resources.
  - **Account Authentication**:
    - Reset password for Supabase tester account `ben+tester2@beerjudgemobile.com` (stored in local `.qa_secrets.json`).

* **Current State**:
  - **Codebase Health**: `flutter analyze` shows 0 errors; debug APK builds cleanly in under 2 seconds (`✓ Built build/app/outputs/flutter-apk/app-debug.apk`).
  - **App Execution**: Running live on Android emulator `emulator-5554` (API 37).
  - **Knowledge & Documentation**: Full Google OKF v0.2 bundle in `knowledge/` (`knowledge/index.md`, `knowledge/app/monetization.md`, `knowledge/app/brewfather_integration.md`, `knowledge/app/settings.md`, `knowledge/log.md`).

* **Next Steps (User-Approved Priority Roadmap)**:
  1. **End-to-End Brewfather Recipe Import Verification**: Navigate to 'Request Evaluation', test importing "Happy Lite" from Brewfather directly on the emulator, and verify field auto-population and credit tracking.
  2. **Rewarded Ad & Credit Deduction Verification**: Test the "+ Earn (30s Ad)" flow from the Dashboard and verify balance updates and paywall triggers.
  3. **Brewfather Field Mapping Enhancements**: Extend imported recipe data to populate ABV, OG, FG, and brewer notes into the evaluation form in addition to Beer Name and Style.

---

## 2026-10-11 - Dashboard Redesign, LambdaTest Credentials, & Pixel 8 Toolchain Upgrade

* **Dashboard Visual & Layout Redesign**:
  - Eliminated the broken legacy `FlutterFlowAdBanner` that rendered a black `Ad Loading...` block across the screen.
  - Converted `inline_banner_ad_widget.dart` from an unconstrained inline adaptive ad (which was expanding to 300px) to a strict anchored 50px mobile banner (`getAnchoredAdaptiveBannerAdSize`).
  - Restored complete visibility to all 4 navigation cards (**Request Feedback**, **Provide Feedback**, **Evaluation History**, **Resources**) without vertical scrolling by adjusting `childAspectRatio` to `1.15` and padding to 14px.
  - Added a quick `⚙️` settings icon button in the top-right header and streamlined the bottom link to `Profile & Integration Settings`.

* **LambdaTest / TestMu AI MCP & Cloud QA Integration**:
  - Configured and verified user credentials (`benbeerjudgemobile`) with Org ID `3187407` for real device Android and iOS testing.
  - Configured `mcp-lambdatest` in `~/.gemini/config/mcp_config.json` with basic auth headers for native CLI agent interaction.
  - Added `integration_test: sdk: flutter` to `pubspec.yaml` and verified `integration_test/app_test.dart` passes `flutter analyze` with 0 errors.

* **Android Emulator Upgrade (Pixel 8)**:
  - Created and provisioned a new **Google Pixel 8** hardware AVD (`Pixel_8_API_37`).
  - Updated `run_app.sh` with `-gpu auto` for stable hardware rendering on API 37.
  - Set `Pixel_8_API_37` as the permanent default emulator in `run_app.sh`, with automatic instance detection and graceful fallback.
  - Successfully booted and logged in tester account `ben+tester2@beerjudgemobile.com` on the Pixel 8.
* **Dedicated Smoke Test Suite**:
  - Created `integration_test/smoke_test.dart` covering 6 critical-path user journeys (Boot/Session, Dashboard UI integrity, Request Feedback, Resources, History, and Settings).
  - Designed with step-based frame settling to prevent timeouts from continuous AdMob banner animations and video ad loaders.
  - Zero analyzer errors (`flutter analyze integration_test/smoke_test.dart` passes cleanly).
  - **100% Test Pass**: Successfully executed on the connected Pixel 8 emulator (`emulator-5554`) in 43 seconds (`00:43 +1: All tests passed!`).


* **Android Studio & ADB MCP Server (`mcp-adb`)**:
  - Configured and registered `mcp-adb` in `~/.gemini/config/mcp_config.json` backed by `r-adb-mcp-server` Python virtual environment.
  - Verified live connectivity with `agy mcp list` and tested tool invocation (`list_devices`) against the active Pixel 8 emulator (`emulator-5554`).
  - Provides direct tooling for screenshots, UI hierarchy inspection, touch automation, logcat, crash dump analysis, and Flutter performance overlays.

---

## 2026-10-18 - BeerSmith Recipe Import Fix & Visual Confirmation Overhaul

* **Problem & Root Cause**:
  - User reported: *"File picker opens but nothing happens. at all"*.
  - When picking a `.bsmx` or `.xml` BeerSmith file, `_importFromBeerSmith()` only silently updated `_model.beerNameTextController1.text` while leaving the Brew Date empty (`Select date`), batch number hidden, and style unconfirmed.
  - Ephemeral 3-second SnackBar was easily missed or hidden during file picker / rewarded ad transitions.
  - BeerSmith XML parser omitted date parsing (`<F_R_BREW_DATE>`, `<BREW_DATE>`, `<DATE>`), lacked multi-recipe handling, and could fail on unescaped XML ampersands (`&`).

* **Implementation & Enhancements**:
  - **`beer_smith_xml_parser.dart`**:
    - Added `DateTime? brewDate` and `DateTime? packageDate` to `BeerSmithRecipe`, plus metadata (`brewer`, `type`, `og`, `fg`, `abv`, `ibu`).
    - Added multi-format date parser `_parseDate()` supporting ISO-8601, BeerSmith US format (`MM/DD/YYYY` and `MM/DD/YY`), BeerXML format (`dd/mm/yy` / `yyyy-mm-dd`), and named-month strings.
    - Added `_sanitizeXml()` to escape raw ampersands safely.
    - Added resilient regex fallback extractor (`_fallbackRegexParser()`).
    - Added multi-recipe support via `parseAllBeerSmithRecipes()` and `parseAllBeerSmithRecipesFromFile()`.
  - **`beersmith_import_sheet.dart`**:
    - Created dedicated modal bottom sheet component modeled after `brewfather_import_sheet.dart`.
    - Single-recipe mode: clean preview card showing Recipe Name, Brewer, Style, Brew Date, Batch #, and Stats (ABV/OG) with "Import Recipe" and "Cancel" buttons.
    - Multi-recipe mode: scrollable list of recipes with batch, style, and brew date for one-tap selection.
    - Empty state: clear error guidance for files without recipe nodes.
  - **`request_evaluation_widget.dart`**:
    - Wired `_importFromBeerSmith()` to open `showBeerSmithImportSheet()` upon file selection.
    - Updates `beerNameTextController1`, populates `datePicked1` with the recipe's brew date, and persists style/batch in Riverpod `evaluationProvider`.
    - Added live visual confirmation badge ("Imported Recipe Attached: Style 3B Batch #1") directly on screen.
  - **Verification & Git**:
    - 14/14 unit tests passing (`flutter test test/beersmith_test.dart test/import_parsers_test.dart`).
    - Verified live on Pixel 8 API 37: tested both `.bsmx` and `.xml` files, verified modal sheet presentation, tapped "Import Recipe", and confirmed auto-population of Name, Date (`10/11/2026`), and attached status badge.
    - Merged with `origin/v1plusAPIs` and pushed (`364c259`).

---

## 2026-10-18 - Duplicate Beer Batch Auto-Increment, Ad Suppression on Resume, & Non-Intrusive Location Resolution

* **User Requirements**:
  1. *Ad Frequency*: Ads should only appear once when starting the sequence, not on every app resume (e.g., returning from file picker).
  2. *Visual Cleanup*: Remove the redundant "Imported Recipe Attached: Style 3B Batch #1" badge below the import buttons.
  3. *Duplicate Beer Handling*: Detect duplicate beer names, query existing batches, calculate the next batch number, and prompt the user via an intuitive dialog: "Duplicate Beer Name - You already have a beer named 'X' (Batch #N). Would you like to create Batch #(N+1) for this beer, or create a completely separate beer record?" with primary `[ + Create Batch #(N+1) ]`, secondary `[ Create as New Beer ]`, and tertiary `[ Cancel (Edit Name) ]`.
  4. *Location Services*: Suppress Android system location permission dialogs when submitting an evaluation.
  5. *Autonomous Execution*: Tool calls executed autonomously without interactive prompts.

* **Key Implementations**:
  - **`lib/flutter_flow/admob_util.dart`**:
    - Added `hasShownInitialAd` static boolean and `suppressAppOpenAds` global flag to prevent intrusive `AppOpenAd` displays on app lifecycle resumes (specifically returning from system file pickers or external activities).
  - **`lib/flutter_flow/flutter_flow_util.dart`**:
    - Created `getNonIntrusiveUserLocation()` which inspects `Geolocator.checkPermission()` and `isLocationServiceEnabled()`. If permission is not already granted (`LocationPermission.whileInUse` or `always`), it returns `null` immediately without triggering `Geolocator.requestPermission()`.
  - **`lib/new_u_i/components/modals/same_beer_modal/same_beer_modal_widget.dart`**:
    - Re-architected modal to support batch increment mode: displays beer name, existing batch, and next batch number.
    - Buttons: `Create Batch #X` (bold primary), `Create as New Beer` (secondary outline), and `Cancel (Edit Name)` (dismiss).
    - Preserved legacy fallback mode for backwards compatibility.
  - **`lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart`**:
    - Removed the redundant imported recipe confirmation badge below the import buttons.
    - Wrapped file picker imports in `suppressAppOpenAds = true` try/finally blocks.
    - Integrated `getNonIntrusiveUserLocation()` to cleanly avoid location popups.
    - Implemented database queries to `BeersTable` and `BatchesTable` to compute `highestBatch` and `nextBatchNumber`.
    - Added `_createBatchForExistingBeer()` and `_createBrandNewBeer()` methods with proper database enum alignment (`style_type: 'CLASSIC'`, `type: 'CLASSIC'`, and short link `'EVAL'`).
  - **`lib/state/evaluation_state.dart`**:
    - Added `setBatchNumber(int? batchNumber)` method to `EvaluationNotifier`.
  - **`test/duplicate_beer_test.dart`**:
    - Added comprehensive unit tests for batch increment calculation and widget tests for modal rendering modes.

---

## 2026-10-18 - Beer Style Resolution ("null" Elimination), Safe Date Fallbacks, & Anonymous Feedback Zero-Location Guarantee

* **User Requirements**:
  1. *Anonymous Feedback Request*: When selected, the app must never prompt for the user's location, retrieve location coordinates, or update location in Supabase.
  2. *Beer Style "null" Resolution*: The Summary and QR code screens showed `"null - Czech Pale Lager"`. Ensure that literal `"null"` is never displayed, resolving the style category/number correctly (e.g. `3B - Czech Premium Pale Lager`) and falling back cleanly to the style name.
  3. *Blank Dates & Batch # in Recipe Import*: Brew Date, Package Date, and Batch # may not be present in imported BeerSmith files. If absent, leave those fields blank instead of falling back to document modification timestamps (`_MOD_`) or default values.

* **Key Implementations**:
  - **`lib/custom_code/actions/beer_smith_xml_parser.dart`**:
    - Removed `_MOD_` from brew date tag parsing in both the primary XML parser and fallback regex parser.
    - Ensured `batchNumber` is only assigned when a positive integer is present, defaulting to `null` otherwise.
  - **`lib/new_u_i/components/modals/beersmith_import_sheet.dart`**:
    - Conditionally rendered Brew Date, Package Date, and Batch # in the preview card only when present in the recipe.
    - Updated informational copy: *"Importing will automatically fill available details such as beer name, style, batch number, and brew date."*
  - **`lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart`**:
    - Gated Continue button location retrieval: `currentUserLocationValue = _model.switchValue == true ? null : await getNonIntrusiveUserLocation();`.
    - Wrapped all Supabase location updates with `if (_model.switchValue != true)`.
    - Fixed database FK integrity in `_createBrandNewBeer()` and `_createBatchForExistingBeer()`: assigned `base_style_id: matchedStyle.id` (UUID foreign key into `base_styles.id`) rather than the string `matchedStyle.styleId` (`"3B"`), allowing the Postgres `new_evaluation_view` view join to succeed and return valid `style_number` and `category`.
  - **`lib/custom_code/widgets/qr_code_generator.dart` & `lib/new_u_i/pages/request_feedback_summary/request_feedback_summary_widget.dart`**:
    - Added safe style formatting IIFE that checks `styleNumber`, `category`, and `styleName`, filtering out any `"null"` literal strings and returning formatted `$prefix - $styleName`, `$prefix`, or `$styleName`.
    - Protected `packageDate` and `brewDate` formatting: replaced unsafe `packageDate!` force-unwraps with safe checks displaying `'-'` when null.
  - **`lib/new_u_i/components/modals/batch_modal/batch_modal_widget.dart`**:
    - Safely formatted `brew_date` in the Reprint Labels / Batch modal to display `Brew date: -` instead of literal `Brew date: null`.
  - **`test/beersmith_test.dart`**:
    - Added unit tests verifying `_MOD_` is ignored and absent dates/batch numbers remain `null`.

* **Live Verification on Pixel 8 (API 37)**:
  - 20/20 unit and widget tests passing.
  - Built and installed debug APK.
  - Toggled Anonymous Feedback Request to ON.
  - Imported BeerSmith recipe `czech_trail_boss.xml`: verified Brew Date and Package Date fields remained blank ("Select date"), and preview card omitted absent dates cleanly.
  - Tapped Continue: Duplicate beer modal appeared proposing `[ + Create Batch #3 ]`.
  - Tapped `[ + Create Batch #3 ]`: created batch #3 and transitioned to Summary screen with zero location popups.
  - Summary Screen Verified:
    - Beer Name: "Czech Trail Boss"
    - Beer Style: "3B - Czech Premium Pale Lager" (No `"null"`!)
    - Brew date: "-"
    - Package date: "-"
    - Brewer: "Brewer anonymous"
    - Location: "Location anonymous"
    - QR Code and dynamic link generated seamlessly.
  - Tested **Download QR**: tapped button and verified confirmation dialog popped up with `"Code saved successfully"`. Dismissed via `"Ok"`.
  - Tested **Share link**: tapped button and verified Android native share sheet popped up with valid dynamic evaluation link (`https://beerjudgemobile.com/app-download/?page=EVAL&id=...`).
  - Tested **Finish**: tapped button and cleanly navigated back to the Dashboard.
  - Verified **Evaluation History**: navigated to History -> Requests, confirmed **Czech Trail Boss (Oct 18, 2026)** is at the top of the list, tapped card to view Reprint Labels modal, and confirmed all batches (Batch 1, 2, 3) display with safe `Brew date: -` instead of `"null"`.


