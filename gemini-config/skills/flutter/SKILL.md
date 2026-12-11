---
name: flutter
description: >-
  Comprehensive guide and toolkit for Flutter development, state management (Riverpod, Provider, FlutterFlow AppState),
  build pipelines (APK/AAB/iOS), debugging, test automation, and hot reload workflows.
  Use whenever analyzing, building, running, debugging, or modifying Flutter applications.
---

# Flutter Engineering & Workflow Guide

Comprehensive guide for developing, compiling, testing, and debugging Flutter applications across Android, iOS, and multi-platform targets.

---

## 1. Environment & Diagnostics

### Health Check
Always verify toolchain health and environment variables before diagnosing build failures:
```bash
flutter doctor -v
```

### Essential Environment Variables (macOS/zsh)
Ensure Java and Android SDK paths are exported in `~/.zshrc`:
```bash
export ANDROID_HOME="$HOME/Library/Android/sdk"
export JAVA_HOME="/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home"
export PATH="$JAVA_HOME/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH"
```

### Dependency Management
```bash
# Fetch declared dependencies
flutter pub get

# Check for outdated packages
flutter pub outdated

# Run code generators (Freezed, JsonSerializable, Riverpod)
dart run build_runner build --delete-conflicting-outputs
```

---

## 2. Compilation & Codebase Health

### Code Analysis
Always run static analysis before committing or completing tasks:
```bash
flutter analyze
```
* Treat errors as blocking.
* Review deprecation warnings (e.g. `.withOpacity()` $\rightarrow$ `.withValues()`, `activeColor` $\rightarrow$ `activeThumbColor`/`activeTrackColor`).

### Building APKs & Bundles
```bash
# Build Debug APK (Fastest, unminified)
flutter build apk --debug

# Build Release APK
flutter build apk --release

# Build Google Play App Bundle (AAB)
flutter build appbundle --release

# Bypass transient Gradle dependency version warnings if needed
flutter build apk --debug --android-skip-build-dependency-validation
```

---

## 3. Running & Hot Reloading on Devices

### Device Detection
```bash
flutter devices
```

### Launching on a Specific Device
```bash
flutter run -d emulator-5554
```

### Interactive Terminal Keybindings (During `flutter run`)
When running in an interactive terminal or daemon:
* `r`: **Hot Reload** (Sub-second UI update, preserves state).
* `R`: **Hot Restart** (Restarts app, resets widget state, re-runs `initState`).
* `h`: Show list of available commands.
* `p`: Toggle debug painting (visual layout bounds).
* `o`: Toggle platform between Android and iOS.
* `b`: Toggle platform brightness (dark/light mode).
* `q`: Quit running app cleanly.

---

## 4. State Management Patterns

### Riverpod (Global & Scalable State)
* Prefer `ConsumerWidget` or `ConsumerStatefulWidget` over static global singletons.
* Read vs Watch:
  - `ref.watch(provider)` inside `build()` to rebuild on state changes.
  - `ref.read(provider.notifier)` inside button callbacks and async handlers to avoid unnecessary rebuilds.

### FlutterFlow Architecture Coexistence
* FlutterFlow components use `FlutterFlowModel` (`initState`, `dispose`).
* **Tab Reset Prevention**: When nesting tabbed layouts inside async future builders or widgets that trigger `setState()`, avoid `DefaultTabController`. Instead, use `SingleTickerProviderStateMixin` with a persistent `late TabController _tabController` in the state class.
* **Safe State Calls**: Use `safeSetState(() {})` in FlutterFlow pages to guard against unmounted tree exceptions.

---

## 5. Automated Testing

### Unit & Widget Testing
```bash
flutter test
```

### Integration Testing (On Emulator / Real Device)
```bash
flutter test integration_test/app_test.dart -d emulator-5554
```

---

## 6. Troubleshooting Common Flutter Issues

| Symptom | Cause | Solution |
| :--- | :--- | :--- |
| **`Gradle task assembleDebug failed`** | Corrupt Gradle cache or lock | Run `flutter clean && flutter pub get && cd android && ./gradlew --stop && ./gradlew clean` |
| **`NDK version mismatch`** | Plugin requires newer NDK (e.g. 28.x) | Specify `ndkVersion = "28.2.13676358"` in `android/app/build.gradle` |
| **`Deprecated Member Use (Color.withOpacity)`** | Precision loss in Flutter 3.27+ | Replace `color.withOpacity(alpha)` with `color.withValues(alpha: alpha)` |
| **`MissingPluginException`** | Native code out of sync with Dart | Stop the running app, run `flutter clean`, and rebuild from scratch |
| **`Keyboard Overflow (Yellow/Black stripes)`** | Scaffold body resized by soft keyboard | Set `resizeToAvoidBottomInset: false` or wrap content in a `SingleChildScrollView` |
