---
name: adk-agent-bootstrap
description: >-
  Bootstrap a new, OKF-documented Google Agent Development Kit (google-adk)
  project inside Antigravity CLI. Activate when the user asks to start,
  scaffold, or bootstrap a new AI agent project from a Gemini Notebook
  (NotebookLM) Agent Build Plan.
okf_version: "0.2"
---

# ADK Agent Bootstrap Skill

Use this skill whenever the user wants to launch a new **Google ADK (`google-adk`)** agent project cleanly, consistently, and grounded in their **Gemini Notebook** build plan and official Google ADK documentation.

---

## Mandatory Guardrails
1. **Never guess ADK syntax**: Always query the user's Gemini Notebook via `nlm` (`notebook_query`) to verify `google-adk` APIs, imports, and patterns against the official docs before writing code.
2. **Never commit secrets**: Create `.gitignore` blocking `.env` and `.venv/` *before* any git commit, and provide a sanitized `.env.example`.
3. **Plan before coding**: Present the exact Milestone 1 file list and tool signatures for user approval (`/plan`) before writing `agent.py`.
4. **Preserve OKF v0.2 discipline**: Every new agent folder must have `docs/index.md`, `docs/log.md`, and `AGENTS.md`.

---

## Step-by-Step Workflow

### Step 1: Pull the Grounded Plan From Gemini Notebook (`nlm`)
1. Ask the user for the name (or ID/alias) of their **Gemini Notebook** containing their **Agent Build Plan** (exported from Google Drive) and official **Google ADK** docs.
2. Run a non-interactive query via `nlm` (`notebook_query`) to extract:
   - Problem, target user, and v1 scope
   - Inputs & outputs schema
   - Data sources vs. Python tool functions
   - Chosen architecture (Single vs. Multi-Agent)
   - Guardrails, failure modes, and the 3 Definition-of-Done test scenarios

### Step 2: Create the OKF v0.2 Project Skeleton
Inside the new agent project folder, create:
- `.gitignore` — must ignore `.env`, `.venv/`, `__pycache__/`, `.pytest_cache/`
- `.env.example` — placeholder `GEMINI_API_KEY="your_api_key_here"`
- `AGENTS.md` — project-specific rules, test commands (`pytest`, `adk web`), and agent guardrails
- `docs/index.md` — OKF v0.2 progressive-disclosure map of all project docs
- `docs/architecture.md` — OKF v0.2 summary of the Agent Build Plan (Inputs/Outputs, Tools vs. Data Sources, Guardrails, Failure Modes)
- `docs/log.md` — OKF v0.2 reverse-chronological build journal starting with initial bootstrap entry
- `README.md` — quickstart setup instructions and portfolio overview

### Step 3: Scaffold Google ADK & Test Harness
1. Create a Python virtual environment (`.venv`) and install `google-adk` and `pytest` (if not already installed).
2. Scaffold the agent package with `adk create <agent_name>` (or verify `agent.py`, `__init__.py`, `.env`).
3. Create a `tests/` directory for `$0` unit tests covering every Python tool function (happy path, invalid/missing input, explicit error dict return).
4. Remind the user to paste their `GEMINI_API_KEY` from `aistudio.google.com` into the local gitignored `.env` file.

### Step 4: Verify Against the Definition of Done
1. Run `pytest` and verify 100% pass on all Python tool unit tests.
2. Guide the user to launch `adk web` and run all **3 Definition-of-Done tests** while inspecting the Trace Panel:
   - **Test 1 (Happy Path)**: Expected tool fires with valid arguments and returns the expected output format.
   - **Test 2 (Edge Case)**: Messy/missing input handled cleanly without hallucinating.
   - **Test 3 (Guardrail / Refusal)**: Out-of-scope or risky request refused or gated on human approval.
3. Update `docs/log.md` with verification results and confirm `git status` shows zero secrets staged before pushing to GitHub.
