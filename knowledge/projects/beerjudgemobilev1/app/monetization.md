---
type: Architecture Component
title: Tri-Tier Monetization & Community Economy
description: Canonical specification for the 2 EZ + 1 PRO + 2 Import lifetime starter allowance, 100% unlocked History and batch reviews, unified $0.99 Beer Credits, Monthly-first pitch, and Pro subscription.
resource: lib/custom_code/actions/credit_gate.dart
tags: [monetization, iap, revenuecat, admob, beer-credits, paywall, community]
status: stable
generated:
  by: antigravity
  at: 2026-11-29T21:38:00-08:00
verified:
  - by: human:beerjudgeben
    at: 2026-11-15T10:15:00Z
sources:
  - id: community-alignment
    resource: /knowledge/log.md
    title: Real-World Monetization & Marketing Copy Consensus
---

# Tri-Tier Monetization & Community Economy Specification

Beer Judge Mobile operates on a sustainable, community-first economy designed to balance free organic viral adoption with clear monetization boundaries.

---

## 1. Core Principles

1. **Free Allowance to Hook the Brewer**:
   - Every new user receives **2 Free EZ Requests** and **1 Free PRO Request** (3 lifetime free brews total).
2. **Reviewers / Evaluators Never Pay**:
   - The person tasting and evaluating a beer is volunteering their time. Reviewing someone's beer is **100% free forever** with zero ad friction.
3. **The 3-Lens Brewer Alignment**:
   - **Brewer A (1 brew/month)**: Buys individual **$0.99 Beer Credits** (or a 3-pack for $2.49) as needed.
   - **Brewer B (2 brews/month)**: Realizes credits cost ~$3/mo and upgrades to the **$39.99/yr Annual Pro Pass**.
   - **Brewer C (4 brews/month)**: Power brewer who subscribes to **Pro Unlimited** ($39.99/yr) immediately.
4. **Authentic Craft Brewer Community Messaging**:
   - Paywalls and ad prompts are framed around mutual craft support: *"Help keep the kettle boiling for the indie homebrewers who built this app."*
   - Honest ad support messaging: **"Watching ads helps support our development."**
5. **Strict Legal Standard: Zero Commercialization of BJCP**:
   - **NEVER use the word "BJCP" in paywalls, marketing copy, or sales pitches.**
   - Use: *"Pro Scoresheets"*, *"Detailed Sensory Breakdown"*, *"5-Category Comprehensive Scoresheets"*, *"Competition-Ready Evaluation"*.

---

## 2. Feature Gating & Pricing Matrix

| Feature / Action | Free Tier Allowance | Cost After Allowance | Monetization Mechanism |
| :--- | :--- | :--- | :--- |
| **Reviewing Someone's Beer** | **Unlimited** | **100% Free Always** | Ungated. Reviewers are guided through structured prompts for free. |
| **EZ Request Labels** | **2 Lifetime Batches Free** | **1 Beer Credit ($0.99)** or Pro | Hard lifetime cap. Batch #3+ requires a Beer Credit or Pro Sub. |
| **PRO Request Labels** | **1 Lifetime Batch Free** | **1 Beer Credit ($0.99)** or Pro | Full 5-category sensory prompts (Aroma, Appearance, Flavor, Mouthfeel, Overall). |
| **Viewing Reviews on Any Batch** | **100% Free & Unlocked** | **100% Free Always** | Every review received on any created batch is immediately visible and included in `BatchConsensusSummaryCard`. |
| **Recipe Auto-Import (Brewfather)**| **2 Free Lifetime Imports** | **1 Beer Credit ($0.99)** or Pro | Educational modal: *"First 2 on us!"*. 2-way sync included. |
| **Evaluation & Brew History** | **100% Free & Unlocked** | **100% Free Always** | Every brew you create (`Requests` tab) and every beer you evaluate (`Feedback` tab) stays unlocked in History forever. |
| **PDF Scoresheet Export** | **100% Free for Volunteer Judges** | **1 Video Ad / 1 Beer Credit** or Pro *(Brewers)* | Volunteer judges export/share 100% free; brewers unlock received review PDFs via 1 ad, 1 credit, or Pro. |
| **Pro Subscription** | N/A | **$4.99 / mo** or **$39.99 / yr** | Unlimited batches, unlimited recipe imports & 2-way sync, printable PDFs, zero ads. |

---

## 3. Product Offerings & In-App Purchases (RevenueCat)

| SKU Identifier | Product Name | Price (USD) | Entitlement |
| :--- | :--- | :--- | :--- |
| `beer_credit_single` | 1 Beer Credit | $0.99 | 1 Request Label (EZ or PRO) or 1 Recipe Import |
| `beer_credit_pack_3` | 3 Beer Credits Pack | $2.49 | 3 Beer Credits ($0.83 / brew) |
| `sub_pro_monthly` | Pro Monthly Pass | $4.99 / mo | Unlimited Batches, All Reviews Unlocked, Archive Access, Zero Ads (Less than a pint!) |
| `sub_pro_annual` | Pro Annual Pass | $39.99 / yr | Best Value ($3.33 / mo — Save over 30%), Unlimited Batches, Zero Ads |

### The Up-Sell & Full-Screen Paywall Flow
* **Contextual Modals (`CreditPaywallBottomSheet`)**: Pitch **Monthly ($4.99/mo) — "Less than a pint of beer!"** first, then present the **Annual Up-Sell Sheet** (`$39.99/year` · `$3.33/mo` · Save 33%) when tapped.
* **Full-Screen `PaywallWidget`**: Includes an explicit segmented **`Monthly` (`$4.99 / Month`) | `Annual · Save 33%` (`$39.99 / Year ($3.33/mo)`)** toggle on the Pro card (defaulting to Annual best value) and purchases the matching `annual` or `monthly` RevenueCat package.
* **Post-Onboarding Welcome (`WelcomeAllowanceSheet`)**: Replaces raw `RevenueCatUI.presentPaywallIfNeeded('pro')` at the end of `OnBoardingWidget` with our community-aligned welcome sheet reassuring new members that judging others' beer is 100% free forever and highlighting their 3 free starter brews (2 EZ + 1 Pro).
* **Cross-Device Cloud Sync for Paid Unlocks (`public.user_unlocks`)**: Permanent Beer Credit & Rewarded Video unlocks (`archive_beer`, `pdf_export`, `evaluation`, `review_batch`) are cached locally in user-scoped `SharedPreferences` and bidirectionally synced to `public.user_unlocks` via `syncUserUnlocksFromCloud()` so unlocks survive reinstalls and sync across iPhone, iPad, and Android.
* **Server-Authoritative Beer Credit Ledger (2026-11-20, `supabase/migrations/20261120_secure_credit_ledger.sql`)**:
  - Clients **cannot** write `users_data.beer_credits`, `plan`, or usage counters (guard trigger `trg_users_data_protect_billing`). Every grant/spend is recorded in the append-only, idempotent `public.beer_credit_ledger`.
  - **Spend**: `consume_beer_credit()` RPC (atomic, no double-spend). **Free counters**: `increment_usage_counter(text)` RPC.
  - **Rewarded ads**: credited only by `admob-ssv-webhook` after Google ECDSA signature verification (de-duped per AdMob `transaction_id`); the app sets `ServerSideVerificationOptions.userId` to the Supabase UID and polls via `awaitRewardedAdCredit()`.
  - **Purchases**: credited only by `grant-purchased-credits`, which verifies RevenueCat consumable transactions server-side (de-duped per transaction, honoring `RC_CREDIT_GRANT_CUTOFF`).
  - **Recipe imports** use an eligibility-only pre-check (`allowCreditAction(consume: false)`) and are charged via `recordFreeCreditUse()` **only after** a recipe is actually picked — cancelling the Brewfather/BeerSmith sheet never costs a credit.
  - **QA accounts** get credits via `qa_grant_beer_credits` / `qa_set_beer_credits`, gated by the server-side `qa_credit_testers` table (plus the client `kReleaseMode` guard).
  - **Ads**: ad unit IDs resolve through `lib/flutter_flow/ad_unit_ids.dart` — Google test IDs in debug only; release builds require `--dart-define-from-file=admob.release.json` and hide any unconfigured slot. Banners never render for Pro subscribers.

---

## 4. Customized Paywall Copy Across the 6 Touchpoints

### Touchpoint 1: EZ Request #3+ (Creating a 3rd Casual Batch)
*Trigger: Tapping "Request Feedback" after using their 2 free lifetime batches.*
> **🍺 Third batch's the charm! Keep the feedback flowing.**  
> You've brewed through your first 2 free batches on us! We're homebrewers building tools to help each other chase our brewing dreams.  
> For **less than a pint of beer ($4.99/mo)**, get unlimited batches all month long—or grab a single Beer Credit for $0.99.  
> `[ 🍺 Go Pro — $4.99/mo (Less than a pint!) ]`  
> `[ 1 Beer Credit — $0.99 ]`

### Touchpoint 2: PRO Request #2+ (Deep Sensory Feedback)
*Trigger: Tapping the "Pro Evaluation" tab after using their 1 free lifetime Pro batch.*
> **🏆 Better Feedback. Better Beer.**  
> You've seen the difference real sensory data makes. From dialing in hop aroma to diagnosing fermentation flaws, detailed feedback is how homebrewers become master brewers.  
> For **less than a single packet of yeast ($4.99/mo)**, unlock unlimited comprehensive 5-category evaluations—or unlock this single batch for $0.99.  
> `[ 🏆 Go Pro — $4.99/mo (Less than a pint!) ]`  
> `[ 🍺 1 Beer Credit — $0.99 ]`

### Touchpoint 3: Recipe Auto-Import #3+ (Brewfather 2-Way Sync)
*Trigger: Tapping "Brewfather" or "Import XML" after using their 2 free trial imports.*
> **🔄 Less time typing. More time brewing.**  
> Your first 2 recipe imports were on the house! Skip the tedious manual data entry and keep your 2-way Brewfather sync running seamlessly.  
> For **less than a pint of beer ($4.99/mo)**, get unlimited 2-way sync on every batch—or grab a single sync credit for $0.99.  
> `[ ⚡ Go Pro — $4.99/mo (Less than a pint!) ]`  
> `[ 🔄 1 Sync Credit — $0.99 ]`

### Touchpoint 4: PDF Scoresheet Export (Brewers Exporting Received Reviews)
*Trigger: Brewer tapping "Share" or "Download scoresheet" on a received review (`brewer_id == currentUserUid`). Volunteer judges (`Feedback` tab / `judge_id == currentUserUid`) export and share 100% free with zero prompts.*
> **📄 Your brew deserves to be on paper.**  
> Print or share a competition-ready evaluation scoresheet.  
> Watch 1 quick video or use 1 Beer Credit to unlock this PDF permanently—or get instant 1-tap exports on every brew with Pro for **less than a pint ($4.99/mo)**.  
> `[ 📄 Go Pro — $4.99/mo (Less than a pint!) ]`  
> `[ 🍺 1 Beer Credit — $0.99 ]`  
> `[ 🎬 Watch 1 Quick Video (Free) ]`

### Touchpoint 5: Welcome / Post-Onboarding
*Trigger: Reaching the end of the new user signup flow.*
> **🍻 Built by homebrewers, for homebrewers.**  
> We built Beer Judge Mobile with a simple belief: homebrewers support each other's dreams, and honest feedback makes better beer.  
> Your first **3 brews are on the house** (2 EZ + 1 PRO). Or, join Pro today for **less than a pint ($4.99/mo)** to unlock the ultimate brewing companion.  
> `[ 🍺 Start Free (3 Batches on Us) ]`  
> `[ 🏆 Go Pro — $4.99/mo (Less than a pint!) ]`

---

## 5. 100% Open Batch Reviews & Consensus (`RequestSummaryWidget`)

When a brewer creates a batch (using a free starter allowance, a Beer Credit, or Pro), **100% of reviews received on that batch (`indices 0..N`) are permanently open and unlocked**:
- `isReviewUnlocked()` always returns `true`.
- Every received evaluation is immediately displayed in `RequestSummaryWidget` (`Feedback list` tab) and aggregated into `BatchConsensusSummaryCard` (`PANEL CONSENSUS` average score + recurring off-flavor callouts).

---

## 6. History Page Rules (`HistoryWidget`)

1. **100% Open Brew History (`Requests` Tab)**:
   - `isArchiveBeerUnlocked()` always returns `true`. Every brew a user creates stays permanently open, searchable, and comparable in History (`Requests` tab) with zero archive locks, including full access to `BatchModalWidget` (`Reprint Labels` / QR regeneration) and `RequestSummaryWidget`.
2. **Volunteer Judge `Feedback` Tab & PDF Export**:
   - Browsing, opening, sharing, and downloading PDFs for evaluations you judged (`Feedback` tab / `judge_id == currentUserUid`) is **100% free and unlimited** with zero ad friction.
   - Brewers exporting PDFs of received reviews unlock each evaluation PDF permanently via **1 rewarded video ad**, **1 Beer Credit**, or **Pro**.
3. **Single Clean Bottom Banner**:
   - Only a single anchored 50px adaptive banner renders at the bottom of History (no in-feed banners injected between History cards).

---

## 7. Ad Placement Strategy (Non-Pro Users)

1. **Strict Legal Safe-Zone (Zero Commercialization)**:
   - **ZERO ads of any kind** on Style Guidelines, Style Selector, Educational Resources, Evaluation steps, or Scoresheet Summary screens (`FeedbackSummaryEZWidget`, `FeedbackSummaryProWidget`, `OverallImpressionEzCopyWidget`, `OveralllImpresionProWidget`) — anywhere BJCP style guidelines or scoresheets are referenced.
2. **Passive Banner Ads**:
   - Single adaptive banner placed strictly at the bottom of the **Dashboard** and **History** screens only. Active banners subscribe to `revenue_cat.isProNotifier` and dispose immediately on mid-session Pro activation.
3. **No Transition Ads on Request Creation**:
   - Dropped to protect the viral QR-code sharing flow. When a brewer creates a batch/label, they should immediately be able to share or show the QR code without being blocked by a full-screen ad.
4. **Pre-Release Store Compliance Hardening (`2026-11-29`)**:
   - RevenueCat `appUserID` syncs on cold launch, auth stream updates, and Apple Sign-In; `purchasePackage()` fetches offerings on demand, aligns `$rc_annual`/`$rc_monthly` with `sub_pro_annual`/`sub_pro_monthly`, and respects `purchaseCancelledError`.
   - `credit_gate.dart` fails closed on Supabase query errors; `RequestEvaluationWidget` pre-checks credits non-destructively before `SameBeerModalWidget`; `_AnnualUpsellSheet` includes Apple Guideline 3.1.2 auto-renewal disclosure, Restore Purchase, Privacy Policy, and Terms & Conditions links; `ios/Runner/PrivacyInfo.xcprivacy` and `NSUserTrackingUsageDescription` are populated.

---

## 8. Open Discussion Items with Steve

* [ ] **Casual Reviewer Onboarding**: Evaluate whether to offer a lightweight **Mobile Web Review Form** (instant 10-second review in Safari/Chrome without an App Store download for festival attendees) vs. **Requiring a full App Store app install**.
