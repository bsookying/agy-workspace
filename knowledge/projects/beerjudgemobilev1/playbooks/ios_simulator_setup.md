---
type: Playbook
title: iOS Simulator & Xcode 27 Toolchain Setup
description: Environment configuration, CocoaPods dependency resolution, and simulator lifecycle commands for running Beer Judge Mobile on iOS 27.2.
resource: ios/Podfile
tags: [ios, xcode, simulator, cocoapods, devicehub, flutter]
status: stable
generated:
  by: antigravity/v2.0
  at: 2026-11-01T14:34:00-08:00
---

# iOS Simulator & Xcode 27 Toolchain Setup

Canonical environment guide and operational runbook for building, launching, and testing **Beer Judge Mobile v1** on the local macOS iOS Simulator.

---

## 1. Verified Host & Toolchain Baseline

| Component | Version / Identifier | Notes |
| :--- | :--- | :--- |
| **macOS** | `27.2` (`Build 26B123`, `arm64`, Apple M5) | Upgraded from `26.2` to meet Xcode 27.2 minimum OS (`26.6+`) |
| **Xcode** | `27.2` (`Build 27B52`) | Installed at `/Applications/Xcode.app` (App Store ID `497799835`) |
| **iOS Runtime** | `iOS 27.2` (`24B8117`) | `com.apple.CoreSimulator.SimRuntime.iOS-27-2` |
| **Default iOS Device** | `iPhone 18 Pro` | UDID `E15869F7-6FB3-4CEC-8FB7-CBF1BD06C4DD` |
| **Simulator GUI** | `DeviceHub.app` | `/Applications/Xcode.app/Contents/Applications/DeviceHub.app` (replaces standalone `Simulator.app` in Xcode 27) |
| **CocoaPods** | `1.17.0` (Homebrew, Ruby `4.0.9`) | 20 Podfile dependencies / 41 total pods installed |
| **Flutter SDK** | `3.47.7` (stable) | `enable-swift-package-manager` set to `false` |

---

## 2. Critical Build Configurations

### 2.1 Swift Package Manager vs. CocoaPods Alignment
Flutter 3.47 enables Swift Package Manager (SwiftPM) by default, which causes `webview_flutter_wkwebview` (`3.22.0`) to resolve via SwiftPM while `google_mobile_ads` (`6.0.0`) still resolves via CocoaPods and declares a hard podspec dependency on `webview_flutter_wkwebview`.

Keep SwiftPM disabled on the host toolchain until `google_mobile_ads` adopts SwiftPM:
```bash
flutter config --no-enable-swift-package-manager
flutter pub get
cd ios && pod install
```

### 2.2 Xcode 27 RevenueCat Compatibility Hook
`ios/Podfile` includes `patch_revenuecat_paywall_color_for_xcode27` inside `post_install` to prevent synthesized memberwise initializer collisions on older RevenueCat Swift sources under Xcode 27+. Current CocoaPods resolution installs `RevenueCat (5.90.1)` cleanly alongside `IPHONEOS_DEPLOYMENT_TARGET = '15.0'`.

---

## 3. Simulator Lifecycle Commands

### Boot & Display Simulator
```bash
# Boot default iPhone 18 Pro simulator
xcrun simctl boot "iPhone 18 Pro" || true

# Open Xcode 27 DeviceHub GUI window
open "/Applications/Xcode.app/Contents/Applications/DeviceHub.app"
```

### Launch Application
```bash
# Via unified launcher script
./run_app.sh --ios

# Or directly via Flutter CLI
flutter run -d "iPhone 18 Pro"
```

### Shut Down Simulator & App
```bash
# Via unified shutdown script (stops both Android emulators and iOS simulators)
./stop_app.sh

# Or target iOS Simulator only
./stop_app.sh --ios
```

---

## 4. Automated Smoke & Full End-to-End Verification

Run the 6-stage critical-path smoke test or the complete 4-suite E2E runner on the iOS Simulator:
```bash
# Smoke test only
flutter test integration_test/smoke_test.dart -d E15869F7-6FB3-4CEC-8FB7-CBF1BD06C4DD

# Or run all 4 iOS integration suites from ~/testing-setup
cd ~/testing-setup && ./scripts/run_ios_all_tests.sh
```
* **Verified Baseline (2026-11-01)**: **4/4 Suites Passed (`smoke_test.dart`, `examine_scoresheet_test.dart`, `create_request_test.dart`, `e2e_ios_scenarios_test.dart`)** on **iOS 27.2 Simulator**—validating `ben+tester2@beerjudgemobile.com` login, native iOS AdMob `BannerAd` rendering, Credit Banking, Profile Settings & Brewfather API Integrations, BeerSmith XML import, Anonymous requests, iOS Photo Library QR save (`NSPhotoLibraryAddUsageDescription` + `Gal`), Duplicate Batch `#2` creation, 4-step EZ Sensory Review (`DONE`), 5-tab Pro BJCP Scoresheet (`41/50 Excellent`), Brewery Archive 4th-brew paywall, and 3-ad PDF export gate.

