# Beer Judge Mobile Knowledge Bundle

Canonical Open Knowledge Format (OKF) documentation bundle for Beer Judge Mobile v1.

## Application & Architecture

* [Mobile Application Domain](./app/index.md) — Frontend architecture, monetization, integrations, and settings
  * [Flutter Application & Backend Overview](./flutter_app.md) — Core Flutter 3.47 architecture, WCAG AA/AAA theme tokens, Supabase RLS/RPC/Edge Functions, Realtime sync, and QA test suites
  * [Tri-Tier Monetization & Beer Credits](./app/monetization.md) — Canonical specification for the 2 EZ + 1 Pro + 2 Import starter allowance, RevenueCat Monthly/Annual Pro plans, AdMob rewarded credits, cloud-synced `user_unlocks`, and 100% unlocked History & batch reviews
  * [Brewfather Cloud Integration & Credential Lifecycle](./app/brewfather_integration.md) — Live recipe/batch import, BJCP `categoryNumber` mapping, and 2-way Brewfather feedback sync (`sync-brewfather-feedback` Edge Function)
  * [Profile Settings & Provider Integrations Architecture](./app/settings.md) — Three-tab settings layout (`Profile | Brewfather API | BeerSmith`) and point-of-use export helpers

## Testing & Operational Playbooks

* [Testing & Operational Playbooks](./playbooks/index.md) — Runbooks, test procedures, and environment guides
  * [End-to-End Core Testing Procedures & Verification Runbook](./playbooks/end_to_end_testing_playbook.md) — Master verification runbook covering the `EZ`/`Pro` × `Classic`/`Free` matrix, live Brewfather recipe → Pro Evaluation, QR scanning, PDF/Email scoresheets, and History
  * [iOS Simulator & Xcode 27 Toolchain Setup](./playbooks/ios_simulator_setup.md) — Environment configuration, CocoaPods dependency resolution, and simulator lifecycle commands

## Release & Backend Handovers

* [Release Notes & Build Handover](../STEVE_RELEASE_NOTES.md) — Active store submission checklist and build notes
* [Supabase Admin Handover](../supabase/STEVE_SUPABASE_HANDOVER.md) — SQL migrations, view refreshes, and Edge Function deployment checklist

## History & Logs

* [Changelog & Session Logs](./log.md) — Reverse-chronological history of architecture, schema, and session updates
