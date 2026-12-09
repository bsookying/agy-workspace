# Application Architecture for Testing

This section documents the underlying business logic, routing, state models, and database contracts for the primary test sequences of Beer Judge Mobile.

* [Scoresheet Architecture & Sensory Models](./scoresheets.md) — Technical breakdown of Pro-Eval (50-point BJCP rubric across 5 tabs, rank tiers, faults) vs EZ-Eval (1–5 star rating, tasting notes, PDF generation)
* [Feedback Request Lifecycle](./request_lifecycle.md) — End-to-end flow of creating new feedback requests, EZ vs Pro selection, paywall credit verification, database insertion, and dynamic link generation
* [Tri-Tier Monetization & Community Economy](./monetization.md) — Canonical specification for the 2 EZ + 1 Pro + 2 Import lifetime starter allowance, 100% unlocked History & batch reviews, unified `$0.99` Beer Credits, server-authoritative `beer_credit_ledger`, and Pro subscription
