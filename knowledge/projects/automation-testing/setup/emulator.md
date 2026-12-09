---
type: "Environment Guide"
title: "Google Pixel 8 Emulator Specification & Setup"
description: "Hardware profile, configuration directives, and Apple Silicon compatibility rules for the Pixel_8_API_37 AVD."
resource: "scripts/setup_emulator.sh"
tags: [android, emulator, avd, pixel8, apple-silicon]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:00:00Z"
---

# Google Pixel 8 Emulator Specification & Setup

The canonical local testing target for Beer Judge Mobile is the **Google Pixel 8** virtual device running Android API 37.

## Hardware & OS Specifications

| Property | Value | Notes |
| :--- | :--- | :--- |
| **AVD Name** | `Pixel_8_API_37` | Standard identifier used in automation scripts |
| **Android API** | Android API 37 (`system-images;android-37;google_apis;arm64-v8a`) | Matches primary development target |
| **Resolution** | 1080 x 2400 | Native Pixel 8 aspect ratio (20:9) |
| **Screen Density** | 428 DPI (`hw.lcd.density=428`) | Ensures exact mobile layout rendering |
| **RAM** | 4096 MB (`hw.ramSize=4096`) | Prevents out-of-memory during Flutter hot reload |
| **VM Heap** | 512 MB (`vm.heapSize=512`) | Sufficient for image rendering and scoresheet caching |
| **vCPUs** | 4 cores (`hw.cpu.ncore=4`) | Fast compilation & fluid 60fps animations |

## Critical Apple Silicon (M-Series) Rule

> [!WARNING]
> On macOS Apple Silicon (M1/M2/M3/M4), **NEVER** use `-gpu host` when booting an Android API 37 AVD.
> 
> Due to a known upstream issue between Android Emulator QEMU and macOS Metal translation layers on API 37, `-gpu host` causes instantaneous segfaults and MESA crashes.
> 
> **Always launch the emulator using `-gpu auto`**:
> ```bash
> emulator -avd Pixel_8_API_37 -gpu auto
> ```

## Automated Provisioning

Run the turnkey provisioning script:

```bash
./scripts/setup_emulator.sh
```

This script:
1. Detects `ANDROID_HOME` (defaulting to `$HOME/Library/Android/sdk`).
2. Checks if `Pixel_8_API_37` already exists via `emulator -list-avds`.
3. If absent, installs the AVD using `avdmanager` with the `pixel_8` device profile.
4. Tunes `~/.android/avd/Pixel_8_API_37.avd/config.ini` with verified RAM, DPI, core count, and `hw.gpu.mode=auto`.

## Lifecycle Helper Commands

Within `beerjudgemobilev1`:
- **Start Emulator & App**: Run `./run_app.sh` (or tell the agent *"launch the app"*).
- **Graceful Shutdown**: Run `./stop_app.sh` (or tell the agent *"shut it down"*). This calls `adb emu kill` and shuts down any lingering Gradle daemons.
