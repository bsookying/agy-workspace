---
type: Architecture Component
title: Profile Settings Three-Tab Architecture
description: Three-tab configuration architecture separating personal judge profile details, Brewfather Cloud API configuration, and BeerSmith XML file import instructions.
resource: lib/new_u_i/pages/profile_settings_copy/profile_settings_copy_widget.dart
tags: [settings, profile, navigation, tabs, integrations, brewfather, beersmith]
status: stable
generated:
  by: antigravity
  at: 2026-11-29T21:38:00-08:00
---

# Profile Settings Three-Tab Architecture

## 1. Architectural Layout

The settings screen (`profile_settings_copy_widget.dart`) uses a **Three-Tab Structure** to clearly separate personal judge profile settings, **Brewfather Cloud API** configuration, and **BeerSmith & BeerXML** file import instructions:

```
┌─────────────────────────────────────────────────────────────┐
│ <  Profile Settings                                       X │
├──────────────────┬──────────────────────┬───────────────────┤
│     Profile      │    Brewfather API    │     BeerSmith     │
└──────────────────┴──────────────────────┴───────────────────┘
```

### Tab 1 (`index: 0`): Profile
* **Judge Details**: First Name, Last Name, BJCP ID, Judge Rank (Dropdown: Apprentice, Recognized, Certified, National, Master, Grand Master, Honorary).
* **Affiliations**: Homebrew Club / Organization.
* **Account Credentials**: Email, Phone Number.
* **Actions**: Save Profile Changes, Cancel, Logout, Delete Account.
* **About & Style Guidelines Attribution Card**: Displays the required BJCP Beer Style Guidelines (*Copyright 2021*) permission notice and a clickable `https://www.bjcp.org` link to the official master guidelines per BJCP usage policy.

### Tab 2 (`index: 1`): Brewfather API (`Brewfather Cloud API`)
* **100% Dedicated to Brewfather**: Zero BeerSmith clutter on the Brewfather API screen.
* **Brewfather Cloud Configuration**:
  - User ID & masked API Key fields (with show/hide toggle) + `Save` and `Test Connection` actions.
  - **Conditional `Disconnect Brewfather`**: Only rendered when credentials exist (`_hasBrewfatherCredentials == true`), with confirmation modal.
  - **Progressive-Disclosure Help Accordion (`Where do I find my User ID & API Key?`)**: Auto-expanded on blank setup, auto-collapsed once credentials exist, and togglable on demand.

### Tab 3 (`index: 2`): BeerSmith (`BeerSmith & BeerXML Import`)
* **Dedicated BeerSmith / BeerXML Tab**:
  - `No API Key Needed` badge with 3-step `.bsmx` / `.xml` export instructions and a direct **`Create Request & Upload File`** button (`RequestEvaluationWidget`), paired with a `?` export-help sheet right beside `BeerSmith` on `RequestEvaluationWidget`.

---

## 2. Navigation & Deep Linking

The settings screen supports deep linking directly to a specific tab via the `initialTab` parameter or query parameter:

```dart
// Deep link to API Integrations tab (index 1)
context.pushNamed(
  ProfileSettingsCopyWidget.routeName,
  queryParameters: {'tab': '1'},
);
```

### Route Registration
In `lib/flutter_flow/nav/nav.dart`:
```dart
FFRoute(
  name: ProfileSettingsCopyWidget.routeName,
  path: ProfileSettingsCopyWidget.routePath,
  builder: (context, params) => ProfileSettingsCopyWidget(
    initialTab: params.getParam('tab', ParamType.String),
  ),
),
```

### State Retention Pattern
`ProfileSettingsCopyWidget` implements `SingleTickerProviderStateMixin` and instantiates a persistent `late TabController _tabController`. This guarantees that async operations, SnackBars, and `setState()` calls do not reset the tab index back to 0.
