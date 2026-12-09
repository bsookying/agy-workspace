---
type: "Environment Guide"
title: "Apple iPhone 18 Pro Simulator Specification & Setup"
description: "Hardware profile, Xcode 27 toolchain alignment, CocoaPods configuration, and automated test runners for the iPhone 18 Pro (iOS 27.2) Simulator."
resource: "scripts/setup_ios_simulator.sh"
tags: [ios, simulator, iphone18pro, xcode27, cocoapods, apple-silicon]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-11-01T14:53:00-08:00"
---

# Apple iPhone 18 Pro Simulator Specification & Setup

The canonical local iOS testing target for Beer Judge Mobile is the **Apple iPhone 18 Pro** simulator running **iOS 27.2** under **Xcode 27.2**.

## Hardware & OS Specifications

| Property | Value | Notes |
| :--- | :--- | :--- |
| **Simulator Name** | `iPhone 18 Pro` | Standard default identifier across iOS test scripts |
| **Default UDID** | `E15869F7-6FB3-4CEC-8FB7-CBF1BD06C4DD` | Dynamically resolved via `xcrun simctl list devices available -j` |
| **iOS Runtime** | `iOS 27.2` (`24B8117`) | `com.apple.CoreSimulator.SimRuntime.iOS-27-2` |
| **Xcode Toolchain** | `Xcode 27.2` (`Build 27B52`) | `/Applications/Xcode.app/Contents/Developer` |
| **Host OS** | `macOS 27.2` (`Build 26B123`) | Apple Silicon (`arm64`) |
| **Rendering Engine** | Flutter Impeller (Metal) | Native hardware-accelerated GPU rendering |
| **Simulator GUI** | `DeviceHub.app` | `/Applications/Xcode.app/Contents/Applications/DeviceHub.app` (replaces standalone `Simulator.app` in Xcode 27) |

## Critical Flutter 3.47 SwiftPM vs. CocoaPods Rule

> [!IMPORTANT]
> Flutter 3.47 enables Swift Package Manager (`enable-swift-package-manager`) by default, which routes `webview_flutter_wkwebview` to SwiftPM while `google_mobile_ads` (`6.0.0`) still resolves via CocoaPods and requires `webview_flutter_wkwebview` in its Podspec.
>
> Always keep SwiftPM disabled until `google_mobile_ads` adopts SwiftPM:
> ```bash
> flutter config --no-enable-swift-package-manager
> ```
> All iOS provisioning and runner scripts enforce this setting automatically.

## Automated Provisioning

Run the turnkey provisioning script from `testing-setup`:

```bash
./scripts/setup_ios_simulator.sh
```

This script:
1. Verifies full `Xcode.app` installation (`xcode-select -p`) and `CocoaPods` (`pod --version`).
2. Confirms an `iOS` simulator runtime is installed via `xcrun simctl`.
3. Checks if `iPhone 18 Pro` exists (or creates it automatically via `xcrun simctl create` if absent).
4. Enforces `flutter config --no-enable-swift-package-manager` and runs `flutter pub get` + `pod install` in `beerjudgemobilev1/ios`.

## Automated Test Execution

```bash
# Run the 6-stage critical-path smoke test on iPhone 18 Pro
./scripts/run_ios_smoke_test.sh
# (or: ./scripts/run_smoke_test.sh --ios)

# Run all 3 integration suites (Smoke + Examine Scoresheets + Create Request)
./scripts/run_ios_all_tests.sh
# (or: ./scripts/run_all_tests.sh --ios)

# Target a specific simulator device (e.g. parallel headless run without disturbing an active window)
HEADLESS=1 ./scripts/run_ios_all_tests.sh --device "iPhone 18 Pro Max"
```

## App Lifecycle Helper Commands

Within `beerjudgemobilev1`:
- **Start iOS Simulator & App**: `./run_app.sh --ios`
- **Graceful Shutdown**: `./stop_app.sh` (terminates `com.mycompany.beerjudge` and shuts down both Android emulators and iOS simulators, or `./stop_app.sh --ios` for iOS only).

## 6. Photo Library TCC Pre-Grant for Headless QR Save Tests

`RequestFeedbackSummaryWidget`'s **Download QR** button saves a PNG via `Gal.putImageBytes()`, which requires `NSPhotoLibraryAddUsageDescription` in `ios/Runner/Info.plist`. `scripts/run_ios_all_tests.sh` automatically pre-grants Simulator photo access before running tests so headless `WidgetTester` runs never block on native iOS TCC alerts:
```bash
xcrun simctl privacy <SIM_UDID> grant photos-add com.mycompany.beerjudge
xcrun simctl privacy <SIM_UDID> grant photos com.mycompany.beerjudge
```
