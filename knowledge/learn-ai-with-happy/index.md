# Learn AI with Happy (`@learnAIwithHappy`) — Applied Agentic Labs

Personal mastery curriculum, Living Resume proof track, and faceless YouTube episode incubator documenting the real-world evolution of applied AI engineering skills using **Antigravity CLI (AGY)** across live repositories.

> **1-Work → 3-Outputs Flywheel**: Every completed 15–25 minute lab card yields **(1)** hands-on muscle memory & GCP Domain 2 (*Coding Agents & MCP*) fluency, **(2)** one sanitized bullet for `living-portfolio`, and **(3)** a ready-to-record faceless YouTube episode/Short seed for **`@learnAIwithHappy`**.

---

## Template & Architectural Guardrails

* [1-Page Applied Lab Card Template](./lab_template.md) - Reusable 6-block OKF template (Problem, AGY Superpower, Exact Prompt & Mechanics, Verification Gate, 1-Line Sanitized Resume Bullet, YouTube Script Seed).

### Container & Local Inference Design Standard (`Podman` + `Podman AI Lab` Parity)
Moving forward, design all containerized and local-LLM labs (`learn-ai-with-happy` & `agentic-sec-lab`) with **first-class Podman & Podman AI Lab (`RamaLama`) support** alongside Docker:
1. **Rootless & Daemonless by Default**:
   - Never assume a root daemon or mount `/var/run/docker.sock`. Bind unprivileged ports (`>= 1024`, e.g., `:8080`), run as non-root UIDs with `--cap-drop=ALL` / `--security-opt=no-new-privileges`, and auto-detect `podman` or `docker` in `preflight_check.py` and runner scripts.
   - Keeps enterprise/corporate viewers 100% free of Docker Desktop licensing friction (`Apache-2.0`) and models defense-in-depth container isolation for untrusted prompts, MCP tools, and agent code execution.
2. **Plug-and-Play Local Inference via Podman AI Lab / `RamaLama`**:
   - Parameterize every LLM-backed lab via standard OpenAI-compatible env vars (`OPENAI_BASE_URL`, `OPENAI_API_KEY`, `MODEL_NAME`) rather than coupling to a single vendor SDK or bare-metal host daemon.
   - Enables 1-click containerized `GGUF` / `llama.cpp` / `vLLM` **Model Services** in **Podman AI Lab** (or CLI `ramalama serve`) with hardware GPU acceleration across both hosts:
     - **macOS (Apple Silicon)**: `libkrun` / `krunkit` (`Vulkan` → `Virtio-GPU Venus` → `MoltenVK` → `Metal`).
     - **Windows**: `WSL2` + `NVIDIA Container Toolkit` CDI (`CUDA`).
3. **Pod-to-Kubernetes Upgrade Path**:
   - Multi-container recipes (UI + Agent/API + Vector DB + Local Model Service) should compose cleanly as Podman Pods / `compose.yaml` so advanced episodes can demonstrate 1-command `podman kube generate` promotion to Kubernetes.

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
