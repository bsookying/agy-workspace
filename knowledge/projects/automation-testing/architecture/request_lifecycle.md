---
type: "Architecture Specification"
title: "Feedback Request Creation Lifecycle"
description: "End-to-end architecture of creating feedback requests in Beer Judge Mobile, covering EZ vs Pro selection, paywalls, and short links."
resource: "lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart"
tags: [request, ez-eval, pro-eval, paywall, brewfather, short-link]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:15:00Z"
---

# Feedback Request Creation Lifecycle

The feedback request flow allows a brewer to initiate an evaluation session for their beer, invite peers or certified judges, and generate trackable evaluation records.

```mermaid
sequenceDiagram
    autonumber
    actor Brewer as Brewer (User)
    participant UI as RequestEvaluationWidget
    participant Modal as BrewfatherImportSheet
    participant Paywall as ensureCreditOrPaywall
    participant Supabase as Supabase Backend
    participant LinkGen as actions.createShortLink
    participant Summary as RequestFeedbackSummaryWidget

    Brewer->>UI: Taps "Request Feedback"
    
    alt Recipe Import
        Brewer->>Modal: Connects Brewfather / uploads BeerSmith XML
        Modal-->>UI: Pre-fills Beer Name, Style, ABV, Recipe & Batch IDs
    else Manual Entry
        Brewer->>UI: Enters Beer Name, Brew Date, Package Date
    end

    Brewer->>UI: Selects Evaluation Mode (TabBar)
    alt Tab 0: EZ Evaluation
        Brewer->>UI: Taps "EZ Evaluation - Casual Feedback"
    else Tab 1: Pro Evaluation
        Brewer->>UI: Taps "Pro Evaluation - Detailed Feedback"
        UI->>Paywall: Validates CreditAction.proRequest
        Note over Paywall: Verifies user has Pro credits or opens paywall sheet
    end

    Brewer->>UI: Toggles "Anonymous Feedback" (optional)
    Brewer->>UI: Taps Submit Button

    UI->>Supabase: Inserts record into `beers` table
    UI->>Supabase: Inserts record into `batches` (evaluation_style = 'EZ' | 'PRO')
    UI->>Supabase: Inserts initial DRAFT in `evaluations` table
    UI->>LinkGen: Invokes createShortLink(batchId, 'EvaluationStartBeer')
    LinkGen-->>UI: Returns dynamic short URL / code

    UI->>Summary: Navigates with dynamicLink & evaluationId
    Summary-->>Brewer: Displays Shareable URL, QR Code, and Share Sheet
```

---

## 1. Flow Components & Decision Logic

### 1.1 Initiation & Recipe Ingestion
- **Entry Points**: 
  - Home Dashboard Action Card: *"Request Feedback"*
  - History Page Header Button
- **Data Source Options**:
  - **Manual**: User types name, chooses dates, and picks BJCP style via `StyleSelectorCopyWidget`.
  - **Brewfather API**: Pulls active batches, pre-populating recipe ID, batch number, OG, FG, ABV, and BJCP 2021 style mapping.

### 1.2 The EZ vs. Pro Toggle (`TabBar`)
Located in `RequestEvaluationWidget` (`beerjudgemobilev1/lib/new_u_i/pages/request_evaluation/request_eva_start/request_evaluation/request_evaluation_widget.dart`):
- **Tab 0: "EZ Evaluation - Casual Feedback"**:
  - Sets `evaluation_style = 'EZ'`.
  - Free and unlimited for all registered users.
  - Reviewers are directed into the simplified 1–5 star rating flow.
- **Tab 1: "Pro Evaluation - Detailed Feedback"**:
  - Sets `evaluation_style = 'PRO'`.
  - Calls `ensureCreditOrPaywall(context, CreditAction.proRequest)`. If the user does not possess active Pro Request credits, the `CreditPaywallBottomSheet` is presented.
  - Reviewers are directed into the complete 50-point BJCP 5-category evaluation flow.

---

## 2. Database Mutations & State Transitions

When the user taps submit, the following transactions occur:
1. **`beers` Table**:
   - Creates or links the beer record (`name`, `user_id`, `base_style_id`, `beer_style`, `brewfather_recipe_id`).
2. **`batches` Table**:
   - Records `brew_date`, `package_date`, `anonymus` flag, and sets `evaluation_style = 'EZ' | 'PRO'`.
3. **`evaluations` Table**:
   - Creates an initial placeholder evaluation with `status = 'DRAFT'` and `type = 'EZ' | 'PRO'`.
4. **Short Link Creation (`actions.createShortLink`)**:
   - Generates a persistent deep link pointing to the `EvaluationStartBeer` route with the batch ID encoded.

---

## 3. Request Summary & Sharing (`RequestFeedbackSummaryWidget`)

- Displays the generated dynamic link.
- Renders an interactive QR code for in-person bottle shares and brew club meetings.
- Integrates `share_plus` native OS share sheet (SMS, WhatsApp, Email, Slack).
- Transitions the initial evaluation status to `DONE` once finalized.
