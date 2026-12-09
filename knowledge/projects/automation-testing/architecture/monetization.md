---
type: Architecture Component
title: Tri-Tier Monetization & Community Economy
description: Canonical specification for the 2 EZ + 1 PRO + 2 Import starter allowance, 100% unlocked History and batch reviews, server-authoritative Beer Credit ledger, and Monthly/Annual Pro plans.
resource: lib/custom_code/actions/credit_gate.dart
tags: [monetization, iap, revenuecat, admob, beer-credits, paywall, security]
status: stable
generated:
  by: antigravity
  at: 2026-11-21T08:10:00-08:00
verified:
  - by: human:beerjudgeben
    at: 2026-11-20T23:00:00Z
---

# Tri-Tier Monetization & Community Economy Specification

Beer Judge Mobile operates on a sustainable, community-first economy balancing free organic viral adoption with server-authoritative monetization boundaries.

---

## 1. Core Principles

1. **Free Starter Allowance**: Every new user receives **2 Free EZ Requests**, **1 Free PRO Request**, and **2 Free Recipe Imports**.
2. **Reviewers / Judges Never Pay**: Evaluating someone else's beer (`proEval` / `proFeedback`) and volunteer judge PDF export (`judge_id == currentUserUid`) are **100% free forever** with zero ad friction.
3. **100% Unlocked History & Batch Reviews**: Every brew created (`Requests` tab) and every review received on any batch (`indices 0..N`) is permanently unlocked (`isArchiveBeerUnlocked() == true`, `isReviewUnlocked() == true`) and included in `BatchConsensusSummaryCard`.
4. **Zero Commercialization of Third-Party Trademarks**: Never use third-party certification trademarks in paywalls, marketing copy, or sales pitches.

---

## 2. Feature Gating & Pricing Matrix

| Feature / Action | Free Tier Allowance | Cost After Allowance | Monetization Mechanism |
| :--- | :--- | :--- | :--- |
| **Reviewing Someone's Beer** | **Unlimited** | **100% Free Always** | Ungated across EZ & Pro flows. |
| **EZ Request Labels** | **2 Lifetime Batches Free** | **1 Beer Credit ($0.99)** or Pro | Batch #3+ requires 1 Beer Credit or Pro. |
| **PRO Request Labels** | **1 Lifetime Batch Free** | **1 Beer Credit ($0.99)** or Pro | 5-category sensory rubric (`/50`). |
| **Recipe Auto-Import (Brewfather / BeerSmith)** | **2 Free Lifetime Imports** | **1 Beer Credit ($0.99)** or Pro | Eligibility pre-check (`consume: false`); charged **only after** a recipe is picked (cancelling never burns a credit). |
| **Viewing Batch Reviews & History** | **100% Free & Unlocked** | **100% Free Always** | All batches, QR reprints, and received reviews stay open forever. |
| **PDF Scoresheet Export** | **100% Free for Volunteer Judges** | **1 Video Ad / 1 Beer Credit** or Pro *(Brewers)* | Cached locally + synced to `public.user_unlocks`. |
| **Pro Subscription** | N/A | **$4.99 / mo** or **$39.99 / yr** | Unlimited batches, unlimited imports & 2-way sync, printable PDFs, zero ads. |

---

## 3. Server-Authoritative Security & Ad Guardrails (`20261120_secure_credit_ledger.sql`)

* **Client Write Lockout (`trg_users_data_protect_billing`)**: Direct PostgREST writes to `users_data.beer_credits`, `plan`, or usage counters are rejected (`42501`). All grants and spends flow through append-only `public.beer_credit_ledger`.
* **Atomic Spend & Counters**: `consume_beer_credit()` RPC and allowlisted `increment_usage_counter(text)` RPC.
* **Verified Grants Only**:
  * `admob-ssv-webhook`: Verifies Google ECDSA (P-256 / SHA-256) signatures and deduplicates per `admob:<transaction_id>`.
  * `grant-purchased-credits`: Verifies RevenueCat consumable transactions server-side before granting credits.
  * `qa_grant_beer_credits` / `qa_set_beer_credits`: Server-side `qa_credit_testers` allowlist (`isAuthorizedQaTester()` unconditionally returns `false` when `kReleaseMode == true`).
* **Release Ad Unit Guard (`lib/flutter_flow/ad_unit_ids.dart`)**: Debug builds use Google sample test units; release builds require `--dart-define-from-file=admob.release.json`, reject sample publisher IDs (`ca-app-pub-3940256099942544`), and hide all banners for Pro subscribers.
