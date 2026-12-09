---
type: Playbook
title: Automated iOS & Android Marketing Capture Pipeline
description: End-to-end guide for 9:41 status-bar simulator/emulator choreography, Headless Chrome 4:5 card rendering, and native Swift AVAssetWriter MP4 compositing.
resource: scripts/
tags: [playbook, simulator, emulator, chrome-headless, avfoundation, video, screenshots]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-07T22:12:00-08:00
---

# Automated iOS & Android Marketing Capture Pipeline

## 1. Clean Device Preparation (`9:41` Status Bar & Zero Debug Clutter)

* **Flutter Debug Ribbon & Test Ads**: Set `WidgetsApp.debugAllowBannerOverride = false;` and register `TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger.setMockMessageHandler('plugins.flutter.io/google_mobile_ads', (_) async => const StandardMethodCodec().encodeSuccessEnvelope(null));` before `app.main()` so zero `DEBUG` ribbons or `"Test Ad"` banners appear.
* **iOS Simulator (`iPhone 18 Pro`)**:
  ```bash
  xcrun simctl status_bar booted override \
    --time "9:41" --dataNetwork wifi --wifiMode active --wifiBars 3 \
    --cellularMode active --cellularBars 4 --batteryState charged --batteryLevel 100
  ```
* **Android Emulator (`Pixel_8_API_37` — Apple Silicon `-gpu auto`)**:
  ```bash
  adb -s emulator-5554 shell settings put global sysui_demo_allowed 1
  adb -s emulator-5554 shell am broadcast -a com.android.systemui.demo -e command enter
  adb -s emulator-5554 shell am broadcast -a com.android.systemui.demo -e command clock -e hhmm 0941
  adb -s emulator-5554 shell am broadcast -a com.android.systemui.demo -e command notifications -e visible false
  adb -s emulator-5554 reverse tcp:8913 tcp:8913
  ```

## 2. Host Capture Coordinators (`scripts/`)

* `scripts/ios_capture_server.py` (`127.0.0.1:8912`): Receives `/snap?name=...`, `/record_start?name=...`, and `/record_stop` HTTP triggers from a running Flutter `integration_test` and invokes `xcrun simctl io` for frame-exact `1206×2622` PNGs and H.264 MP4s.
* `scripts/android_capture_server.py` (`127.0.0.1:8913` via `adb reverse`): Invokes `adb exec-out screencap -p` (`1080×2400` PNG) and `adb shell screenrecord` (`8 Mbps` H.264 MP4).

## 3. Card & Video Compositors (`scripts/`)

* `scripts/render_four_week_campaign.py`, `scripts/render_ios_facebook_cards.py` & `scripts/render_framed_videos_and_android.py`: Uses Headless Google Chrome (`--headless=new --force-device-scale-factor=2 --window-size=1080,1350`) to render `Work Sans` + `Roboto Slab` `4:5` cards and `1080×1350` single/dual-phone video plates.
* `scripts/compose_framed_mp4.swift`: Composites a single raw simulator/emulator MP4 into a rounded-bezel `1080×1350` 30fps H.264 (`6.5 Mbps`) silent-scroll Facebook video.
* `scripts/compose_dual_framed_mp4.swift`: Synchronizes and composites **two** raw MP4 streams side-by-side (`Left Brewer` + `Right Taster`) onto a `1080×1350` 30fps H.264 (`7.5 Mbps`) split-screen Facebook video across iOS, Android, or Cross-Platform pairings.
* `scripts/mp4_to_gif.swift`: Converts `.mp4` clips into looping `.gif` previews via native macOS `AVFoundation` + `ImageIO`.
