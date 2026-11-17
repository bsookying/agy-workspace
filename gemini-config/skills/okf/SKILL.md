---
name: okf
description: >-
  Enforce and manage Google's Open Knowledge Format (OKF v0.2) standard across any project.
  Use this skill whenever organizing, documenting, or auditing project architecture,
  when the user runs or asks for /update to refresh OKF knowledge concepts,
  or when the user runs or asks for /wrapup to audit, log, and document session progress
  so work can be picked up seamlessly next time.
---

# Google Open Knowledge Format (OKF v0.2) Standard & Session Manager

This skill equips the agent to maintain a high-precision, Git-native, agent-navigable knowledge corpus (`knowledge/`) adhering to Google's **Open Knowledge Format (OKF v0.2)** specification, and to handle `/update` and `/wrapup` lifecycle commands.

---

## 1. Core OKF v0.2 Specification Rules

Every project utilizing OKF must organize its knowledge under a root `knowledge/` directory:

```text
knowledge/
├── index.md                 # Bundle Root: Declares okf_version: "0.2" & directory manifest
├── log.md                   # Chronological log of architecture, schema, & session changes
├── app/                     # Frontend client concepts (state, routing, UI, SDKs)
│   ├── index.md             # Subdirectory progressive disclosure index
│   └── *.md                 # Concept documents
├── backend/                 # Backend, database, and API concepts
│   ├── index.md             # Subdirectory progressive disclosure index
│   └── *.md                 # Concept documents
└── playbooks/               # Runbooks, testing, and deployment procedures
    ├── index.md
    └── *.md
```

### 1.1 Mandatory Frontmatter Schema
Every concept document (`.md`) must begin with valid YAML frontmatter containing at minimum the `type` field:

```yaml
---
type: Architecture Component        # REQUIRED: Category/kind of concept (e.g., Flutter Screen, Database Table, API Contract, Playbook)
title: User Authentication Flow     # RECOMMENDED: Human-readable display name (falls back to filename if omitted)
description: Manages OAuth and session state with Supabase and Flutter AppState. # RECOMMENDED: Exactly ONE concise sentence
resource: lib/auth/auth_util.dart   # OPTIONAL: Relative path or URI to the underlying asset
tags: [auth, supabase, state]       # OPTIONAL: Multi-dimensional categorization tags
status: stable                      # OPTIONAL: draft | stable | deprecated
stale_after: 2027-01-01T00:00:00Z   # OPTIONAL: Absolute ISO 8601 timestamp after which concept is stale
generated:                          # OPTIONAL: Provenance tracking
  by: gemini-cli/v1.0               # Actor: <producer>/<version>, human:<id>, or process:<id>
  at: 2026-10-11T00:00:00Z          # ISO 8601 timestamp of last substantive edit
verified:                           # OPTIONAL: Trust attestation events
  - by: human:lead-engineer         # Actor who verified accuracy against reality
    at: 2026-10-11T02:00:00Z
sources:                            # OPTIONAL: Upstream sources or documentation
  - id: supabase-auth-docs
    resource: https://supabase.com/docs/guides/auth
    title: Supabase Auth Guide
---
```

### 1.2 Progressive Disclosure (`index.md`)
* The root `knowledge/index.md` is the **only** file permitted to declare `okf_version: "0.2"` in frontmatter.
* Subdirectory `index.md` files must enumerate every document in their directory using standard Markdown links and the document's one-sentence `description`:
  ```markdown
  # Backend Services

  * [Database Schema](/backend/database.md): PostgreSQL tables, foreign keys, and RLS policies.
  * [Edge Functions](/backend/edge_functions.md): Serverless functions for PDF generation and webhook processing.
  ```
* Agents and humans use these indexes to quickly discover relevant concepts without loading every file into context.

### 1.3 Chronological History (`log.md`)
* Reverse-chronological entries under date headings (`## YYYY-MM-DD`).
* Every entry records key architectural additions, bug fixes, schema changes, and session summaries.

---

## 2. Command Workflow: `/update`

When the user asks to **update documentation** or runs `/update`:

1. **Inspect Recent Changes**:
   - Check `git status`, `git diff`, and recent commits (`git log -n 5 --oneline`).
   - Identify new files, modified APIs, changed database schemas, or altered UI flows.
2. **Synchronize Concept Documents**:
   - Create new concept `.md` files in the appropriate `knowledge/` subdirectory for new systems or components.
   - Update existing concept files if underlying behavior or schemas changed.
   - Maintain the required YAML frontmatter (`type`, `title`, single-sentence `description`, `generated.by`, `generated.at`).
3. **Refresh Indexes**:
   - Update the relevant subdirectory `index.md` and the root `knowledge/index.md` so all new/modified concepts are listed with their descriptions.
4. **Append to `log.md`**:
   - Add a date entry recording what was updated and why.
5. **Report to User**:
   - Provide a concise summary of the updated documentation.

---

## 3. Command Workflow: `/wrapup`

When the user is ending a coding session or runs `/wrapup`:

1. **Verify Codebase Health**:
   - Check `git status` for uncommitted or untracked files.
   - Run linter/analyzer or a test build (e.g. `flutter analyze` or unit tests) to verify the tree is in a healthy, compiling state.
   - If there are broken builds or open errors, explicitly document them as known blockers.
2. **Audit & Sync OKF Knowledge**:
   - Ensure every new feature, architectural decision, or dependency added during this session is accurately reflected in `knowledge/`.
   - Update `knowledge/index.md` if new concepts were added.
3. **Write Handover Entry in `knowledge/log.md`**:
   - Add a section under today's date:
     ```markdown
     ## YYYY-MM-DD - Session Wrap-up
     * **Accomplished**: Summary of completed features, fixes, and milestones.
     * **Current State**: Working/compiling status, active branch, and test results.
     * **Next Steps**: Exact 2-3 action items ready to be picked up next session.
     ```
4. **Git Check**:
   - If there are uncommitted changes, advise the user or offer to commit them with a clean commit message.
5. **Present Handover Summary**:
   - Give the user a crisp, executive summary:
     - What was achieved.
     - Confirmation that documentation & `log.md` are up to date.
     - The exact command or starting point to resume next time.
