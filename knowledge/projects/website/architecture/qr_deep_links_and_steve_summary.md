---
type: Architecture & Co-Founder Brief
title: QR Bottle Scan Flow, Universal Links Audit & Co-Founder Summary for Steve
description: Ground-truth audit of iOS/Android deep linking and Universal Links across beerjudgemobilev1 and beerjudgemobile.com, real-world taster flow analysis, and phased improvement options for Ben & Steve.
resource: site/pages/1008-app-download/content.html
tags: [universal-links, app-links, deep-links, qr-codes, onboarding, steve-summary]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T14:23:00-08:00
---

# QR Bottle Scan Flow, Universal Links Audit & Co-Founder Summary for Steve

> **Status**: Documented for Ben & Steve review (`fix/website-v1-updates`). Current staged draft (`#1164`) fixes the Android Google Play fallback bug and restyles `/app-download/` into the Craft Malt & Hop card while holding off on copy/flow changes below until Ben & Steve decide which options to adopt.

---

## 1. Executive Summary for Steve: Current State of Universal Links & Deep Linking

We audited the mobile app repository (`beerjudgemobilev1`) alongside the live website (`beerjudgemobile.com`) to verify how QR bottle labels and share links actually work end-to-end today:

| Layer | File / Location Checked | Current Ground-Truth State |
| :--- | :--- | :--- |
| **QR & Share Link Generation (App)** | `lib/custom_code/actions/create_short_link.dart` & `create_long_link.dart` | Every printed QR bottle label and shared link generates a standard HTTPS web URL pointing to **`https://beerjudgemobile.com/app-download/?page=EvaluationStartBeer&id=<batchId>`** (or `?id=<evalId>&type=EZ\|PRO` for completed scoresheets). |
| **iOS Universal Links** | `ios/Runner/Runner.entitlements` & `ios/Runner/Info.plist` | **Not enabled yet.** `Runner.entitlements` is empty (`<dict></dict>`) — `applinks:beerjudgemobile.com` is not configured. `Info.plist` only registers the custom URL scheme **`beerjudge://`** (`beerjudge://beerjudge.com/...`). |
| **Android App Links** | `android/app/src/main/AndroidManifest.xml` (lines 46–52) | **Not enabled for HTTPS yet.** `<intent-filter android:autoVerify="true">` is attached only to custom scheme `beerjudge://beerjudge.com`, not `https://beerjudgemobile.com/app-download`. |
| **Website Verification Files** | `https://beerjudgemobile.com/.well-known/` | Neither `/.well-known/apple-app-site-association` (Apple) nor `/.well-known/assetlinks.json` (Google) exists on `beerjudgemobile.com` yet. |
| **How Deep Linking Works Today** | `site/pages/1008-app-download/content.html` | Because Universal Links / App Links aren't set up yet, **every QR scan opens Safari/Chrome first** at `/app-download/`. Tapping **"Open App Now"** runs JavaScript that fires `beerjudge://beerjudge.com/...` (iOS) or `intent://beerjudge.com/...` (Android). |

### Three Bugs / Friction Points Uncovered in Today's Flow

1. **Broken Android Google Play Fallback (`content.html:180` — Fixed in Staged Draft `#1164`)**:
   * Live `/app-download/` wrapped `${encodeURIComponent(marketUrl)}` in double quotes instead of JS backticks and misspelled `marketUrl` (`var marketURL` on line 172). When an Android user tapped **Open App Now** *without* the app installed, Chrome failed to redirect to Google Play.
2. **Case-Sensitive Flutter `GoRouter` Mismatch (`nav.dart` vs. `content.html`)**:
   * In `beerjudgemobilev1`, `GoRouter` is case-sensitive (`caseSensitive: true` default) and falls back to `DashboardWidget()` when a path doesn't match:
     * App expects **`evaluationStartBeer/:batchId`** (lowercase `e`), whereas `/app-download/` sends **`EvaluationStartBeer/<id>`** (capital `E`).
     * App expects **`feedbackSummaryPro/:evaluationId`** (`Pro`), whereas `/app-download/` sends **`feedbackSummaryPRO/<id>`** (`PRO`).
   * **Impact**: Even when the user *already has the app installed*, tapping **Open App Now** can fail route matching and drop them onto the Home Dashboard instead of opening the scanned beer!
3. **New-User Messaging & "Post-Install Lost Beer" Friction**:
   * Imagine a brewer hands a bottle to a friend who **does not have Beer Judge Mobile installed**:
     1. **Wrong audience message**: Generic brewer trial phrasing (*"Ready to Start? / The first few are on us!"*) makes a volunteer taster think rating their friend's beer is a paid trial — even though **evaluating someone else's beer is 100% free forever** (`monetization.md` §1.2; only *brewers creating batches* have the `2 EZ + 1 Pro` starter allowance + paywalls).
     2. **Store install strips `?id=`**: When that friend taps App Store or Google Play, installs the app, and signs up, Apple and Google strip the `?id=<batchId>` URL parameter. The newly installed app opens to an empty Dashboard with no clue which bottle they just scanned unless we tell them to scan the QR label once more (or return to the tab and tap *Open App Now*).

---

## 2. Phased Recommendations & How Each Improves the User Experience

### Option / Phase 1: Immediate Website-Only Improvements on `/app-download/` (`#1008`)
*Requires **zero mobile app binary changes** and **zero App Store / Play Store review** — can be staged and published directly from `beerjudgemobile/website`.*

1. **Fix `GoRouter` Path Casing in `/app-download/` JS**:
   * Change `EvaluationStartBeer/${id}` → `evaluationStartBeer/${id}` and `feedbackSummaryPRO/${id}` → `feedbackSummaryPro/${id}` (plus fix the Android `S.browser_fallback_url` already in Draft `#1164`).
   * **How this improves things**: Tapping **Open App Now** opens the **exact scanned beer or scoresheet** inside the app instead of dumping users on the Dashboard.
2. **Smart Intent-Aware Copy (Adapts Automatically Based on `?id=` in the URL)**:
   * **Scenario A — Friend Scans a Bottle QR Label (`?id=<batchId>` present)**:
     * Headline: **"Invited to Rate This Brew?"**
     * Reassurance: *"Guided prompts walk you through aroma, flavor, and quick ratings — **rating a friend's beer is always free**."*
     * **First time here? (2-step post-install guide)**:
       1. *Download the app below & create your free account.*
       2. *Scan the bottle QR label once more (or return here & tap **Open App Now**) to load this beer.*
   * **Scenario B — Shared Completed Scoresheet (`?id=<evalId>&type=EZ|PRO`)**:
     * Headline: **"View Tasting Scoresheet"**
   * **Scenario C — Brewer Clicks General Download (`/app-download/` with no `?id=`)**:
     * Headline: **"Ready to Start?"** + *"The first few are on us! Cheers."*
   * **How this improves things**: Volunteer tasters immediately know what they're doing, know they won't hit a paywall for helping their friend, and know exactly how to open the beer right after installing.

---

### Option / Phase 2: Native iOS Universal Links & Android App Links (Recommended for Next App Release)
*Requires hosting 2 small JSON files on `beerjudgemobile.com` + a lightweight config update in `beerjudgemobilev1`.*

* **What Steve & Ben Configure**:
  1. **On `beerjudgemobile.com`**: Host `/.well-known/apple-app-site-association` (with Apple Team ID + Bundle ID) and `/.well-known/assetlinks.json` (with Google Play App Signing SHA-256 certificate fingerprint).
  2. **In `beerjudgemobilev1`**:
     * Add `applinks:beerjudgemobile.com` to `ios/Runner/Runner.entitlements`.
     * Add an HTTPS `<intent-filter android:autoVerify="true">` for `https://beerjudgemobile.com/app-download` in `AndroidManifest.xml`.
     * Map `/app-download` query parameters (`?id=...&type=...`) in `nav.dart` to route straight to `evaluationStartBeer/:batchId` or `feedbackSummaryEZ|Pro/:evaluationId` (preserving `setRedirectLocationIfUnset` across login if signed out).
* **How This Improves Things**:
  * **Existing app users skip the web browser completely**: Pointing an iPhone or Android camera at a bottle QR label jumps **directly into that beer inside Beer Judge Mobile in ~0.2 seconds** — zero Safari/Chrome tab, zero extra "Open App Now" tap!
  * **Cleaner page for new users**: Once installed users bypass the browser automatically, virtually everyone who lands on `/app-download/` is a **brand-new user** who needs to install the app, allowing `/app-download/` to focus 100% on welcoming and onboarding them cleanly.

---

### Option / Phase 3: Future High-Delight Taster Onboarding Ideas (Product Backlog)
1. **Show the Live Beer Name & Style on `/app-download/`**:
   * A tiny read-only public Supabase Edge Function (`get-public-batch-preview?id=<batchId>` returning only non-sensitive `beer_name`, `style`, `abv`, and brewer first name) lets `/app-download/` display *"🍺 Centennial West Coast IPA · Batch #4"* right on the web card before install — boosting install trust and excitement.
2. **Post-Install Deferred Handoff (Zero Second Scan)**:
   * Copy a lightweight token or match install session so opening the app for the first time automatically pops up *"Continue to Centennial West Coast IPA?"* without even needing to scan the bottle a second time.
3. **Zero-Install Mobile Web `EZ` Rating (Long-Term Viral Loop)**:
   * Allow casual backyard friends to submit a quick 45-second `EZ` rating right in mobile Safari/Chrome with zero download friction, then prompt *"Want to save your tasting history or brew your own? Get Beer Judge Mobile!"* at submission.
