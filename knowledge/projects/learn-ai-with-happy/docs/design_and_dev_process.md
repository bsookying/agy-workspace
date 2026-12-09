---
okf_version: "0.2"
type: Engineering Process Specification
title: "Learn AI with Happy — Lab Design, Swarm Build & Verification Lifecycle"
description: Repeatable 6-phase engineering process derived from agentic-sec-lab (Milestones 1-11) for scoping, building, verifying, and publishing containerized agent-native labs in learn-ai-with-happy.
tags: [learn-ai-with-happy, process, sdlc, swarm, docker, verification, okf, youtube]
status: active
timestamp: 2026-11-21T15:41:00-08:00
---

# Lab Design & Development Lifecycle (`learn-ai-with-happy`)

This specification wraps the [Open Agent-Native Self-Learning Architecture](./architecture_blueprint.md) into a concrete, repeatable **6-phase design and development process** proven across 11 production labs in `agentic-sec-lab` (`LAB_STAGE=0..2`, Docker-to-Native launcher fallback, disjoint-ownership swarms, offline + live CI gates, and multimodal walkthrough verification).

---

## End-to-End Lab Engineering Pipeline

```mermaid
flowchart LR
  P1["Phase 1: Scope & Contract\n(lab.yaml + LAB_STAGE=0..2 + PROCTOR.md)"]
  P2["Phase 2: Hardened Runtime\n(Docker Compose + Native Fallback)"]
  P3["Phase 3: Disjoint Swarm Build\n(Authors -> Read-Only Verifier -> Integrator)"]
  P4["Phase 4: Dual Verification Gates\n(<5s Offline CI + Live Runtime Sweep)"]
  P5["Phase 5: Visual & Video Packaging\n(1280x860 Captures + @learnAIwithHappy Script)"]
  P6["Phase 6: OKF Milestone & Release\n(knowledge/log.md + Community PR Gate)"]

  P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

---

## Phase 1 — Architectural Scoping & `LAB_STAGE=0..2` Contract (Before Writing Code)

Every new lab starts with a short architectural contract before a single line of application code is written:

1. **Uniform 3-Stage Progression (`LAB_STAGE=0..2`)**:
   * **`LAB_STAGE=0` (Broken / Vulnerable Baseline)**: Must deterministically reproduce the real-world failure or exploit (`100%` reproducible).
   * **`LAB_STAGE=1` (Naive / Heuristic Attempt)**: Models the common first fix people try — and proves why it still fails on edge cases or adaptive inputs.
   * **`LAB_STAGE=2` (Production-Grade Solution)**: Enforces structural boundaries, verified at `0%` failure / `100%` pass.
2. **Hardware Tier & Resource Budget (`lab.yaml`)**:
   * Explicitly declare `tier-1-standard` (`8–16 GB RAM`, lightweight Docker containers) or `tier-2-local-ai` (`16–32 GB RAM` / Apple Silicon or NVIDIA GPU for local Ollama models like `llama3.2:3b` and `llama-guard3:1b`).
3. **Synthetic-Only Data Hygiene**:
   * All test secrets, records, and prompts must use explicit synthetic markers (e.g., `CANARY_*`, fake users, isolated local volumes). Real credentials, customer data, and private tenant URLs are strictly banned.
4. **Socratic Proctor Design (`PROCTOR.md`)**:
   * Author the 3-level hint ladder (Conceptual Nudge → Diagnostic Clue → Targeted Diff) and 2–3 comprehension checkpoints *before* coding so the lab teaches thinking, not copy-pasting.

---

## Phase 2 — Dual-Runtime Container & Native-Fallback Engineering

Borrowed directly from `agentic-sec-lab`'s `"it's lab time"` launcher (`start_lab.ps1` / `start_lab.sh`):

* **Hardened Ephemeral Docker Compose (`docker-compose.yml`)**:
  * Pin explicit base image tags (avoid floating `:latest` for production releases).
  * Enforce container hygiene where applicable: `read_only: true`, `tmpfs: [/tmp]`, `security_opt: [no-new-privileges:true]`, isolated bridge `lab_net`, and `host.docker.internal:host-gateway` for local Ollama inference.
  * Provide 1-command startup and 1-command clean teardown (`docker compose down -v`).
* **Graceful Native Fallback Mode**:
  * Cross-platform launchers (`start_lab.ps1` on Windows, `start_lab.sh` on macOS/Linux) probe `docker info` first. If Docker Desktop isn't running or is awaiting an OS reboot, lightweight Tier-1 Python labs can fall back cleanly to an isolated `uv` `.venv` (tracked in gitignored `.lab_pids.json`) so learners stay unblocked on Day 1.

---

## Phase 3 — Disjoint Multi-Agent Swarm Execution (`/teamwork`)

When building a complex lab or batch of labs with AI coding agents, enforce the **3-Role Zero-Collision Pattern**:

| Role | Ownership Scope | Rule |
| :--- | :--- | :--- |
| **Track Authors** *(parallel)* | Disjoint directories (`labs/<nn>-<slug>/`, `verify/`, `PROCTOR.md`) | Each author owns non-overlapping files (or an isolated git worktree) to guarantee zero merge conflicts. |
| **Read-Only `@verifier`** | Entire repo *(read-only)* | Independently runs `pytest`, `ruff`, OKF v0.2 frontmatter checks, secret scans, and `Stage 0 → 1 → 2` assertions. Rejects incomplete work peer-to-peer before integration. |
| **Single `@integrator`** | Shared root files (`README.md`, `knowledge/index.md`, `knowledge/log.md`, master CI runner) | Wakes only after `@verifier` approves all tracks, preventing concurrent edits to shared indexes. |

---

## Phase 4 — Dual-Speed Verification Gates (Offline CI + Live Sweeps)

Every lab must pass **two complementary gates** before merging to `main`:

1. **Offline Deterministic Gate (`<5s` — Runs in GitHub Actions on Every PR)**:
   * `uv run ruff check` (`0` lint errors)
   * `uv run pytest -v` (proves `LAB_STAGE=0` fails/exploits as designed, `LAB_STAGE=1` exhibits its documented bypass, and `LAB_STAGE=2` passes `100%`)
   * OKF v0.2 frontmatter & secret/PII scan (`0` leaked keys or personal data)
   * *Why*: Runs free in GitHub Actions with `permissions: contents: read` and zero cloud billing or GPU required.
2. **Live Runtime Gate (`--live` — Local Container / Model Proof)**:
   * Boots real `docker compose` services (and local Ollama / MCP / DB endpoints when required), executes black-box probes against live ports, and writes a sanitized JSON scorecard.

---

## Phase 5 — Drift-Free Visual Walkthroughs & `@learnAIwithHappy` Packaging

Documentation and YouTube videos never drift from the live code when generated from the running lab:

* **Live UI & Terminal Verification**: Capture crisp `1280×860` screenshots (`chrome-devtools` MCP or terminal captures) and visually inspect every asset before embedding so buttons, payloads, and outputs match the real runtime pixel-for-pixel.
* **1-to-1 Episode Mapping**:
  * **YouTube Hook (`0:00–0:20`)** ← `LAB_STAGE=0` real failure/exploit
  * **Core Lesson (`0:20–3:30`)** ← Why `LAB_STAGE=1` breaks + `LAB_STAGE=2` architectural fix
  * **Proof & Call to Run (`3:30–5:00`)** ← Live `verify/` green gate + `git clone` link to `labs/<nn>-<slug>/`
* **Living Portfolio Bullet**: Distill one sanitized, metric-backed bullet (`Stage 0 → Stage 2` before/after numbers) ready for any learner's or creator's portfolio.

---

## Phase 6 — OKF v0.2 Milestone Logging & Community Evolution

Every completed lab appends one structured milestone to `knowledge/log.md` capturing:
* **Goal & Hardware Tier**
* **AI Skills / Agents & Prompt Strategy Used**
* **Objective Verification Evidence** (exact commands, test counts, pass/fail scores)
* **Key Architectural Takeaway**

### Contributor Pull Request Checklist
Before opening a PR to add or improve a lab in `learn-ai-with-happy`:
- [ ] `lab.yaml`, `README.md`, `PROCTOR.md`, `docker-compose.yml`, `workspace/`, `solution/`, and `verify/` are all present.
- [ ] `LAB_STAGE=0` fails as intended and `LAB_STAGE=2` passes `verify/` with exit code `0`.
- [ ] No hardcoded secrets, personal PII, or floating `:latest` tags in production lab containers.
- [ ] `PROCTOR.md` includes at least 2 Socratic checkpoints and a 3-tier hint ladder.
- [ ] `knowledge/index.md` and `knowledge/log.md` are updated in OKF v0.2 format.
