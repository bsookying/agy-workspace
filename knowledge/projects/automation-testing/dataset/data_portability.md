---
type: "Architecture Specification"
title: "Test Data Portability Architecture"
description: "Strategy and toolchain for packaging, version-controlling, and seeding Dataset A across local, CI, and staging environments."
tags: [data-portability, fixtures, seed, supabase, docker, ci]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:15:00Z"
---

# Test Data Portability Architecture

To ensure any tester (Steve, QA engineers, automated CI pipelines) can replicate our exact test scenarios without mutating live production records or relying on shared credentials, Dataset A is designed around a **portable fixture architecture**.

```mermaid
flowchart TD
    subgraph Extraction
        A["Supabase Production / Dataset A<br/>(Ben + 10 Reviewers)"] -->|Extract & Sanitize| B["fixtures/dataset_a/<br/>JSON & SQL Fixture Bundle"]
    end

    subgraph Version Control
        B -->|Checked into Git| C["testing-setup Repo<br/>(github.com/beerjudgemobile/testing-setup)"]
    end

    subgraph Portability Targets
        C -->|Option 1: Turnkey Reset| D["Remote Staging / Test Project<br/>(scripts/seed_test_data.sh)"]
        C -->|Option 2: 100% Offline| E["Local Supabase CLI Docker<br/>(supabase db reset --seed)"]
        C -->|Option 3: Fast In-Memory| F["Flutter Widget Mock Client<br/>(Direct JSON Ingestion)"]
    end
```

---

## 1. The Fixture Bundle (`testing-setup/fixtures/`)

The core datasets are extracted and sanitized into portable files:
- **`fixtures/dataset_a/beers.json`**: 64 beers including *Czech Trail Boss*, styles, ABV, SRM, and Brewfather IDs.
- **`fixtures/dataset_a/batches.json`**: Associated brewing batches and packaging logs.
- **`fixtures/dataset_a/evaluations.json`**: 132 evaluations, including the 11 *Czech Trail Boss* reviews and Steve Sarkisian's BJCP scoresheets.
- **`fixtures/dataset_a/profiles.json`**: Anonymized user profiles for the 10 distinct reviewing brewers.
- **`fixtures/dataset_a/seed.sql`**: Consolidated PostgreSQL `INSERT` statements with foreign keys resolved.

---

## 2. Portability Targets & Execution Workflows

### Target 1: Dedicated Test / Staging Supabase Tenant
Testers point their environment variables to a dedicated testing project (or test organization):
```bash
./scripts/seed_test_data.sh --target staging --user tester-steve@beerjudgemobile.com
```
*Benefits*: Real PostgreSQL, real Row Level Security (RLS) enforcement, real edge functions. Completely isolated from production data.

### Target 2: 100% Offline Local Supabase (Docker)
Using the official Supabase CLI:
```bash
supabase start
supabase db reset
```
The local PostgreSQL instance automatically mounts `seed.sql`. Testers can develop and run end-to-end integration tests on airplanes or offline without network latency.

### Target 3: Fast In-Memory Flutter Widget Testing
For headless widget tests that run in milliseconds:
- Flutter tests inject `fixtures/dataset_a/*.json` into a mock `SupabaseClient`.
- Tests can assert UI rendering of *Czech Trail Boss* or Steve Sarkisian scoresheets without starting an emulator or network connection.

---

## 3. Data Governance Invariants
1. **Zero Production Mutation**: Automated test suites running against shared staging must clean up after execution or use dedicated test tenant IDs.
2. **Deterministic Timestamps & UUIDs**: All fixtures preserve immutable UUIDs (`4c8fd49b-...` for *Czech Trail Boss*) so test assertions remain invariant across runs.
