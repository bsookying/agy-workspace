---
okf_version: "0.2"
type: Concept Document
title: AGY Dashboard — PRD vs. v3 Plan Gap Analysis & Scope Decisions
description: Reconciles the December 11, 2026 PRD against v2 code and the v3 implementation plan, locking what lands in v3 vs. v4+.
tags: [agy-dashboard, prd, architecture, scope, okf]
status: approved
updated: 2026-12-11
---

# PRD vs. v3 Plan — Gap Analysis & Scope Decisions

Source PRD: `G:\My Drive\Antigravity CLI Dashboard & Command Center — PRD.gdoc` (exported to `C:\Users\benso\Downloads\Antigravity CLI Dashboard & Command Center — PRD.md`).

## 1. Root Architecture Decision

- **Locked:** Keep **v3** as a **zero-dependency local telemetry & coaching companion** (`agy_dashboard.py`) with small, allowlisted local writes (`v3.1`).
- **Deferred to v4+:** Turning the dashboard into a live CLI wrapper/proxy (pre-execution model routing, HTTP 429 fallback chains, hard quota caps, Google Colab reverse tunnels, OS-keychain credential vault, 2-way `antigravity.config` sync, and SaaS cloud sync/relays).

## 2. PRD Features Folded into v3

| PRD Story | Feature | Target Milestone | Scope & Guardrails |
|---|---|---|---|
| **US-10 / 4.11** | **Guided "Tip of the Day"** | `v3.2` (Coach) | Daily progressive bite-sized tip targeting untried commands/skills, with *"Try It Now"*, complete, skip, and mute controls. |
| **US-11 / 4.12** | **Read-Only Swarm & Subagent View** | `v3.2` (Coach / Sessions) | Traces `invoke_subagent` handoffs, parent/child runs, and stalls/loops directly from `transcript.jsonl` (no live proxy needed). |
| **US-02 / 4.2** | **Session Search & JSON Export** | `v3.2` (Coach / Sessions) | Full-text search and filters across session history plus one-click JSON context export. |
| **US-07 / 4.7** | **One-Click "Commit to Repo"** | `v3.4` (Pro: Repos) | **Local commit only** via `v3.1` action backend: staged file preview + editable multi-line conventional commit message using existing `~/.gitconfig` `includeIf` identity. **Never pushes automatically**; no PAT vault needed. |

## 3. Already Covered by Existing v3 Plan

- **2.4 / 4.10 Action-Oriented UI ("So what?"):** Phase 1B (`ⓘ` tooltips, Glossary, card subtitles) + `v3.2` action cards.
- **US-12 / 4.13 Context Meter:** Phase 1B fixes the `/compact` `CHECKPOINT` + session-selection bug (`v3.2` adds context hygiene score). *(One-click "Compact Chat" trigger stays deferred until CLI/session write control exists.)*
- **US-08 / 4.8 Skills Tab:** Phase 1B facets + `v3.1` `skills-disabled/` toggles + `v3.3` Recommended row, Packs, and NotebookLM audio.
- **US-09 / 4.9 MCP Tab:** Phase 1B Pro tab + `v3.4` tool counts & last-used telemetry. *(Live ping & MCP toggles stay in v4.)*
- **US-13 / 4.14 Snapshots & Rollback:** `v3.1` timestamped `.bak` + `POST /api/action/undo` for allowlisted dashboard writes.

## 4. Deferred Beyond v3 (v4+ Backlog)

- **US-01 / 4.1:** Pre-execution rule-based model routing engine & hard quota caps.
- **US-03 / 4.3:** Hybrid execution & Google Colab tunnel bridge (Cloudflare/ngrok/SSH + async job pool).
- **US-04 / 4.4:** OS-keychain / AES-256 credential vault & key rotation wizard.
- **US-05 / 4.5:** Bidirectional `antigravity.config.json`/`.yaml` watcher & SHA-256 conflict diff modal.
- **US-06 / 4.6:** HTTP 429/503 circuit breaker & Gemini→Ollama fallback chains.
- **Sec 6:** Open-Core / Pro (`$15/mo`) / Team (`$45/user`) SaaS sync & managed relays.
