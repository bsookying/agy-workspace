---
type: "Operational Playbook"
title: "Create Feedback Request Verification Playbook"
description: "Step-by-step test procedure for validating the creation of both EZ and Pro feedback requests in Beer Judge Mobile."
resource: "lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart"
tags: [playbook, request-feedback, ez-eval, pro-eval, test-sequence, integration-test]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:15:00Z"
---

# Create Feedback Request Verification Playbook

This playbook documents the test procedure for verifying the creation of new feedback requests for both **EZ (Casual)** and **Pro (BJCP Certified)** evaluations.

---

## 1. Sequence A: Creating an EZ Feedback Request

### Steps:
1. From the Home Dashboard, tap the **"Request Feedback"** quick action card.
2. In the presentation modal, select manual entry (or Brewfather import).
3. Confirm navigation to `RequestEvaluationWidget` (`requestEvaluation`).
4. Enter beer details:
   - Beer Name: `"Test Pale Ale EZ"`
   - Select Brew Date and Package Date.
5. In the evaluation style selector, ensure **Tab 0 ("EZ Evaluation\nCasual Feedback")** is selected.
6. Verify that NO paywall modal is displayed.
7. (Optional) Toggle the **"Anonymous Feedback Request"** switch.
8. Tap the submit button.
9. Assert that navigation proceeds to `RequestFeedbackSummaryWidget` (`requestFeedbackSummary`).
10. Verify that:
    - A dynamic short URL is rendered.
    - A share button is visible.
    - A QR code card is displayed.
11. Tap "Done" or Close to return to the Dashboard.

---

## 2. Sequence B: Creating a Pro Feedback Request

### Steps:
1. Tap **"Request Feedback"** from Dashboard or History.
2. Enter beer details:
   - Beer Name: `"Test Baltic Porter Pro"`
   - Pick dates and style.
3. In the evaluation style selector, tap **Tab 1 ("Pro Evaluation\nDetailed Feedback")**.
4. Assert paywall behavior:
   - If the tester account has Pro credits: The flow proceeds smoothly.
   - If the tester account lacks credits: The `CreditPaywallBottomSheet` appears, presenting the Pro Request credit options.
5. Tap the submit button.
6. Assert database record insertion in `batches` with `evaluation_style = 'PRO'`.
7. Assert navigation to `RequestFeedbackSummaryWidget` with a valid dynamic short URL.
8. Return cleanly to the Dashboard.

---

## 3. Automated Assertion Criteria

```dart
// Check EZ vs Pro tabs
expect(find.textContaining('EZ Evaluation'), findsOneWidget);
expect(find.textContaining('Pro Evaluation'), findsOneWidget);

// Tap Pro tab
await tester.tap(find.textContaining('Pro Evaluation'));
await tester.pump(Duration(milliseconds: 300));

// Assert summary screen
expect(find.byType(RequestFeedbackSummaryWidget), findsOneWidget);
```
