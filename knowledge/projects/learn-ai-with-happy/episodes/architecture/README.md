---
okf_version: "0.2"
type: Engineering Showcase
title: "Building the Machine — Learn AI with Happy Platform Architecture"
description: Separate systems-engineering showcase documenting how this open-source, agent-native self-learning lab framework is architected, automated, and verified.
tags: [architecture, platform-engineering, agentic-systems, ci-cd, okf, learn-ai-with-happy]
status: active
---

# Building the Machine — Engineering & Architecture Showcase

This folder documents **the engineering system behind `learn-ai-with-happy`** — separate from the individual security and tool walkthroughs. It serves as an open-source reference for designing **reproducible, agent-native, CI-verified technical learning platforms**.

---

## What This Architecture Demonstrates

| Engineering Capability | Implementation in This Repo |
| :--- | :--- |
| **Structured Docs (`docs/`)** | Progressive-disclosure `docs/` bundle (`index.md`, `architecture_blueprint.md`, `design_and_dev_process.md`, `roadmap.md`, `log.md`) with OKF v0.2 frontmatter so humans and AI agents share one source of truth. |
| **Containerized Sandbox Contract** | Standardized Tier-1 Docker lab package (`lab.yaml`, `Dockerfile`, `docker-compose.yml`, `<250 MB`, deterministic mock engine + optional `--live` Ollama/API hook) with zero-dependency `--in-process` fallback. |
| **Agent-Agnostic Socratic Coaching** | Root [`AGENTS.md`](../../AGENTS.md) + per-lab `PROCTOR.md` supporting **3 selectable modes** (`Guided` default, `Challenge`, `Walkthrough`) and a 3-tier anti-spoiler hint ladder across Antigravity CLI, Cursor, Claude Code, and Codex. |
| **Cross-Platform Host Preflight Gate** | Zero-dependency Python stdlib checker ([`scripts/preflight_check.py`](../../scripts/preflight_check.py)) validating CPU cores, RAM, free disk, Docker daemon, and localhost ports before pulling images. |
| **Disjoint Multi-Agent Swarm Engineering** | Proven 4-author + read-only `verifier` parallel build workflow (zero file collisions) that constructed and verified 8 complete labs (`03`–`10`) in ~10 minutes. |
| **Red → Green Automated CI Grader** | Auto-discovering GitHub Actions workflow ([`.github/workflows/lab-gate.yml`](../../.github/workflows/lab-gate.yml)) that proves **every** lab's starter `workspace/` fails Stage 2 as designed AND its `solution/` passes `5/5 VERIFIED` in `~10s`. |
| **1-Work → 3-Outputs Media Pipeline** | Every lab's 8-part `README.md`, `:8080` dark-mode Micro Web UI, and `receipts/` feed directly into a ~4:45 teleprompter `SCRIPT.md` with 2 built-in vertical Short markers for `@learnAIwithHappy`. |

---

## Deep-Dive Architectural Docs
* [Open Agent-Native Self-Learning Architecture Blueprint](../../docs/architecture_blueprint.md)
* [6-Phase Lab Design, Swarm Build & Verification Lifecycle](../../docs/design_and_dev_process.md)
* [Repeatable 8-Part Lab & YouTube Script Template](../../agentic-ai-security-labs/owasp-atlas-labs/_template/README.md)
