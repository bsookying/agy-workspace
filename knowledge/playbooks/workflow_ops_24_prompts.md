---
type: Playbook
title: "Workflow Ops 24-Prompt Lifecycle Playbook"
description: "Portable 6-stage, 24-prompt operating playbook for mapping workflows, removing friction, documenting systems, planning safe automation, hardening guardrails, and measuring continuous improvement across any project."
tags: [playbook, workflow-ops, prompts, sop, automation, guardrails, metrics, portable]
status: stable
timestamp: 2026-12-01T06:35:00-08:00
---

# Workflow Ops 24-Prompt Lifecycle Playbook

A universal, tool-agnostic 6-stage prompt system for turning messy manual processes into reliable, measurable workflows—without requiring third-party plugins, external skills, or project-specific scripts.

> **Golden Rule**: Start at the stage that matches today's bottleneck using **Pick Your Stage** below, or run the full lifecycle from Stage 1 to Stage 6 when building a critical workflow from scratch. Always replace `[ALL_CAPS_PLACEHOLDERS]` with real files, logs, or observed steps—never ask an AI to guess steps it has not read.

---

## Pick Your Stage

| Symptom or Situation You Are Facing | Start Here | Prompts to Run | What You Walk Away With |
| :--- | :--- | :--- | :--- |
| **"Steps live in someone's head, or nobody knows who owns what."** | **Stage 1: Map the Work** | `1` → `2` → `3` → `4` | Step inventory, handoff boundaries, dependency & secret map, time/cost baseline |
| **"Work stalls on waiting, manual tweaks, silent bugs, or redone work."** | **Stage 2: Spot the Friction** | `5` → `6` → `7` → `8` | Ranked bottleneck audit, silent-failure register, rework-loop map, policy drift table |
| **"Teammates or agents keep breaking rules or asking what comes next."** | **Stage 3: Document the System** | `9` → `10` → `11` → `12` | Plain-English SOP, binary Go/No-Go checklist, handoff packet, triage decision tree |
| **"We want to automate parts of this without breaking live delivery."** | **Stage 4: Plan Automation** | `13` → `14` → `15` → `16` | Human/Script/AI split, ROI backlog, script contract spec, shadow-run cutover plan |
| **"One tool hiccup wastes an hour or risks a bad public release."** | **Stage 5: Test & Protect** | `17` → `18` → `19` → `20` | Failure fallback matrix, edge-case test suite, human-review gates, rollback runbook |
| **"The process used to work, now it is drifting or taking longer."** | **Stage 6: Measure & Maintain** | `21` → `22` → `23` → `24` | Turnaround & rework scorecard, post-run log template, drift audit, review cadence |

### 3 Pre-Built Run Modes

* **Full Lifecycle (New or Critical Pipeline)**: Run `1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 10 → 17 → 19 → 21`.
* **45-Minute Friction Triage (Existing Messy Workflow)**: Run `1 → 5 → 6 → 10 → 17`.
* **Pre-Launch Hardening (Before Public or Production Rollout)**: Run `3 → 8 → 10 → 18 → 19 → 20`.

### How to Use These Prompts

1. **Ground every prompt in reality**: Paste real scripts, runbooks, or logs into the `[PLACEHOLDERS]` and require exact file/line citations for factual claims.
2. **Pass outputs forward**: Feed Stage 1's map into Stage 2's friction audit, and feed Stage 2's fixes into Stage 3's Standard Operating Procedure (SOP—a step-by-step runbook anyone can follow cold).
3. **Protect irreversible actions**: Publishing, deleting data, spending money, or mutating live state must always keep a Human-in-the-Loop (HITL—explicit human inspection and sign-off) gate from Stage 5.

---

## Stage 1: Map the Work (Prompts 1–4)

### Prompt 1: End-to-End Workflow Inventory & Trigger Map

* **When to use**: Starting from scratch or untangling a process spread across scripts, docs, chats, and manual steps.
* **Inputs**: `[WORKFLOW_NAME]`, `[TRIGGER_EVENT]`, `[DONE_CRITERIA]`, `[KNOWN_SCRIPTS_DOCS_OR_TOOLS]`
```text
Map the end-to-end workflow for [WORKFLOW_NAME].

Context:
- Trigger event (how a run starts): [TRIGGER_EVENT]
- Done criteria (when a run is truly finished): [DONE_CRITERIA]
- Grounding sources (read these before answering; cite exact paths/lines): [KNOWN_SCRIPTS_DOCS_OR_TOOLS]

Produce:
1. Scope Boundary: Explicitly state what is IN scope and OUT of scope.
2. Step-by-Step Inventory Table with columns:
   Step # | Phase | Action | Actor (Human / Deterministic Script / AI) | Tool or Exact Command | Input Artifact | Output Artifact | Exit Check
3. Undocumented Gaps: List any step where an actor, command, or output path could not be verified from the provided sources (mark `[UNVERIFIED]`; never guess).
```
* **Output**: Complete scope boundary, verified step table, and explicit `[UNVERIFIED]` gap list.

### Prompt 2: Actor, Ownership & Handoff Boundary Matrix

* **When to use**: Work stalls between people, scripts, devices, or AI agents because ownership or output formats across handoffs are unclear.
* **Inputs**: `[WORKFLOW_NAME]`, `[WORKFLOW_INVENTORY_OR_STEPS]`, `[ROLES_AND_TOOLS]`
```text
Audit every handoff boundary in [WORKFLOW_NAME].

Inputs:
- Workflow steps: [WORKFLOW_INVENTORY_OR_STEPS]
- Participating roles, tools, or agents: [ROLES_AND_TOOLS]

Produce:
1. Handoff Contract Table:
   Handoff ID | From Actor | To Actor | Artifact / Payload Passed | Exact Path or Format | Readiness Check (Before Handing Off) | Single Owner
2. Ambiguous Boundaries: Highlight any handoff with split ownership, implicit formatting assumptions, or missing readiness checks.
3. Minimum Viable Fix: Recommend the smallest change (naming rule, check, or single owner) for each ambiguous boundary.
```
* **Output**: Single-owner handoff table and targeted fixes for ambiguous boundaries.

### Prompt 3: Environment, Secrets & Dependency Surface Map

* **When to use**: A workflow runs on one machine or session but breaks on another due to OS paths, missing tools, runtime versions, or expired tokens.
* **Inputs**: `[WORKFLOW_NAME]`, `[SCRIPTS_OR_COMMANDS]`, `[TARGET_OS_ENVIRONMENTS]`
```text
Map every runtime dependency, OS assumption, external tool, and credential required by [WORKFLOW_NAME].

Inputs:
- Scripts, configs, or runbooks: [SCRIPTS_OR_COMMANDS]
- Target OS / environments (e.g., Windows, macOS, Linux, CI): [TARGET_OS_ENVIRONMENTS]

Produce:
1. Dependency & Secrets Inventory Table:
   Item | Category (Binary / Package / External Script / Secret or Token / OS Path) | Where Used (File:Line or Step) | OS or Path Assumption | Failure Mode if Missing/Expired | Safe Storage / Portability Rule
2. Security & Operational Safety Flags: Call out any credential stored near code, hardcoded local path, or unmasked private data surface.
3. Clean-Machine Pre-Check: A 5-item verification command list to test readiness on a fresh host.
```
* **Output**: Full dependency/secrets inventory, safety flags, and a 5-item fresh-host check.

### Prompt 4: Time, Effort & Cost Baseline Snapshot

* **When to use**: Before optimizing or automating, capture an honest baseline of active human effort, idle wait time, and compute/API cost per run.
* **Inputs**: `[WORKFLOW_NAME]`, `[WORKFLOW_INVENTORY]`, `[SAMPLE_RUN_LOGS_OR_ESTIMATES]`
```text
Build a quantitative time, effort, and cost baseline for [WORKFLOW_NAME].

Inputs:
- Workflow inventory: [WORKFLOW_INVENTORY]
- Observed timings, logs, or conservative estimates (label estimates `[EST]`): [SAMPLE_RUN_LOGS_OR_ESTIMATES]

Produce:
1. Baseline Table:
   Stage / Step | Active Human Touch Time | Compute / Script Runtime | Idle Wait Time | Direct Cost ($ / API Quota) | Frequency
2. Summary Rollup: Total Active Touch Time, Total End-to-End Cycle Time, and Cost per Run.
3. Top 3 Leverage Drivers: Rank the 3 steps consuming the highest share of human time or wall-clock delay, with exact numbers.
```
* **Output**: Baseline timing/cost table and ranked top-3 delay drivers.

---

## Stage 2: Spot the Friction (Prompts 5–8)

### Prompt 5: Bottleneck, Wait-Time & Context-Switch Audit

* **When to use**: End-to-end delivery feels slow or exhausting even though each individual step looks simple.
* **Inputs**: `[WORKFLOW_NAME]`, `[WORKFLOW_INVENTORY_AND_BASELINE]`, `[PAIN_POINTS_OR_LOGS]`
```text
Diagnose the biggest bottlenecks, wait states, and context switches in [WORKFLOW_NAME].

Inputs:
- Workflow inventory & baseline: [WORKFLOW_INVENTORY_AND_BASELINE]
- Observed pain points, delays, or logs: [PAIN_POINTS_OR_LOGS]

Produce:
1. Ranked Friction Table (highest cycle-time impact first):
   Rank | Step / Handoff | Friction Type (Queue/Wait / Manual Calibration / Context Switch / Sequential Lock / Tool Limit) | Verified Evidence (File:Line or Observation) | Estimated Delay Added
2. Root-Cause Grouping: Group symptoms that share a single upstream cause so we fix causes, not symptoms.
3. Top 3 Non-Invasive Fixes: Concrete process or command improvements that cut friction immediately without rewriting core code.
```
* **Output**: Ranked bottleneck audit, grouped root causes, and 3 immediate zero-code fixes.

### Prompt 6: Silent Failure & Error-Swallowing Forensic Scan

* **When to use**: Outputs look "successful" on the surface but quietly contain fallback defaults, clipped specs, wrong timings, or partial artifacts.
* **Inputs**: `[WORKFLOW_NAME]`, `[SCRIPTS_OR_PROCESS_DOCS]`, `[RECENT_DEFECTS]`
```text
Perform a forensic scan for silent failures, swallowed exceptions, and unsafe fallback defaults in [WORKFLOW_NAME].

Inputs:
- Scripts, configs, or SOPs to inspect: [SCRIPTS_OR_PROCESS_DOCS]
- Known recent defects or surprises: [RECENT_DEFECTS]

Produce:
1. Silent Failure Register:
   ID | Trigger Condition | Exact Location (File:Line or Step) | Silent Default / Swallowed Error Behavior | Downstream Blast Radius | Fast Detection Signal
2. "False Green" Risks: Identify any check or command that exits `0` or reports success even when quality or completeness failed.
3. Immediate Guard Checks: Short, read-only post-step checks to catch each silent failure before the next stage begins.
```
* **Output**: Silent failure register, false-green risk list, and read-only post-step guard checks.

### Prompt 7: Rework Loop & Ping-Pong Waste Diagnosis

* **When to use**: Operators keep re-running earlier steps because formatting, sizing, or policy mistakes are discovered too late (driving up rework rate—the share of runs requiring repeat passes).
* **Inputs**: `[WORKFLOW_NAME]`, `[REWORK_EXAMPLES]`, `[REVIEW_STEPS]`
```text
Map and eliminate late-stage rework loops in [WORKFLOW_NAME].

Inputs:
- Examples of repeated work or re-runs: [REWORK_EXAMPLES]
- Current review or QA steps: [REVIEW_STEPS]

Produce:
1. Rework Loop Table:
   Loop ID | Symptom Caught Late (Stage) | Root Mistake Introduced Earlier (Stage) | Avg Rework Cost (Time / Re-renders / Quota) | Why Current Gate Missed It
2. Shift-Left Interventions: For each loop, define the exact upstream validation check that catches the defect at creation time.
3. Pass-Separation Check: Identify where a fast/cheap draft pass should be separated from an expensive final pass.
```
* **Output**: Rework-loop table, shift-left validation checks, and draft-vs-final pass split.

### Prompt 8: Policy, Platform & Portability Drift Audit

* **When to use**: Brand rules, security/compliance policies, platform limits, or cross-OS setups have evolved faster than existing scripts or templates.
* **Inputs**: `[WORKFLOW_NAME]`, `[CURRENT_POLICIES_OR_CONSTRAINTS]`, `[CURRENT_SCRIPTS_OR_TEMPLATES]`
```text
Audit alignment between current policies/platform rules and actual tooling/templates in [WORKFLOW_NAME].

Inputs:
- Authoritative policies, brand rules, or compliance gates: [CURRENT_POLICIES_OR_CONSTRAINTS]
- Actual scripts, templates, and checklists in use: [CURRENT_SCRIPTS_OR_TEMPLATES]

Produce:
1. Policy-vs-Reality Gap Table:
   Policy / Platform Rule | What Current Tooling/Docs Actually Do (Cite File:Line) | Severity (Blocker / High / Medium) | Immediate Process Workaround (No Code Edits) | Long-Term Tooling Fix
2. Forward-Only vs. Backfill Rule: Specify whether new rules apply only to new runs or require updating in-flight/legacy artifacts.
```
* **Output**: Policy-vs-reality gap matrix with immediate workarounds and forward-only scope rules.

---

## Stage 3: Document the System (Prompts 9–12)

### Prompt 9: Standard Operating Procedure (SOP) Generator

* **When to use**: Turning tribal knowledge, scattered notes, and verified commands into one clean runbook any human or agent can execute cold.
* **Inputs**: `[WORKFLOW_NAME]`, `[VERIFIED_STEPS_AND_COMMANDS]`, `[KNOWN_GAPS_OR_WORKAROUNDS]`, `[DOC_STANDARD]`
```text
Write a hardened, copy-paste-ready Standard Operating Procedure (SOP) for [WORKFLOW_NAME].

Inputs:
- Verified stages, paths, and exact commands: [VERIFIED_STEPS_AND_COMMANDS]
- Known gaps & approved manual workarounds: [KNOWN_GAPS_OR_WORKAROUNDS]
- Documentation standard (e.g., OKF v0.2 YAML frontmatter, plain English): [DOC_STANDARD]

Output Structure:
1. Metadata Header (following [DOC_STANDARD]).
2. Purpose, Scope & Non-Goals (2–3 crisp bullets).
3. Pre-Flight Prerequisites (tools, auth tokens, clean paths — exact verification commands).
4. Stage-by-Stage Execution (numbered steps with exact commands, expected outputs, and approved manual fallbacks).
5. Definition of Done (verifiable final artifacts and state).
Constraint: Every command, path, and flag must come strictly from [VERIFIED_STEPS_AND_COMMANDS]; never invent flags.
```
* **Output**: Self-contained, verified SOP document ready to save and execute.

### Prompt 10: Pre-Flight & Pre-Release Gate Checklist Builder

* **When to use**: Preventing avoidable defects, secret leaks, or broken specs from crossing a major stage boundary before rendering, deploying, or publishing.
* **Inputs**: `[WORKFLOW_NAME]`, `[SILENT_FAILURES_AND_POLICY_RULES]`, `[TARGET_GATE_MOMENT]`
```text
Build a binary Go/No-Go gate checklist for [WORKFLOW_NAME] at [TARGET_GATE_MOMENT].

Inputs:
- Known silent failures, spec thresholds, and policy rules: [SILENT_FAILURES_AND_POLICY_RULES]

Produce:
1. Categorized `[ ]` Checklist grouped into:
   - Environment & Inputs
   - Spec & Quality Thresholds (exact numbers, no vague adjectives)
   - Security, Privacy & Policy Compliance
   - Release / Publish Staging Check
2. Each checklist item must be binary (pass/fail observable in <30 seconds) and specify what to do if it fails (`STOP -> Fix X` or `Fallback Y`).
3. Gate Sign-Off Block (Run ID, Date, Operator, Exceptions Approved).
```
* **Output**: Binary Go/No-Go checklist with explicit failure actions and sign-off block.

### Prompt 11: Standardized Handoff Packet & Artifact Contract

* **When to use**: Eliminating back-and-forth clarifications when passing work between stages, machines, humans, or agents.
* **Inputs**: `[SENDER_STAGE]`, `[RECEIVER_STAGE]`, `[REQUIRED_ARTIFACTS]`, `[COMMON_MISSING_CONTEXT]`
```text
Design a standardized Handoff Packet between [SENDER_STAGE] and [RECEIVER_STAGE].

Inputs:
- Required output artifacts & paths: [REQUIRED_ARTIFACTS]
- Context that frequently gets forgotten: [COMMON_MISSING_CONTEXT]

Produce:
1. Copy-Pasteable Markdown Handoff Template containing:
   - Run / Item ID & Timestamp
   - Verified Artifact Paths (exact relative/project paths)
   - Gate Checks Completed (Pass/Fail summary)
   - Known Caveats / Manual Overrides Applied
   - Explicit Next Action for [RECEIVER_STAGE]
2. Rejection Rule: 3 concise conditions under which [RECEIVER_STAGE] must reject the handoff back to [SENDER_STAGE].
```
* **Output**: Reusable handoff packet template and 3 objective rejection rules.

### Prompt 12: Exception & Triage Decision Tree

* **When to use**: Operators improvise inconsistently when a tool crashes mid-run, an API rate-limits, or a post-run metric misses target.
* **Inputs**: `[WORKFLOW_NAME]`, `[TOP_FAILURE_SCENARIOS_OR_KPI_THRESHOLDS]`
```text
Create a deterministic Exception & Triage Decision Tree for [WORKFLOW_NAME].

Inputs:
- Top failure modes, error codes, or missed KPI thresholds: [TOP_FAILURE_SCENARIOS_OR_KPI_THRESHOLDS]

Produce:
1. Triage Decision Table:
   Signal / Symptom | Severity (P0 Stop / P1 Degrade / P2 Log) | Immediate Action (`IF -> THEN`) | Safe Fallback Path | Escalation / Abort Trigger
2. Fast-Lookup Rules: Keep every action concrete (exact command, manual substitute, or stop condition) so an operator under time pressure never has to guess.
```
* **Output**: Severity-tiered `IF -> THEN` triage table with safe fallbacks.

---

## Stage 4: Plan Automation (Prompts 13–16)

### Prompt 13: Human vs. Deterministic Script vs. AI Split Matrix

* **When to use**: Deciding what should be coded into deterministic scripts, assisted by AI, or kept strictly human-owned for voice, judgment, or safety.
* **Inputs**: `[WORKFLOW_NAME]`, `[STEP_INVENTORY]`, `[POLICY_OR_CREATIVE_CONSTRAINTS]`
```text
Classify every step in [WORKFLOW_NAME] across Human-Only, Deterministic Script, AI-Assisted, and Hybrid execution.

Inputs:
- Step inventory: [STEP_INVENTORY]
- Policy, brand, security, or quality constraints: [POLICY_OR_CREATIVE_CONSTRAINTS]

Produce:
1. Execution Mode Matrix:
   Step | Current Mode | Recommended Mode (Human-Only / Deterministic Script / AI-Assisted / Hybrid) | Rationale | Risk if Over-Automated | Required Guardrail
2. Non-Negotiable Human Boundaries: Explicitly list steps that MUST remain human-executed or human-approved and why.
```
* **Output**: Execution mode matrix and explicit non-negotiable human boundaries.

### Prompt 14: High-ROI Automation Backlog & Sequencing Plan

* **When to use**: Prioritizing candidate scripts or tool upgrades without stalling active runs or creating brittle dependencies.
* **Inputs**: `[WORKFLOW_NAME]`, `[FRICTION_AND_BASELINE_DATA]`, `[CONSTRAINTS_OR_READONLY_RULES]`
```text
Build a prioritized, non-breaking automation backlog for [WORKFLOW_NAME].

Inputs:
- Friction audit & time/cost baseline: [FRICTION_AND_BASELINE_DATA]
- Technical, budget, or read-only constraints: [CONSTRAINTS_OR_READONLY_RULES]

Produce:
1. Prioritized Backlog Table:
   Priority (P1/P2/P3) | Candidate Improvement | Friction Addressed | Est. Time Saved/Run | Build Effort (S/M/L) | Coupling Risk | Immediate Zero-Code Workaround
2. Sequenced Rollout (Wave 1 Quick Wins -> Wave 2 Core Script Upgrades -> Wave 3 Optional Polish), ensuring live delivery never stalls waiting on Wave 2/3 code.
```
* **Output**: Prioritized automation backlog paired with immediate zero-code workarounds.

### Prompt 15: Script/Tool Interface & Contract Spec

* **When to use**: Before writing or changing a script, command, or integration, lock its exact inputs, outputs, flags, and non-destructive safeguards.
* **Inputs**: `[PROPOSED_AUTOMATION_NAME]`, `[EXISTING_TOOL_OR_SCRIPT]`, `[REQUIRED_INPUTS_OUTPUTS]`, `[COMPATIBILITY_RULES]`
```text
Write an implementation-ready interface specification for [PROPOSED_AUTOMATION_NAME] (no code edits yet).

Inputs:
- Existing script/tool context: [EXISTING_TOOL_OR_SCRIPT]
- Required inputs, outputs, and behavior: [REQUIRED_INPUTS_OUTPUTS]
- Backward compatibility & cross-OS rules: [COMPATIBILITY_RULES]

Produce:
1. Exact CLI / Function Signature (flags, defaults, types).
2. Input Validation & Pre-Flight Checks (fail-fast errors before slow work starts).
3. Output Contract (deterministic paths, filenames, exit codes).
4. Idempotency & Overwrite Guard (what happens if re-run mid-failure; never silently overwrite verified human assets).
5. Acceptance Test Cases (minimum 4 concrete pass/fail scenarios).
```
* **Output**: Zero-guesswork interface spec with overwrite guards and 4+ test cases.

### Prompt 16: Safe Migration & Shadow-Run Cutover Plan

* **When to use**: Rolling out a new script, flag, or workflow structure alongside active work without risking downtime or broken in-flight items.
* **Inputs**: `[OLD_WORKFLOW]`, `[NEW_WORKFLOW_OR_TOOL]`, `[ACTIVE_IN_FLIGHT_ITEMS]`
```text
Design a zero-downtime migration and shadow-run cutover plan from [OLD_WORKFLOW] to [NEW_WORKFLOW_OR_TOOL].

Inputs:
- Active in-flight items or legacy artifacts: [ACTIVE_IN_FLIGHT_ITEMS]

Produce:
1. 4-Phase Cutover Plan:
   - Phase A: Shadow / Parallel Run (compare outputs without touching live targets)
   - Phase B: Single-Item Canary (exact pass criteria)
   - Phase C: Forward-Only Default Switch (how in-flight items finish safely)
   - Phase D: Old Path Deprecation & Cleanup Trigger
2. Instant Revert Rule: Exact condition and 1-minute steps to revert to [OLD_WORKFLOW] if the Canary fails.
```
* **Output**: 4-phase shadow-to-canary cutover plan and 1-minute revert procedure.

---

## Stage 5: Test & Protect (Prompts 17–20)

### Prompt 17: Failure Mode & Fallback Playbook

* **When to use**: Ensuring an expired token, API outage, missing asset, OS quirk, or mid-run crash never halts delivery or forces a restart from zero.
* **Inputs**: `[WORKFLOW_NAME]`, `[CRITICAL_STEPS_AND_DEPENDENCIES]`, `[HARD_CONSTRAINTS]`
```text
Build a Failure Mode and Fallback Playbook for [WORKFLOW_NAME].

Inputs:
- Critical steps, external APIs, and local tools: [CRITICAL_STEPS_AND_DEPENDENCIES]
- Hard constraints (e.g., locked scripts, $0 budget, offline tolerance): [HARD_CONSTRAINTS]

Produce:
1. Failure & Fallback Matrix:
   Step | Failure Mode | Root Cause | Detection Signal | Immediate Safe Fallback (Step-by-Step) | Work Preservation Rule (Prevent Re-work) | Max Recovery Time
2. Single-Point-of-Failure Summary: Highlight any dependency that lacks an automated or manual fallback today and propose one.
```
* **Output**: Failure fallback matrix, work-preservation rules, and single-point-of-failure fixes.

### Prompt 18: Edge-Case & Adversarial Input Test Matrix

* **When to use**: Stress-testing a pipeline or script against missing files, expired auth, oversized media, placeholder leaks, and cross-OS quirks.
* **Inputs**: `[WORKFLOW_NAME_OR_SCRIPT]`, `[INPUT_TYPES_AND_LIMITS]`, `[TARGET_PLATFORMS]`
```text
Generate a practical Edge-Case and Boundary Test Matrix for [WORKFLOW_NAME_OR_SCRIPT].

Inputs:
- Input formats, size/length limits, and placeholders: [INPUT_TYPES_AND_LIMITS]
- Target platforms / OSes: [TARGET_PLATFORMS]

Produce:
1. Test Matrix covering at least 8 concrete edge cases (missing file, expired auth, network drop, oversized media/payload, placeholder string leak, cross-OS path/font difference, spaces/unicode in filenames, zero-byte/empty input):
   Test ID | Scenario & Exact Input | Expected Safe Behavior | How to Verify (Command or Inspection) | Current Status (Protected / Exposed)
2. Top 3 Exposed Gaps: Prioritize the 3 unprotected edge cases posing the highest risk of silent corruption or wasted time.
```
* **Output**: 8+ scenario boundary test matrix and prioritized top-3 exposed gaps.

### Prompt 19: Human-in-the-Loop (HITL) Approval Gate Design

* **When to use**: Protecting irreversible, public-facing, financial, security-sensitive, or brand-regulated actions with genuine human sign-off.
* **Inputs**: `[WORKFLOW_NAME]`, `[IRREVERSIBLE_OR_HIGH_RISK_ACTIONS]`, `[COMPLIANCE_OR_BRAND_POLICIES]`
```text
Design explicit Human-in-the-Loop (HITL) approval gates for [WORKFLOW_NAME].

Inputs:
- Irreversible, public, financial, or security-sensitive actions: [IRREVERSIBLE_OR_HIGH_RISK_ACTIONS]
- Brand, legal, or platform compliance policies: [COMPLIANCE_OR_BRAND_POLICIES]

Produce:
1. HITL Gate Architecture Table:
   Gate ID | Trigger Point | What Prep/Automation Prepares (Staged Only) | Exact Artifact(s) Human Inspects | Approval Mechanism (Flag / Staging State / Explicit Sign-off) | Hard Block Behavior if Unapproved
2. Anti-Rubber-Stamp Rules: Ensure each gate surfaces concrete proof (staged preview, diff, audio/visual check, policy checklist) rather than a blind confirmation prompt.
```
* **Output**: HITL gate table and anti-rubber-stamp verification rules.

### Prompt 20: Guardrails, Secret Hygiene & Rollback Runbook

* **When to use**: Preventing accidental credential or private-data exposure, destructive overwrites, or botched public releases—with a tested 5-minute undo path.
* **Inputs**: `[WORKFLOW_NAME]`, `[SECRETS_AND_MUTABLE_TARGETS]`, `[STAGING_AND_PUBLISH_TARGETS]`
```text
Create a Guardrails, Secret Hygiene, and Rollback Runbook for [WORKFLOW_NAME].

Inputs:
- Secrets, private data surfaces, and mutable files/state: [SECRETS_AND_MUTABLE_TARGETS]
- Staging and live publish/deploy targets: [STAGING_AND_PUBLISH_TARGETS]

Produce:
1. Secret & Privacy Guardrails: Pre-execution and pre-publish checks (tokens stored outside code, screen/log masking, placeholder scan).
2. Staging Isolation Rule: Mandatory non-public staging state (e.g., `unlisted`, feature flag, local preview) before live exposure.
3. 5-Minute Rollback Runbook: Step-by-step recovery actions for (a) bad local state/overwrite, (b) broken live release, and (c) suspected secret leak.
```
* **Output**: Secret/privacy guardrails, staging isolation rule, and 5-minute rollback runbook.

---

## Stage 6: Measure & Maintain (Prompts 21–24)

### Prompt 21: Turnaround, Rework & Quality KPI Scorecard

* **When to use**: Tracking whether the workflow is actually getting faster, cleaner, and more reliable using 5–6 actionable numbers.
* **Inputs**: `[WORKFLOW_NAME]`, `[STAGES]`, `[TARGET_OUTCOME_OR_SLA]`
```text
Define a lean Turnaround, Rework, and Quality KPI Scorecard for [WORKFLOW_NAME].

Inputs:
- Workflow stages: [STAGES]
- Target delivery timeline & quality goals: [TARGET_OUTCOME_OR_SLA]

Produce:
1. KPI Scorecard Table (5–6 metrics max):
   Metric | Category (Turnaround / Rework / Reliability / Outcome) | Exact Formula | Where Measured | Green / Yellow / Red Threshold | Triggered Action on Red
2. Low-Overhead Instrumentation: Specify how to capture these metrics in <2 minutes per run without heavy tooling.
```
* **Output**: 5–6 metric KPI scorecard with Green/Yellow/Red thresholds and <2-minute logging rule.

### Prompt 22: Post-Run Retrospective & Rework Logger

* **When to use**: Immediately after finishing a run, release, or deliverable to log actual cycle time, friction, and 1 concrete fix while details are fresh.
* **Inputs**: `[WORKFLOW_NAME]`, `[RUN_ID_OR_ITEM]`, `[TIMESTAMPS_AND_ISSUES_OBSERVED]`
```text
Generate a 3-minute Post-Run Retrospective entry for [WORKFLOW_NAME] run `[RUN_ID_OR_ITEM]`.

Inputs:
- Observed timestamps, rework events, fallbacks used, and issues: [TIMESTAMPS_AND_ISSUES_OBSERVED]

Produce a compact Markdown log entry:
- Run ID, Date, Operator, Final Status
- Stage Cycle Times (Planned vs Actual)
- Rework Events (Where caught, root cause, minutes lost)
- Fallbacks or Overrides Triggered
- 1 Actionable Fix for Next Run (Owner + Target File/Step)
```
* **Output**: Ready-to-append Markdown post-run log entry with 1 concrete improvement action.

### Prompt 23: Workflow Drift, Staleness & SLA Audit

* **When to use**: Monthly—or whenever a previously reliable workflow starts breaking due to OS updates, expired auth, renamed paths, or skipped gates.
* **Inputs**: `[WORKFLOW_NAME]`, `[SOP_OR_CHECKLIST_PATH]`, `[RECENT_RUN_LOGS_OR_CHANGES]`
```text
Run a Workflow Drift, Staleness, and Service-Level Audit on [WORKFLOW_NAME].

Inputs:
- Canonical SOP/checklist docs: [SOP_OR_CHECKLIST_PATH]
- Recent run logs, git changes, or environment updates: [RECENT_RUN_LOGS_OR_CHANGES]

Produce:
1. Drift Audit Table:
   Audit Dimension (Docs vs Scripts / Auth & Token Expiry / OS & Dependency Drift / Bypassed Gates / Timeline Breaches) | Status (Clean / Minor Drift / Broken) | Exact Evidence (File:Line or Log) | Repair Action
2. Cleanup Decisions: List any stale workaround, dead flag, or outdated instruction ready to delete or update.
```
* **Output**: 5-dimension drift audit table and concrete doc/workaround cleanup list.

### Prompt 24: Continuous Review Cadence & Playbook Pruning Plan

* **When to use**: Setting up a sustainable per-run, weekly, monthly, and quarterly rhythm so workflow docs stay sharp instead of rotting into shelfware.
* **Inputs**: `[WORKFLOW_NAME]`, `[TEAM_OR_SOLO_CADENCE]`, `[KNOWLEDGE_LOG_OR_INDEX_PATHS]`
```text
Design a sustainable Continuous Review Cadence and Playbook Pruning Plan for [WORKFLOW_NAME].

Inputs:
- Operating cadence & team size: [TEAM_OR_SOLO_CADENCE]
- Knowledge index and changelog paths: [KNOWLEDGE_LOG_OR_INDEX_PATHS]

Produce:
1. Maintenance Cadence Table:
   Cadence (Per-Run / Weekly / Monthly / Quarterly) | Time Budget | Exact Review Checklist (3–5 bullets) | Knowledge/Log Update Target
2. Pruning & Promotion Triggers: Define clear rules for when to archive obsolete workarounds, split bloated SOPs, or promote a manual fallback into a permanent script feature.
```
* **Output**: Time-boxed maintenance cadence table and clear SOP pruning/promotion rules.

---

## Apply Across Any Workflow

| Workflow Domain | Stage 1–2 Focus (Map & Spot Friction) | Stage 3–4 Focus (Document & Plan) | Stage 5–6 Focus (Protect & Measure) |
| :--- | :--- | :--- | :--- |
| **Software / Mobile Release** | Build/signing steps, flaky tests, store submission handoffs | Release SOP, binary pre-flight checklist, CI-vs-human split | Staging track + HITL store release gate, change-failure & cycle-time KPIs |
| **Media / Video Production** | Script → Capture → Render → Upload inventory, silent render/fallback bugs | Hardened SOP, binary QC checklist, human voice/creative boundaries | Staging (`unlisted`) review, privacy masking, turnaround & rework-rate log |
| **Security Lab & Audit Ops** | Lab setup, target isolation, evidence collection, false-green checks | Reproducible lab SOP, handoff packet, deterministic scanner scripts | Secret/PII hygiene, rollback snapshot, monthly tool/token drift audit |
| **Knowledge & Doc Operations** | Capture → Triage → Index → Sync map, broken links & stale docs | Template SOP, OKF compliance checklist, read-only index linters | Pre-commit link/secret hooks, quarterly pruning & staleness cadence |

---

## Related Global Workspace Links

* [Global Playbooks Index](./index.md) — Directory of all global Antigravity & workflow playbooks.
* [Master Workspace Portfolio Catalog](../index.md) — Root OKF v0.2 catalog across active projects.
