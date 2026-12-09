---
type: "Data Specification"
title: "Dataset A: Canonical Test Reference"
description: "Reference specification for Dataset A (User: Ben), locking in 64 beers, 132 evaluations, multi-brewer feedback, and Pro scoresheets."
tags: [dataset, supabase, bjcp, sensory-evaluation, test-fixtures, multi-brewer]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:15:00Z"
---

# Dataset A: Canonical Test Reference

To ensure repeatable, realistic end-to-end and integration testing, **Dataset A** is locked in as the canonical reference data baseline for Beer Judge Mobile.

## 1. Overview & Data Diversity

Dataset A provides full multi-user collaborative testing coverage across two distinct evaluation paradigms:
1. **Multi-Brewer Community Consensus (EZ-Eval)**: Beers reviewed by multiple independent brewers with differing ratings and notes.
2. **Certified BJCP Pro Scoresheets (Pro-Eval)**: Full 50-point competition scoresheets with sub-score breakdowns, fault matrices, and rank tier badges.

## 2. User & Account Profile

| Property | Value | Notes |
| :--- | :--- | :--- |
| **User UUID** | `fc7645e7-e8ab-4c93-bba3-a13ced7af08d` | Primary owner UUID in Supabase `auth.users` |
| **Display Name** | "Ben" | Display name shown in app navigation and header |
| **Email** | `bensookying@gmail.com` | Registered via Google OAuth / Sign-in |
| **Test Credentials** | `ben+tester2@beerjudgemobile.com` | Password supplied via gitignored `.qa_secrets.json` (`BJM_TEST_PASSWORD`) |

---

## 3. Flagship Test Beer: "Czech Trail Boss" (`4c8fd49b-752e-44c9-9c89-14aa5dd96925`)

*Czech Trail Boss* serves as the primary benchmark for **multi-reviewer community consensus**. It contains **18 total evaluation records**, including **11 reviews from 10 distinct brewers and judges**:

| Reviewer UUID | Score (1–5) | Reviewer Tasting Comments | Evaluation Style |
| :--- | :--- | :--- | :--- |
| `2c990fbd-...` | **5 / 5** | *"Over all great beer! Style is on point!"* | EZ |
| `ccc5f9a5-...` | **5 / 5** | *"wonderful beer!"* | EZ |
| `dedf2a31-...` | **5 / 5** | *"Great example of the style!"* | EZ |
| `010bfae9-...` | **5 / 5** | *"Amazing"* | EZ |
| `6bbb08e9-...` | **4 / 5** | *"nice"* | EZ |
| `79afc06f-...` | **4 / 5** | *"good beer"* | EZ |
| `3e0aeb0b-...` | **3 / 5** | *"Overall excellent beer can't wait to try the dark"* | EZ |
| `b210f461-...` | **3 / 5** | *"good easy drinking beer"* | EZ |
| `1d94b683-...` | **3 / 5** | *(Rating submitted without text)* | EZ |
| `bd13e293-...` | **1 / 5** | *"good"* | EZ |

### Testing Invariants for Multi-Reviewer Beers:
- **Consensus Average**: Automated tests assert that aggregate rating computes accurately (~3.8 / 5.0).
- **Review Drill-Down**: The UI must display individual reviewer cards with distinct comments, scores, and dates.
- **Draft Isolation**: Ben's 7 private draft records must remain segregated from published community evaluations.

---

## 4. Flagship Pro-Eval BJCP Scoresheets: Steve Sarkisian (`e1f7dd87-...`)

For validating **official BJCP 50-point scoresheets**, Dataset A contains 12 evaluations from certified judge Steve Sarkisian:
- **Total Scores**: 37 to 46 out of 50.
- **Rank Tiers**: Outstanding (38–44) and World-Class (45–50).
- **Sub-Score Breakdowns**:
  - Aroma: 10–12 / 12
  - Appearance: 3 / 3
  - Flavor: 17–19 / 20
  - Mouthfeel: 4–5 / 5
  - Overall Impression: 8–10 / 10
- **Sensory Fault Tags**: DMS, Diacetyl, Acetaldehyde, Oxidation tags used to test fault matrix rendering.

---

## 5. Summary of Beer Portfolio (64 Beers Total)

Representative styles across BJCP categories:
1. **Czech Trail Boss**: Czech Pale Lager (Multi-reviewer EZ-Eval).
2. **Uncle Bens Jam**: Fruit & Spice specialty beer (Multi-cycle feedback).
3. **Big Bens Cold Lager**: Cold IPA / American Lager hybrid.
4. **Ben Mead**: Traditional and spiced honey mead entries.
5. **Big Ben Strong Wood**: Barrel-aged strong ale / wood-aged specialty.
6. **bens fest pro test**: German Festbier / Märzen lager profile.
7. **Happy St Pappy**: High-gravity stout / specialty barrel-aged.
