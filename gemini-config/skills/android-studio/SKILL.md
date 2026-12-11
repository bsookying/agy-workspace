---
name: android-studio
description: >-
  Android SDK, Gradle build system, Android Studio toolchain, emulator lifecycle management (AVDs, headless/GPU, adb),
  NDK version alignment, and APK/AAB debugging procedures.
  Use whenever configuring Android SDKs, managing Android Virtual Devices (AVD), troubleshooting Gradle/AGP/KGP errors,
  or interacting with devices via ADB.
---

# Android Studio & Android Toolchain Guide

Comprehensive guide for managing the Android SDK, Android Virtual Devices (AVDs), ADB automation, Gradle builds, and debugging on macOS/Linux.

---

## 1. Toolchain Paths & Setup

### Environment Paths
Ensure these are set in `~/.zshrc` (or shell profile):
```bash
export ANDROID_HOME="$HOME/Library/Android/sdk"
export JAVA_HOME="/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home"
export PATH="$JAVA_HOME/bin:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH"
```

### Licenses & SDK Packages
```bash
# Accept all pending licenses
yes | sdkmanager --licenses

# List installed and available packages
sdkmanager --list

# Install specific build tools, platforms, or NDK
sdkmanager "platforms;android-35" "build-tools;35.0.0" "ndk;28.2.13676358"
```

---

## 2. Emulator (AVD) Lifecycle Management

### List Available AVDs
```bash
emulator -list-avds
```

### Launching an Emulator
```bash
# GUI Mode with Host GPU Acceleration (Recommended for interactive testing)
emulator -avd <AVD_NAME> -gpu host -netdelay none -netspeed full &

# Headless / No-Window Mode (For background automation / CI)
emulator -avd <AVD_NAME> -no-window -no-audio -no-boot-anim -gpu swiftshader_indirect &
```

### Waiting for Android OS Boot Completion
```bash
echo "Waiting for device to attach..."
adb wait-for-device

echo "Waiting for Android OS to finish booting..."
while true; do
  BOOTED=$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r\n')
  if [ "$BOOTED" = "1" ]; then
    break
  fi
  sleep 2
done

# Unlock the device screen
adb shell input keyevent 82
```

---

## 3. ADB Testing & Automation

### Device Verification
```bash
adb devices
```

### Screen Captures & UI Inspection
```bash
# Capture full screenshot directly to local machine
adb exec-out screencap -p > /path/to/screenshot.png

# Simulate screen tap at (X, Y) coordinates
adb shell input tap 540 1200

# Simulate typing text (no spaces, or quote appropriately)
adb shell input text "user@example.com"

# Simulate navigation key events
adb shell input keyevent 4   # Back Button
adb shell input keyevent 3   # Home Button
adb shell input keyevent 82  # Menu / Unlock
adb shell input keyevent 66  # Enter
```

### App Lifecycle via ADB
```bash
# Install APK directly
adb install -r build/app/outputs/flutter-apk/app-debug.apk

# Launch App
adb shell am start -n com.mycompany.beerjudge/.MainActivity

# Force stop App
adb shell am force-stop com.mycompany.beerjudge

# View real-time Flutter/App crash logs
adb logcat -d -s "flutter"
adb logcat *:E
```

---

## 4. Gradle & Build Architecture

### Native Build via Gradle Wrapper
From the project `android/` directory:
```bash
cd android

# Build debug APK
./gradlew assembleDebug

# Stop frozen Gradle daemons
./gradlew --stop

# Clean build artifacts and cache
./gradlew clean
```

### Resolving NDK Mismatches
When third-party Flutter plugins (like `speech_to_text`) require a specific NDK version, pin it in `android/app/build.gradle`:
```groovy
android {
    ...
    ndkVersion = "28.2.13676358"
}
```

### AGP & Gradle Compatibility Matrix
* **Gradle 8.11+ / 9.x**: Requires Java 17 or Java 21.
* **Android Gradle Plugin (AGP) 8.11+**: In `android/settings.gradle` or `android/build.gradle`.
* To bypass transient Gradle version checks during development:
  ```bash
  flutter build apk --debug --android-skip-build-dependency-validation
  ```

---

## 5. Automated App Launcher Script
To launch both the emulator and Flutter app in one command, use [`run_app.sh`](./run_app.sh) at the project root:
```bash
./run_app.sh
```

---

## 6. Graceful App & Emulator Shutdown
To gracefully terminate the running Flutter application and power down the Android emulator cleanly without corrupting emulator disk images:

### Automated Shutdown Scripts
* **macOS / Linux**:
  ```bash
  ./stop_app.sh
  ```
* **Windows (PowerShell)**:
  ```powershell
  .\stop_app.ps1
  ```

### Manual CLI Commands
```bash
# 1. Force stop the app process to flush SQLite / SharedPreferences
adb shell am force-stop com.mycompany.beerjudge

# 2. Gracefully power off the running emulator
adb -s emulator-5554 emu kill

# 3. Stop idle background Gradle daemons to free system RAM
cd android && ./gradlew --stop
```

