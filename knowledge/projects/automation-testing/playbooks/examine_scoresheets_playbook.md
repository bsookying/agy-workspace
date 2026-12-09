---
type: "Operational Playbook"
title: "Examine Scoresheets Verification Playbook"
description: "Step-by-step test procedure for validating the inspection and rendering of both EZ and Pro BJCP scoresheets in Beer Judge Mobile."
resource: "lib/new_u_i/pages/history/history_widget.dart"
tags: [playbook, scoresheet, bjcp, test-sequence, integration-test]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:15:00Z"
---

# Examine Scoresheets Verification Playbook

This playbook documents the exact automated and manual steps required to verify that both **EZ Scoresheets** and **Pro BJCP Scoresheets** render accurately, calculate totals correctly, and navigate without error.

---

## 1. Test Invariants & Target Data

- **EZ Test Subject**: *Czech Trail Boss* (`4c8fd49b-...`) in Dataset A.
  - Verification: 1–5 star rating, multiple reviewer comments, community feedback display.
- **Pro Test Subject**: *Steve Sarkisian Pro Evaluation* (`e1f7dd87-...`) in Dataset A.
  - Verification: 50-point score, BJCP tier badge (*Outstanding* / *World-Class*), 5 category tabs, fault tags.

---

## 2. Sequence Step-by-Step

### Phase 1: Navigating to Evaluation History
1. Boot the application and verify active session (or log in via `ben+tester2@beerjudgemobile.com`).
2. Tap the **History** icon on the bottom navigation bar.
3. Assert that the **"Evaluations"** tab is active and records from Dataset A are visible.

### Phase 2: Inspecting an EZ Scoresheet
1. Scroll to and tap on the *Czech Trail Boss* evaluation card.
2. Assert that the application routes to `FeedbackSummaryEZWidget` (`feedbackSummaryEZ/:evaluationId`).
3. Verify the following UI elements:
   - Header title: *"Feedback Summary"*
   - Star rating widget renders between 1 and 5 stars.
   - Reviewer comment text is rendered (e.g. *"Over all great beer! Style is on point!"*).
   - Off-flavor tags (if any) are displayed.
   - Tap the back button (`FontAwesomeIcons.chevronLeft`) and confirm clean return to History.

### Phase 3: Inspecting a Pro BJCP Scoresheet
1. In History, locate an evaluation with `evaluationStyle == 'PRO'` (e.g., Steve Sarkisian's 46-point evaluation).
2. Tap the evaluation card.
3. Assert that the application routes to `FeedbackSummaryProWidget` (`feedbackSummaryPro/:evaluationId`).
4. Verify the following UI elements:
   - **Total Score Card**: Confirms total score (e.g. `46`) and rank badge (e.g. *"World-Class"*).
   - **Tab 1: Aroma**: Asserts sub-score out of 12 and judge's aroma descriptors.
   - **Tab 2: Appearance**: Tap the "Appearance" tab; asserts sub-score out of 3.
   - **Tab 3: Flavor**: Tap the "Flavor" tab; asserts sub-score out of 20 and hop/malt balance comments.
   - **Tab 4: Mouthfeel**: Tap the "Mouthfeel" tab; asserts sub-score out of 5 and body/carbonation notes.
   - **Tab 5: Overall Impression**: Tap "Overall impression"; asserts score out of 10.
   - **PDF Button**: Confirms presence of PDF download/share button.
5. Tap back to History.

---

## 3. Automated Assertion Criteria

```dart
// Pro Scoresheet Assertions
expect(find.byType(FeedbackSummaryProWidget), findsOneWidget);
expect(find.text('Aroma'), findsOneWidget);
expect(find.text('Appearance'), findsOneWidget);
expect(find.text('Flavor'), findsOneWidget);
expect(find.text('Mouthfeel'), findsOneWidget);
expect(find.text('Overall impression'), findsOneWidget);

// EZ Scoresheet Assertions
expect(find.byType(FeedbackSummaryEZWidget), findsOneWidget);
expect(find.text('Feedback Summary'), findsOneWidget);
```
