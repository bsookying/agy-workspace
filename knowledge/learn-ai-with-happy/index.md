# Learn AI with Happy (`@learnAIwithHappy`) — Applied Agentic Labs

Personal mastery curriculum, Living Resume proof track, and faceless YouTube episode incubator documenting the real-world evolution of applied AI engineering skills using **Antigravity CLI (AGY)** across live repositories.

> **1-Work → 3-Outputs Flywheel**: Every completed 15–25 minute lab card yields **(1)** hands-on muscle memory & GCP Domain 2 (*Coding Agents & MCP*) fluency, **(2)** one sanitized bullet for `living-portfolio`, and **(3)** a ready-to-record faceless YouTube episode/Short seed for **`@learnAIwithHappy`**.

---

## Template & Rules

* [1-Page Applied Lab Card Template](./lab_template.md) - Reusable 6-block OKF template (Problem, AGY Superpower, Exact Prompt & Mechanics, Verification Gate, 1-Line Sanitized Resume Bullet, YouTube Script Seed).
* [YouTube Channel Private Ops (`@learnaiwithhappy`)](./youtube_channel_ops.md) - Private Channel ID (`UC7kfCsqqwIcAUk21EXi4j1w`), Google Cloud `yt-manager` OAuth setup, uploaded video registry, and macOS replication steps.
* [My Killer AI Setup — Master Ecosystem Map](./my_killer_ai_setup.md) - Complete 9-tool inventory, Mermaid connection map, and capabilities of the portable Windows ↔ Mac AI operating system.

---

## Season 1 — Evolution of Applied AI Engineering (5 Real Labs)

| Lab | Status | AGY Capability | Real Target Repo | `@learnAIwithHappy` Episode Hook |
| :--- | :---: | :--- | :--- | :--- |
| **Lab 01** | Planned | `/plan` + Live Verification | `LogSimv2` (Merge upstream `v2.8` & fold in Settings UI v4) | *"Why I Stopped Letting AI Edit Code First"* |
| **Lab 02** | Planned | Live MCP (`supabase` + QA Gate) | `beerjudgemobilev1` + `automation-testing` (`live_rls_and_edge_security_test.dart`) | *"Stop Copy-Pasting Logs: Connect AI Agents to Live Databases with MCP"* |
| **Lab 03** | Planned | Single-Source Pipelines + OPSEC Gate | `living-portfolio` (Complete timeline + automated PII/secret blocker) | *"A Self-Updating Living Resume That Refuses to Leak Secrets"* |
| **Lab 04** | Planned | `run_workflow` Parallel Fan-Out | `LogSimv2` (23-module parallel audit) | *"23 Parallel AI Agents Audited My Whole Repo in 90 Seconds"* |
| **Lab 05** | Planned | `/teamwork` Isolated Worktree Swarm | `agentic-sec-lab` (Red-Team + Blue-Team + Verifier Lab 12) | *"3 AI Agents, 3 Git Branches: Red vs. Blue Swarm Engineering"* |

---

## Future Series Backlog (After Mastering Caldera Season 1)

### My Killer AI Setup — The Connected Portable Ecosystem (Mini-Series)
* **Status**: Planned Flagship Mini-Series
* **Core Concept**: Show how **GitHub + OKF (`docs/`) + Antigravity + Claude Code + Google NotebookLM + OBS + YouTube Data API v3** tie together into one portable Windows ↔ Mac personal AI operating system.
* **NotebookLM Ecosystem Methodology**:
  - **Phase A (Live Today — Read-Only Grounded Brain):** Curate heavy PDFs, research reports, and official docs inside NotebookLM notebooks (`Faceless YouTube Production Workflows` already live & registered). Antigravity queries NotebookLM via `notebooklm` skill (`ask_question.py`) to pull concise, source-grounded answers without burning context-window tokens.
  - **Phase B (Future Upgrade — Studio Automation):** Extend the authenticated `patchright` Chromium profile with a helper script to auto-upload OKF `docs/` and trigger NotebookLM Studio actions (Mind Map, Audio Overview, Study Guide).
* **Episode Seeds**:
  1. *"My Killer AI Setup: Connecting Antigravity, Claude Code, NotebookLM & YouTube Into One Portable System"*
  2. *"Stop Burning AI Tokens: Use Google NotebookLM as a Free Grounded Brain for Your Coding Agent"*
  3. *"Switch From Windows to Mac in 3 Commands: Portable AI Rules & Open Knowledge Format (OKF)"*

### GoCortex Broken Bank — Full Attack-to-Defense Series
* **Status**: Backlog *(Deferred until Mastering Caldera Season 1 is complete)*
* **Upstream Repo**: [`github.com/gocortexio/gocortexbrokenbank`](https://github.com/gocortexio/gocortexbrokenbank) (Prebuilt multi-arch `linux/amd64` + `linux/arm64` image at `ghcr.io/gocortexio/gocortexbrokenbank:latest`)
* **Why It Fits**: Single-container (`supervisord` + SQLite, ~1.0–1.8 GB RAM) polyglot banking target exposing 5 servers / 7 listeners:
  - **Flask/Gunicorn (`8888`)**: 51 classic web/SAST/GraphQL vulns + **Mars Banking Initiative AI Concierge** (bundled offline `SmolLM2-135M-Instruct` GGUF via `llama-cpp-python` — prompt injection, indirect injection, agentic tool execution with zero API keys).
  - **Tomcat 8.5 / JDK 17 (`9999`)**: Log4Shell (`CVE-2021-44228`), Spring4Shell (`CVE-2022-22965`), SnakeYAML, XMLDecoder RCEs.
  - **React 19 / Next.js 16 SpaceATM (`7777`)**: React2Shell (`CVE-2025-55182`) RSC RCE, SSRF, prototype pollution.
  - **Apache + PHP 8.4.26 (`8085`)**: PHP2Shell (`CVE-2026-109618` / `109619`), file upload, LFI/RFI, `unserialize()`.
  - **Node.js Live Ticker (`6666`)**: WebSocket CSWSH (`ws` `CVE-2024-37890`) + message injection.
  - **Real OpenSSH (`2222`) & OTel Prometheus (`9464`)**: Leaked key / `root:admin123` lateral movement, cron persistence, SIEM telemetry, and optional Caldera agent target.
* **Lab Guardrails**: Pull prebuilt GHCR image (avoid local source build); bind all ports to `127.0.0.1` only; remap Flask `8888 → 8889` when running alongside Caldera; never pass real API keys into container env (`/debug` intentionally dumps env vars).

