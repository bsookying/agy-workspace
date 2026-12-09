---
okf_version: "0.2"
type: Architecture Blueprint
title: "Learn AI with Happy — Open Agent-Native Self-Learning Architecture"
description: End-to-end architecture, learner flow, containerized lab contract, Socratic AI proctor protocol, and open-source contributor governance for sustainable self-directed technical learning.
tags: [learn-ai-with-happy, architecture, open-source, docker, agentic-learning, okf, youtube]
status: active
timestamp: 2026-11-21T15:47:00-08:00
---

# Open Agent-Native Self-Learning Architecture (`learn-ai-with-happy`)

## 1. The Thesis: Why Traditional Technical Learning Breaks

Self-learners today are trapped between two broken extremes:
1. **Passive tutorials (YouTube / MOOCs / blogs)**: You watch someone else click through a happy path, hit a local OS or dependency mismatch, copy-paste without understanding, and retain almost nothing.
2. **Hosted paid cyber ranges & lab platforms**: Great isolation, but locked behind monthly subscriptions, rigid browser VMs, and closed curricula that the community cannot fork or evolve.

**The Solution — Agent-Native Open Labs**: Combine **free public YouTube storytelling (`@learnAIwithHappy`)**, **reproducible local Docker containers**, **any local AI coding agent (`AGENTS.md` Socratic Proctor)**, and **deterministic automated grading gates** into a single open-source GitHub standard that anyone can run locally, fork, and expand.

---

## 2. End-to-End Architecture & Learner Flow

```mermaid
flowchart TD
  YT["1. YouTube (@learnAIwithHappy)\n3-6 min Mental Model & Problem Hook"]
  CLONE["2. Clone Public GitHub Repo\n(bsookying/learn-ai-with-happy)"]
  PRE["3. Host Preflight Check\n(OS, Docker, CPU/RAM, Ports)"]
  DOCKER["4. Ephemeral Docker Sandbox\n(docker compose up -d)"]

  subgraph Loop["5. Agent-Proctored Mastery Loop (AGENTS.md + PROCTOR.md)"]
    S0["Stage 0: Observe Broken / Vulnerable Baseline"]
    S1["Stage 1: Attempt Fix + Socratic Checkpoints"]
    S2["Stage 2: Production-Grade Pattern"]
    GATE{"6. Automated Verification Gate\n(verify/ Pass/Fail)"}
    S0 --> S1 --> S2 --> GATE
    GATE -- "Fail: Diagnostic Hint" --> S1
  end

  PROOF["7. Verified OKF Mastery Log\n(Local Progress + Living Portfolio Bullet)"]
  CLEAN["8. Clean Teardown\n(docker compose down -v)"]

  YT --> CLONE --> PRE --> DOCKER --> S0
  GATE -- "Pass (0 Errors)" --> PROOF --> CLEAN
```

### How Each Layer Works

| Layer | Responsibility | Key Design Rule |
| :--- | :--- | :--- |
| **1. Delivery (`@learnAIwithHappy` YouTube)** | Teaches the *why*, architecture, and mental model in 3–6 minutes. Never wastes viewer time typing boilerplate. | Every episode links directly to one `labs/<nn>-<slug>/` folder and mirrors its `Stage 0 → Stage 1 → Stage 2` arc. |
| **2. Distribution (`github.com/bsookying/learn-ai-with-happy`)** | Free, versioned, MIT/Apache-2.0 open-source repository anyone can clone or fork. | Zero paywalls, zero proprietary lock-in, works offline once images are pulled. |
| **3. Runtime Isolation (`Docker Compose`)** | Runs realistic multi-service environments (databases, APIs, MCP servers, local LLMs, security sandboxes) identically on macOS, Windows, and Linux. | Pinned image tags, dedicated bridge network, automatic port conflict check, 1-command `down -v` teardown. |
| **4. Socratic Proctor (`AGENTS.md` + `PROCTOR.md`)** | Turns the learner's own AI coding agent (Antigravity CLI, Cursor, Claude Code, Codex) into a disciplined technical coach. | **Anti-Spoiler Rule**: Agent explains *why*, offers progressive hints (Level 1 → 2 → 3), and asks a short checkpoint question instead of silently solving the lab for the user. |
| **5. Objective Grader (`verify/`)** | Proves real comprehension and working implementation against the live containers. | Deterministic pass/fail exit code (`0` = pass). No honor-system checkboxes. |
| **6. Mastery & Portfolio Output (OKF `log.md`)** | Records verified completions in the learner's local progress log. | Gives self-learners verifiable, metric-backed bullets for resumes and portfolios. |

---

## 3. Standardized Lab Package Contract (Built for Contributors)

For the community to sustainably grow this framework, **every lab must follow one strict, self-contained directory contract** — so adding a new lab requires zero changes to any central runner:

```text
labs/<nn>-<slug>/
├── lab.yaml              # Machine-readable manifest (tier, RAM, Docker services, duration, stage gates)
├── README.md             # Learner brief, mental model diagram, YouTube episode link
├── PROCTOR.md            # Socratic coaching script, 3-tier hint ladder, comprehension checks
├── docker-compose.yml    # Ephemeral containerized environment (pinned versions, healthchecks)
├── workspace/            # Starter code / configs the learner edits during the lab
├── solution/             # Reference Stage 2 solution (used by CI & Hint Level 3 only)
└── verify/               # Automated black-box test suite validating Stage 0 (fail) -> Stage 2 (pass)
```

### Example `lab.yaml` Manifest
```yaml
id: "01-plan-before-code"
title: "Plan Before Code & Verification Gates"
author: "@bsookying"
hardware_tier: "tier-1-standard"   # tier-1-standard (8-16GB) | tier-2-local-ai (16-32GB/GPU)
estimated_minutes: 20
requires:
  docker: true
  min_ram_gb: 8
  ports: [8080]
youtube_url: "https://www.youtube.com/@learnAIwithHappy"
stages:
  - id: stage-0
    goal: "Reproduce baseline failure inside the container"
  - id: stage-1
    goal: "Draft an approved execution plan and spot hidden edge cases"
  - id: stage-2
    goal: "Implement fix and pass verify/ automated gate"
```

---

## 4. Hardware Tiers & Sustainability Guardrails

Because labs spin up real Docker containers on the learner's machine, every lab declares a clear hardware tier up front so learners never crash a lightweight laptop:

| Tier | Target Workstation | Container Profile | Example Labs |
| :--- | :--- | :--- | :--- |
| **Tier 1 — Standard** | Modern laptop (`16 GB RAM`, 4+ cores, Docker Desktop / OrbStack) | 1–3 lightweight Alpine/slim containers (`< 2 GB` RAM total) | Plan-first refactoring, MCP server wiring, API/DB security, OPSEC gates, CI workflows |
| **Tier 2 — Heavy / Local AI** | `32 GB RAM` or Apple Silicon M-series / NVIDIA GPU | Local Ollama models (`llama3.2`, `llama-guard3`), multi-service observability (Phoenix, Postgres, Vector DB) | Local semantic guardrails, RAG injection ranges, Red vs. Blue agent swarms |

### Sustainability Rules (So Labs Still Run 2 Years From Now)
1. **Pinned Versions**: Every `Dockerfile` and `docker-compose.yml` pins explicit base image tags (no floating `:latest`).
2. **Preflight Before Pull**: A single lightweight preflight check verifies Docker daemon health, free disk space, available RAM, and free host ports before pulling images.
3. **Zero Host Pollution**: All services, databases, and state stay inside Docker volumes and clean up cleanly via `docker compose down -v`.
4. **Contributor CI Gate (GitHub Actions)**: Every community PR adding or editing a lab automatically validates `lab.yaml`, starts `docker-compose.yml`, verifies `Stage 0` fails as designed, applies `solution/`, and confirms `verify/` exits `0`.
5. **Agent-Agnostic Protocol**: Never lock labs to a single paid IDE — `AGENTS.md` + `PROCTOR.md` use plain Markdown instructions that work identically in Antigravity CLI, Cursor, Claude Code, Codex, or manual terminal mode.

---

## 5. Community Contribution & Content Ecosystem

How others adopt, improve, and expand the method:
* **Fork & Author New Labs**: Anyone can copy `labs/_starter-docker-lab/`, build a new containerized scenario, and open a PR — CI automatically verifies their lab works end-to-end.
* **Improve Delivery (`PROCTOR.md` Pull Requests)**: Whenever learners get stuck on a step, contributors refine the Socratic questions and 3-tier hint ladder — making the lab smarter for every future learner.
* **Creator-Friendly**: Other educators and engineers can record their own YouTube walkthroughs pointing to the exact same open lab standard (or fork the framework for their own domain: Cloud, DevOps, AppSec, Data Engineering).

---

## 6. Locked Architectural Decisions (Ready for Lab 01 Build)

1. **License — `Apache-2.0`**: Adopted in [`LICENSE`](../LICENSE) for maximum community freedom plus explicit patent/trademark safety for enterprise engineers and corporate contributors.
2. **Mandatory Host Resource Preflight (`scripts/preflight_check.py`)**: Cross-platform zero-dependency Python check verifying CPU cores, RAM, free disk space, Docker Engine/Compose, localhost ports, and (for Tier-2 labs) local Ollama readiness *before* pulling images or starting any lab.
3. **Proctor Strictness Modes — 3 Selectable Modes (`Guided` Default)**: Codified in [`AGENTS.md`](../AGENTS.md) so every lab supports **`Guided`** (Socratic hints + checkpoints), **`Challenge`** (minimal hints + `verify/` grading), and **`Walkthrough`** (live step-by-step demo).
4. **First Containerized Reference Lab — Tier-1 Lightweight Docker**: Episode 1 / Lab 01 targets `tier-1-standard` (`<500 MB`, runs in `<60s` on any 8–16 GB laptop) to validate the full framework end-to-end before introducing Tier-2 Local AI / Ollama labs in Episode 3+.
