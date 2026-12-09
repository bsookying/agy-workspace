---
type: Playbook
title: End-to-End Core Testing Procedures & Verification Runbook
description: Master verification runbook covering the EZ/Pro x Classic/Free matrix, live Brewfather recipe -> Pro Evaluation (44/50), simulated QR scanning, PDF/Email scoresheets, and History.
resource: testing/README.md
tags: [playbook, testing, monetization, brewfather, beersmith, scoresheet, qr-scan, history, pdf-export]
status: stable
generated:
  by: antigravity
  at: 2026-11-15T10:15:00-08:00
verified:
  - by: emulator:emulator-5554
    at: 2026-11-15T10:10:00Z
  - by: simulator:iPhone-18-Pro
    at: 2026-11-15T10:10:00Z
---

# End-to-End Core Testing Procedures & Verification Runbook

This playbook defines the canonical test procedures, expected states, and pass criteria for the cross-platform QA suite (`testing/`) across **Shared / Live API**, **🍎 iOS (`iPhone 18 Pro`, iOS 27.2)**, and **🤖 Android (`Pixel_8_API_37`, Android 17 / API 37)**.

---

## 1. Test Environment & Runner Scripts

* **Git Branches**: `qa-testing` & `ios-testing`.
* **Primary Test Profile**:
  * Name: `Big Belly Ben`
  * Email: `ben+tester2@beerjudgemobile.com`
  * UID: `f00f410e-c5a9-4242-b27b-d69902675cff`
* **Automated Runner Commands**:
  ```bash
  # 1. Shared Unit + Widget + Live Brewfather/Supabase API Suite (57/57 tests):
  ./testing/scripts/run_unit_and_api_tests.sh

  # 2. iOS Simulator E2E Suite:
  ./testing/scripts/run_ios_suite.sh

  # 3. Android Emulator E2E Suite:
  ./testing/scripts/run_android_suite.sh

  # 4. Full Cross-Platform QA Pipeline:
  ./testing/scripts/run_full_cross_platform_qa.sh
  ```

---

## 2. Master Test Scenarios

### Scenario 1: Dashboard Beer Credits, Rewarded Ad & 3-Tab Settings
* **Objective**: Verify Beer Credit balance read/increment/restore, high-contrast `+ Earn (30s Ad)` button layout (`#1F140E` on `#FDF1E6`, zero overlap at `360px`), and the 3-Tab `ProfileSettingsCopyWidget` (`Profile | Brewfather API | BeerSmith`).
* **Pass Criteria**:
  * `earnBeerCredit(count: 1)` increments `users_data.beer_credits` by `+1`.
  * `Brewfather API` tab (`tab=1`) verifies live credentials via `Test Connection` (`Connected` badge) with zero BeerSmith clutter.
  * `BeerSmith` tab (`tab=2`) renders `.bsmx` / `.xml` export instructions and `Create Request & Upload File`.

---

### Scenario 2: Request Feedback Matrix (`EZ` vs `Pro` × `Classic Style` vs `Free Style`)
* **Objective**: Verify all 4 combinations of Request Mode (`EZ` vs `PRO`) and Style Type (`CLASSIC` vs `FREE`), plus BeerSmith XML import, Live Brewfather Recipe import (`"Sample Blonde Ale"` `18A · Blonde Ale`), and Duplicate Beer Batch Increment (`SameBeerModalWidget` -> `Create Batch #2`).
* **Matrix Coverage**:
  1. **EZ + Classic Style (`CLASSIC`)**: BeerSmith `.xml` import (`21A · American IPA`) + manual `StyleSelectorCopyWidget` (`Classic Style` tab).
  2. **EZ + Free Style (`FREE`)**: `StyleSelectorCopyWidget` -> `Free Style` tab (`'Describe your beer'`).
  3. **Pro + Classic Style (`CLASSIC`) via Live Brewfather Recipe Import**: Taps `Brewfather` on `RequestEvaluationWidget`, fetches live recipes from `api.brewfather.app/v2`, selects `"Sample Blonde Ale"` (`18A · Blonde Ale`), switches to `Pro Evaluation`, auto-matches `18A` in `base_styles`, and creates a linked Pro Request (`brewfather_batch_id`).
  4. **Pro + Free Style (`FREE`)**: `Pro Evaluation` tab + `StyleSelectorCopyWidget` -> `Free Style` tab.
* **Pass Criteria**:
  * Each request creates linked `beers`, `batches` (`evaluation_style` in `['EZ','PRO']`, `style_type` in `['CLASSIC','FREE']`), and `evaluations` (`main = true`, `status = 'DONE'`).
  * `RequestFeedbackSummaryWidget` renders the QR code and `Download QR` saves the PNG cleanly.

---

### Scenario 3: Simulated QR Scan (`Scan to Evaluate`) + EZ & 5-Step Pro Evaluations
* **Objective**: Verify scanning a brewer's QR code via `EvaluationStartBeerWidget` (`MethodChannel('flutter_barcode_scanner')` -> `scanBarcode`) and completing both the 3-step **EZ Evaluation** (`/5 ★`) and the 5-step **Pro Evaluation** (`/50`).
* **Pass Criteria**:
  * Tapping `Scan` resolves `https://beerjudgemobile.com/app-download/?page=EVAL&id=<batchId>` via `getLongLinkFromShortLink` -> `batchFromUrl` -> `StartEvaluationModalWidget` (`Start Evaluation`).
  * **EZ Flow**: Populates Appearance, Aroma & Flavor, and Overall Impression (`4/5 ★`), transitions to `FeedbackSummaryEZWidget`, and marks `status = 'DONE'`.
  * **5-Step Pro Flow**: Walks through `DescribeAromaProWidget` (`/12`), `DescribeAppearanceProWidget` (`/3`), `DescribeFlavorProWidget` (`/20`), `DescribeMouthfeelProWidget` (`/5`), and `OveralllImpresionProWidget` (`/10`), enforces category bounds, computes the live `/50` score (`42/50` and `44/50`), transitions to `FeedbackSummaryProWidget`, and marks `status = 'DONE'`.

---

### Scenario 4: Scoresheet PDF Generation (`fill_pdf_new`) & Email Delivery (`send_mail`)
* **Objective**: Verify that both **EZ** and **Pro** evaluations (across both `CLASSIC` and `FREE` styles, including Brewfather-imported Pro evaluations) generate public PDF scoresheets and deliver scoresheet emails.
* **Pass Criteria**:
  * `SupabaseEDGEGroup.createPdfCall` (`fill_pdf_new`) returns `HTTP 200`.
  * Public PDF at `https://ekpozszoqxvhtvdrihww.supabase.co/storage/v1/object/public/PDF/output/evaluation_<id>.pdf` returns `HTTP 200` (`>1 KB` valid PDF binary).
  * `SupabaseEDGEGroup.sendMailCall` (`send_mail`) returns `HTTP 200`.

---

### Scenario 5: History Page (`Requests` Tab, Reprint QR, `Feedback list` & `Feedback` Tab)
* **Objective**: Verify that 100% of created brews and received/provided evaluations are open and accessible in `HistoryWidget`.
* **Pass Criteria**:
  * **`Requests` Tab (`beer_requests_view`)**: Lists all brewer requests with zero archive locks. Tapping a brew opens `BatchModalWidget` (`Reprint Labels`), and selecting a batch opens `RequestSummaryWidget`:
    * **`Request Summary` tab**: Displays `QrCodeGenerator` + `Download QR` + `Share link` so the brewer can reprint their QR label anytime.
    * **`Feedback list` tab**: Displays `BatchConsensusSummaryCard` (`PANEL CONSENSUS`) and 100% of received reviews (`main = false`, `status = 'DONE'`), opening the respective EZ or Pro scoresheet on tap.
  * **`Feedback` Tab (`history_evaluation_view`)**: Lists all evaluations previously provided by the judge (`BeersEvaluatedCardCopyWidget` for both Pro and EZ evaluations) with 100% free viewing and PDF export.
  * **BeerSmith & BeerXML Sample Fixtures (`testing/fixtures/beersmith/`) & E2E Suites**:
    - `west_coast_ipa_batch1.bsmx` (`Pacific Crest West Coast IPA`, `21A`, `Batch #1`), `bohemian_pilsner_batch2.xml` (`Prague Gold Bohemian Pilsner`, `3B`, `Batch #2`), and `homebrew_club_flight_pack.bsmx` (4-recipe archive) are automatically seeded to `/sdcard/Download/`, iOS Simulator `On My iPhone` / `Downloads`, and `~/Downloads/BeerSmith_Samples/` via `testing/scripts/seed_beersmith_samples.sh`.
    - `integration_test/beersmith_e2e_test.dart` verifies multi-recipe & single-recipe `.bsmx` imports, `StyleSelectorCopyWidget` (`Classic Style` vs `Free Style`), EZ Anonymous (`anonymus = true`) & Pro QR label creation, QR Reprint in History, judge scanning, and History review verification.
    - `integration_test/history_navigation_e2e_test.dart` provides a fast (~25s) targeted E2E check of `History -> BatchModal -> RequestSummary -> Feedback list -> EZ/Pro Scoresheet -> Back to Feedback -> Back to History -> Home` using existing Supabase records.
