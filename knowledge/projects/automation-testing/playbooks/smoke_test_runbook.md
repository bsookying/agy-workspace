---
type: "Operational Playbook"
title: "Smoke Test Execution Runbook"
description: "Execution runbook for running integration_test/smoke_test.dart across authentication, dashboard, feedback, and settings."
resource: "scripts/run_smoke_test.sh"
tags: [playbook, smoke-test, integration-test, flutter, adb]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:00:00Z"
---

# Smoke Test Execution Runbook

This playbook documents the execution, verification criteria, and troubleshooting steps for the canonical smoke test suite (`integration_test/smoke_test.dart`).

## Overview of the Test Suite

The smoke test validates the primary user journeys of Beer Judge Mobile end-to-end:

| Step | Scope | Key Assertions |
| :--- | :--- | :--- |
| **1. Boot & Auth** | Launch app, check login state, sign in | Finds login fields, submits test credentials, verifies dashboard load |
| **2. Dashboard Integrity** | Validate redesigned Home dashboard | Quick Action cards ("Review Beers", "Request Feedback"), Recent Activity list |
| **3. Request Feedback** | Modal flow & Brewfather import | Verifies modal sheet presentation, "Import Recipe", Brewfather integration card |
| **4. Educational Resources** | Guidelines & Flavour Wheel | Navigates to Resources tab, asserts BJCP guideline cards and quick references |
| **5. Evaluation History** | Sensory history tabs | Verifies "Evaluations" and "Requests" tabs, confirms data rendering |
| **6. User Settings & Profile** | Profile, theme, integrations | Taps profile/settings via tooltip, confirms settings subviews and logout option |

## Execution Instructions

### Option 1: Turnkey Automated Script (Recommended)
From `testing-setup`:
```bash
# Android Emulator (Pixel_8_API_37)
./scripts/run_smoke_test.sh

# iOS Simulator (iPhone 18 Pro - iOS 27.2)
./scripts/run_ios_smoke_test.sh
# (or: ./scripts/run_smoke_test.sh --ios)
```
*Automatically boots the target virtual device (`Pixel_8_API_37` with `-gpu auto` on Android, or `iPhone 18 Pro` via `xcrun simctl` on iOS), waits for OS readiness, synchronizes the test file, and runs the Flutter integration test.*

### Option 2: Direct Flutter CLI
From the Flutter project root (`beerjudgemobilev1`):
```bash
# Android
flutter test integration_test/smoke_test.dart -d emulator-5554

# iOS Simulator
flutter test integration_test/smoke_test.dart -d "iPhone 18 Pro"
```

## Key Technical Nuances & Flake Prevention

1. **Step-Based Settling (`settle(tester, steps: 10)`)**:
   - Standard `tester.pumpAndSettle()` can timeout or hang infinitely when animated widgets (such as Google Mobile Ads banners or pulsing loaders) are running.
   - The test uses bounded step pumping (`pump(Duration(milliseconds: 200))` looped 8-15 times) to ensure stability.

2. **Single Continuous Execution Block**:
   - Flutter integration tests tear down the widget tree between independent `testWidgets` declarations.
   - All 6 journey stages execute sequentially within a unified flow to preserve login session and state continuity.

3. **Disambiguated Tooltips**:
   - The settings button uses `find.byTooltip('Settings')` rather than generic icon finders to avoid collisions with footer navigation icons.

## Troubleshooting

- **Error: "No connected devices found"**:
  - Run `adb devices`. If offline, run `adb kill-server && adb start-server`.
  - Check emulator status with `./scripts/setup_emulator.sh`.
- **Error: Emulator crashes immediately on macOS**:
  - Ensure the emulator was started with `-gpu auto` (do NOT use `-gpu host` on Apple Silicon).
