# Beer Judge Mobile Testing Setup Knowledge Base

Canonical Open Knowledge Format (OKF) documentation for the **Beer Judge Mobile** (`beerjudgemobilev1`) QA & test automation repository (`automation-testing` `main`), covering `28` automated test suites (`7` unit, `6` widget, `3` live API, `12` E2E), virtual device runners, RLS security gates, and reference datasets.

## Directory Structure

```text
knowledge/
├── index.md                      # Knowledge Base Root Index (progressive disclosure)
├── log.md                        # Chronological changelog of test architecture, suites & audits
├── architecture/                 # Application architecture & security invariants under test
│   ├── index.md                  # Progressive disclosure index for app architecture
│   ├── scoresheets.md            # Pro-Eval (50-pt rubric) vs EZ-Eval (1-5 star) architecture
│   ├── request_lifecycle.md      # EZ vs Pro feedback request creation, imports & QR sharing
│   └── monetization.md           # 2 EZ + 1 Pro + 2 Import starter allowance, 100% open History, server-authoritative ledger
├── setup/                        # Hardware, emulator, simulator, and MCP environment provisioning
│   ├── index.md                  # Progressive disclosure index for environment setup
│   ├── emulator.md               # Pixel 8/9 AVD specs, Apple Silicon -gpu auto flag, and lifecycle
│   ├── ios_simulator.md          # iPhone 18 Pro (iOS 27.2) specs, Xcode 27, and TCC runners
│   ├── mcp_adb.md                # Android Studio / ADB Model Context Protocol configuration
│   └── lambdatest.md             # Cloud testing on real mobile devices via LambdaTest MCP
├── dataset/                      # Standardized test datasets and BeerSmith/Supabase fixtures
│   ├── index.md                  # Progressive disclosure index for test datasets
│   ├── dataset_a_reference.md    # Canonical Dataset A reference (Czech Trail Boss, 18 evaluations)
│   └── data_portability.md       # Fixture packaging, seeders, and gitignored .qa_secrets.json isolation
└── playbooks/                    # Execution runbooks and QA test procedures
    ├── index.md                  # Progressive disclosure index for playbooks
    ├── smoke_test_runbook.md     # Step-by-step smoke test execution and troubleshooting
    ├── examine_scoresheets_playbook.md # Playbook for validating EZ & Pro scoresheets
    └── create_request_playbook.md      # Playbook for validating EZ & Pro feedback requests
```

## Quick Links

* [Setup Guide](./setup/index.md) — Provisioning `Pixel_8_API_37` (`-gpu auto`), `iPhone 18 Pro`, and ADB MCP
* [Application Architecture](./architecture/index.md) — Scoresheets, request lifecycle, monetization, and server-authoritative `beer_credit_ledger`
  * [Scoresheet Architecture](./architecture/scoresheets.md) — 50-point Pro-Evals and 1–5 star EZ-Evals
  * [Request Lifecycle](./architecture/request_lifecycle.md) — Manual & Brewfather/BeerSmith imported feedback requests
  * [Monetization & Security Architecture](./architecture/monetization.md) — Starter allowances, 100% unlocked History/reviews, and server-authoritative `beer_credit_ledger`
* [Test Datasets & Governance](./dataset/index.md) — Canonical Dataset A and `.qa_secrets.json` secret isolation
* [Testing Playbooks](./playbooks/index.md) — Operational runbooks for smoke, scoresheet, and request verification
* [Changelog](./log.md) — Reverse-chronological history of QA consolidation and test suites

## Onboarding & Operational Guides

* [Steve Running Summary](../docs/mac-user-setup/STEVE_RUNNING_SUMMARY.md) — Newest-first checklist of pending release and backend tasks
* [Smoke Checklist](../SMOKE_CHECKLIST.md) — Manual pre-release smoke checklist
* [QA Automation Master Plan](../BJM_QA_Automation_Master_Plan.md) — End-to-end QA strategy and suite roadmap
* [Session Handover](../HANDOVER.md) — Cross-machine QA handover guide
