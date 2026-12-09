---
type: Architecture Component
title: Brewfather Cloud Integration & Credential Lifecycle
description: Cloud recipe and batch synchronization with Brewfather REST API, secure credential storage, and two-way status validation.
resource: lib/custom_code/actions/brewfather_api.dart
tags: [brewfather, api, recipes, batches, integrations, settings]
status: stable
generated:
  by: antigravity
  at: 2026-11-15T10:15:00-08:00
---

# Brewfather Cloud Integration & Credential Lifecycle

## 1. Overview & Architecture

Beer Judge Mobile provides seamless recipe and batch importing from [Brewfather](https://brewfather.app), allowing homebrewers and judges to pull recipe parameters (malt, hops, yeast, target gravity, style, batch numbers) directly into sensory evaluation scorecards.

### Core Components
* **API Service (`lib/custom_code/actions/brewfather_api.dart`)**:
  - Encapsulates REST API v2 communication using HTTP Basic Authentication (`base64Encode("$userId:$apiKey")`).
  - `BrewfatherApiService.testConnection(userId, apiKey)`: Health checks credentials by hitting `GET https://api.brewfather.app/v2/batches?limit=1`.
  - `BrewfatherApiService.fetchBatches(userId, apiKey)`: Fetches batch history.
  - `BrewfatherApiService.fetchRecipes(userId, apiKey)`: Fetches saved recipe catalog.
  - `styleIdFromBrewfatherStyle(style)`: Prioritizes `style['categoryNumber']` (`"18"`) + `style['styleLetter']` (`"A"`) over `style['category']` (`"Pale American Ale"`) so live Brewfather API v2 recipes (such as `"Sample Blonde Ale"`) resolve accurately to BJCP `18A` (`Blonde Ale`) and auto-match in `public.base_styles`.
* **Database Persistence (`lib/backend/supabase/database/tables/users_data.dart`)**:
  - `brewfather_user_id` (`String?`): Stored user identifier.
  - `brewfather_api_key` (`String?`): Stored secret API key.
* **Settings Management (`lib/new_u_i/pages/profile_settings_copy/profile_settings_copy_widget.dart`)**:
  - Three-Tab architecture (`Profile | Brewfather API | BeerSmith`) separating personal profile information, Brewfather Cloud API configuration, and BeerSmith XML file import instructions.
  - Real-time connection testing with inline badge states and SnackBar feedback.
  - Safe disconnection flow with confirmation modal.

---

## 2. Profile Settings: 3-Tab Architecture

The Settings view (`ProfileSettingsCopyWidget`) is divided into three top-level tabs via `TabController(length: 3)`:
1. **Profile (`tab=0`)**: Judge personal information, BJCP ID, rank dropdown, club affiliation, contact information, logout, and account deletion.
2. **Brewfather API (`tab=1`)**: Dedicated solely to Brewfather API v2 credentials, live connection testing, and 2-way sync management (zero BeerSmith clutter).
3. **BeerSmith (`tab=2`)**: Dedicated `.bsmx` / `.xml` file import guide and direct jump to `RequestEvaluationWidget`.

### Brewfather Integration Card Features
* **Live Connection Badge**:
  - **Connected (Green)**: Credentials verified via test API call.
  - **Not Connected (Grey)**: No credentials entered or saved.
* **Obfuscated Input**: Password-masked API key field with interactive eye toggle (`Icons.visibility` / `Icons.visibility_off`).
* **Test Connection Action**:
  - Calls `BrewfatherApiService.testConnection()`.
  - Displays instant visual confirmation via green `✔ Connected` badge and SnackBar toast ("Successfully connected to Brewfather!").
* **Save Action**: Persists `brewfather_user_id` and `brewfather_api_key` to Supabase `users_data`.
* **Disconnect Action**:
  - Displays a modal confirmation dialog: *"Disconnect Brewfather? This will remove your stored API keys from your profile."*
  - Requires explicit confirmation before wiping keys from database and resetting UI state.

---

## 3. Recipe Import Workflow in Request Evaluation

When a user initiates an evaluation via `request_evaluation_widget.dart`:

```mermaid
flowchart TD
    Start["User taps 'Import from Brewfather'"] --> CredCheck{"Credentials Configured?"}
    CredCheck -- No --> Alert["Show Missing Credentials Dialog"]
    Alert -->|Configure| Settings["Navigate to Settings Tab: '1'"]
    Alert -->|Cancel| Dismiss["Stay on Evaluation Form"]
    CredCheck -- Yes --> CreditGate{"Free Allowance or Beer Credit Available?"}
    CreditGate -- No --> Paywall["Present Credit Paywall / Ad Modal"]
    CreditGate -- Yes --> FetchAPI["Fetch Batches & Recipes via Brewfather API"]
    FetchAPI --> Sheet["Open brewfather_import_sheet"]
    Sheet --> UserSelect{"User Action"}
    UserSelect -- Cancel/Close --> CancelToast["Dismiss Sheet Safely"]
    UserSelect -- Select Item --> Apply["Populate Form & Record 1 Credit Use"]
```

### Sheet Ergonomics & Fail-Safes
* **Auto-Default Tab**: If the brewer has 0 brewed batches, the sheet automatically selects the **Recipes** tab to eliminate blank-state confusion.
* **Counter Badges**: Tab labels dynamically render counts (e.g. `Batches (0)`, `Recipes (2)`).
* **Clear Exit Routes**: Both an explicit top Close icon (`Icons.close`) and a full-width bottom Cancel button allow dismissing the sheet without state corruption.

---

## 4. Two-Way Feedback Sync (`sync-brewfather-feedback`)

When a judge completes a sensory evaluation (`status = 'DONE'`) in `FeedbackSummaryEZWidget` or `FeedbackSummaryProWidget`:
1. **Server-Side Cross-User Sync (`supabase/functions/sync-brewfather-feedback/index.ts`)**:
   - `exportBrewfatherCommentIfLinked` (`lib/custom_code/actions/export_brewfather_comment.dart`) invokes the `sync-brewfather-feedback` Supabase Edge Function with `{ evaluation_id, deep_link }`.
   - The Edge Function authenticates the caller (`judge_id` or `brewer_id`), resolves the linked Brewfather Batch ID or Recipe ID (`evaluation` -> `batch` -> `beer`), and loads the **brewer's** `brewfather_user_id` and `brewfather_api_key` server-side so API credentials are never exposed across accounts.
   - If the Edge Function is not yet deployed on an environment, `exportBrewfatherCommentIfLinked` only falls back to local sync when `brewerId == currentUserUid` (self-evaluation), never misusing a peer judge's own Brewfather credentials.
   - **End-to-End ID Persistence, Batch # Capture & Recipe Notes Fallback**:
     - `RequestEvaluationWidget` visibly displays and captures the `Batch #` field (defaulting to `1` and auto-populated with `batchNo` upon importing a Brewfather Batch or BeerSmith recipe), anchoring all feedback for that brew to that exact batch number (`Batch #1`, `Batch #2`, etc.).
     - `SameBeerModalWidget` checks whether the requested `Batch #` already exists for the beer (`existingBatchId` / `existingBatchNumber`) and allows the brewer to either open the existing batch's QR label (`Use Existing Batch #<N> Label`) or start the next batch (`Batch #<N+1>`).
     - `EvaluationNotifier` exposes `effectiveBrewfatherId` (`brewfatherBatchId ?? brewfatherRecipeId`), clears stale Brewfather IDs when a BeerSmith XML file is imported (`setBeerSmithRecipe`) or when `RequestEvaluationWidget` initializes (`clearBrewfatherIds`), and persists `brewfather_batch_id` onto `evaluations` (`EvaluationsTable().insert`) across all creation paths (`oldBeer`, `_createBatchForExistingBeer`, `_createBrandNewBeer`, `StyleSelectorCopyWidget` Free Style, `BeerInforamtionClassicModalWidget` Classic Style, `RequestFeedbackSummaryWidget` Email Invites, and `EvaluationStartBeerWidget` QR scans & deep links).
     - Both `exportBrewfatherCommentIfLinked` and `sync-brewfather-feedback` resolve the Brewfather ID via `eval.brewfather_batch_id` -> sibling `evaluations.brewfather_batch_id`, and `BrewfatherApiService.syncBatchFeedback` enforces duplicate-note idempotency on `tasteNotes` and `notes`.
     - When `syncBatchFeedback` targets a Brewfather Batch (`GET /v2/batches/{id}`) and `PATCH /v2/batches/{id}` returns `"Nothing to update"` (because Brewfather Public API v2 restricts Batch `PATCH` to `status` and `measured*` fields), `syncBatchFeedback` extracts `recipe._id` and `batchNo` from the Batch payload and automatically appends the batch-anchored feedback note to the parent Recipe's `notes` via `PATCH /v2/recipes/{recipeId}` (requiring the `Edit Recipes` API key scope).
   - **Live Full-Cycle & Multi-Judge E2E Tests (`test/live_api/live_brewfather_full_cycle_test.dart`, `integration_test/brewfather_pro_e2e_test.dart`)**:
     - Connects to the live Supabase (`users_data`) + Brewfather REST API v2, imports live Batches/Recipes (`"Sample Blonde Ale"`, `Batch #1`, `styleId = '18A'`, `Blonde Ale`), creates a single Batch #1 EZ Bottle QR Label (`ba44a40e-7c23-43c1-aa68-c46af03365e3`), simulates 3 fellow homebrewers (`Homebrew Mike`, `Cascade Sarah`, `Malty Dave`) scanning the same Batch #1 QR code via `Provide Feedback -> Scan`, completes their 3-step EZ evaluations (`5/5 ★`, `4/5 ★`, `5/5 ★`), and writes all 3 batch-anchored feedback links directly back to Brewfather under `Sample Blonde Ale -> Notes`.
2. **Batch-Anchored Feedback Format & Scale Conversion (`BrewfatherApiService.convertScoreToStars`, `bjcpDescriptorForScore`, & `buildFeedbackMarkdown`)**:
   - **PRO Evaluations (`totalScore` `/50`)**: Maps BJCP tiers (`>=45 -> 5★ World-Class`, `>=38 -> 4★ Excellent`, `>=30 -> 3★ Very Good`, `>=21 -> 2★ Good`, `>=14 -> 1★ Fair`, `<14 -> 1★ Problematic`) and formats:
     `🍺 **Beer Judge Mobile Feedback** from **{Judge}** for **Batch #{N}** — **Summary Score: {totalScore}/50 ({Descriptor})**: [View Official Scoresheet]({url})`
   - **EZ Evaluations (`overallScore` `1–5`)**: Preserves the `1–5` star rating directly and formats:
     `🍺 **Beer Judge Mobile Feedback** from **{Judge}** for **Batch #{N}** — **Summary Rating: {overallScore}/5 ★**: [View Official Scoresheet]({url})`
   - **Anonymous Respect**: Replaces `judgeName` with `Anonymous Judge` whenever `eval_anonymous` or `anonymus` is enabled.
