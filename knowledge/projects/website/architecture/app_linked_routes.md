---
type: Concept
title: Mobile-App Critical Route Registry
description: Hard-locked beerjudgemobile.com URLs required by the beerjudgemobilev1 Flutter app and Supabase Auth, plus deep-link router audit notes.
resource: scripts/wp_sync.py
tags: [mobile-app, deep-links, qr-codes, compliance, routes]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T12:13:00-08:00
---

# Mobile-App Critical Route Registry (`beerjudgemobilev1` ↔ `beerjudgemobile.com`)

The `beerjudgemobilev1` iOS & Android app hardcodes **8 URLs** on `https://beerjudgemobile.com`. Changing a slug or unpublishing any of these pages without an immediate `301` redirect will break QR bottle scanning, user email verification, or App Store / Play Store compliance.

`scripts/wp_sync.py` (`APP_CRITICAL_ROUTES`) enforces a **critical lock** on all 8 pages during both `audit` and `publish`.

| Page ID | Locked URL / Slug | Mobile App / Backend Caller | Critical Role |
| :---: | :--- | :--- | :--- |
| **`#1008`** | `/app-download/` | `lib/custom_code/actions/create_long_link.dart`, `create_short_link.dart` | **QR Bottle Label & Evaluation Invite Router** (`?id=<reqId>&type=EZ\|PRO`). Every printed QR bottle label and shared link hits this page! |
| **`#575`** | `/confirmation/` | Supabase Auth Redirect URL | **Email Verification Landing Page** shown after a new user confirms their account email. |
| **`#3`** | `/privacy-policy/` | `paywall_widget.dart`, `resources_widget.dart` | **Privacy Policy** — mandatory for Apple App Store & Google Play subscription paywall review. |
| **`#729`** | `/terms-of-service/` | `paywall_widget.dart`, `resources_widget.dart` | **Terms of Service** — mandatory for Apple App Store & Google Play subscription paywall review. |
| **`#889`** | `/beer-evaluation-resources/` | `resources_widget.dart` | In-app **Beer Evaluation Resources** WebView/browser link. |
| **`#528`** | `/how-to-brew-resources` | `resources_widget.dart` | In-app **How to Brew Resources** link. |
| **`#530`** | `/home-brew-competition-resources` | `resources_widget.dart` | In-app **Homebrew Competition Resources** link. |
| **`#532`** | `/legal-and-affliations` | `resources_copy_widget.dart` | Legacy **Legal & Affiliations** link (note historical spelling `affliations` — preserve slug or add `301` redirect if creating `/legal-and-affiliations/`). |

---

## `/app-download/` (`#1008`) Deep-Link Router Audit Finding

Inspection of `site/pages/1008-app-download/content.html` (lines 172–185) uncovered a live JavaScript bug affecting **Android users who tap `"Open App Now"` without the app installed**:

```javascript
var marketURL = getFallbackUrl();
...
if (/android/i.test(navigator.userAgent)) {
  const intentUrl =
    'intent://beerjudge.com/' + path +
    "#Intent;scheme=beerjudge;package=com.mycompany.beerjudge;" +
    "S.browser_fallback_url=${encodeURIComponent(marketUrl)};end";
  window.location = intentUrl;
}
```

> [!WARNING]
> **Two Bugs in One Line (`content.html:180`)**:
> 1. Double quotes (`"..."`) are used instead of template backticks (`` `...` ``), sending the literal string `${encodeURIComponent(marketUrl)}` as `S.browser_fallback_url` instead of the Google Play URL.
> 2. Variable casing mismatch: `var marketURL` (line 172) vs. `marketUrl` (line 180) — simply switching to backticks without fixing `marketURL` would throw `ReferenceError: marketUrl is not defined`.
> * **Safe Fix (on a dedicated `fix/app-download-android-fallback` branch)**: Use `` `S.browser_fallback_url=${encodeURIComponent(marketURL)};end` `` and modernize the table card styling to match the Craft Malt & Hop brand system while keeping the exact `/app-download/` URL and `?id=&type=` contract intact.
