# AGENTS.md — Project Rules for `google-adk-starter`

This file defines the engineering rules, verification commands, and security guardrails for any AI coding agent (Antigravity, Gemini CLI, Claude Code, etc.) working inside `applied-ai-engineering/google-adk-starter/`.

---

## 1. Architecture & Knowledge First (OKF v0.2)
1. Always inspect [`docs/index.md`](docs/index.md) and [`docs/architecture.md`](docs/architecture.md) before proposing or making code changes.
2. Keep pure Python tool functions in [`my_agent/tools.py`](my_agent/tools.py) decoupled from `google.adk` imports so unit tests run at `$0` without requiring an API key or network call.
3. Update [`docs/architecture.md`](docs/architecture.md) and append an entry to [`docs/log.md`](docs/log.md) whenever tools, agent instructions, or dependencies change.

---

## 2. Standard Commands

### Windows (PowerShell / `agy` terminal with `!` prefix)
```powershell
# Create isolated virtual environment & install dependencies
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt

# Run $0 deterministic unit tests (pytest or stdlib unittest)
.venv\Scripts\pytest tests/test_tools.py -v
python -m unittest discover -s tests -v

# Run the ADK agent in the terminal
.venv\Scripts\adk run my_agent

# Launch the local ADK Web UI + live Trace Panel (http://127.0.0.1:8000)
.venv\Scripts\adk web
```

### macOS / Linux
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pytest tests/test_tools.py -v
.venv/bin/adk run my_agent
.venv/bin/adk web
```

---

## 3. Tool Design Standards
* **Strict Type Hints**: Every tool parameter and return value must be explicitly typed so Google ADK can generate accurate JSON schemas.
* **Plain-English Docstrings**: Clearly explain what the tool does, each argument, and the exact keys returned in the dictionary.
* **Explicit Error Returns**: Never fail silently or return ambiguous `None` values on bad user input. Validate inputs and return `{"status": "error", "message": "<clear reason>"}`.
* **Definition of Done (3-Test Minimum)**: Every tool must have unit tests covering:
  1. **Happy Path** (valid inputs return `status == "success"` with expected payload).
  2. **Edge Case** (empty, whitespace-only, or boundary inputs).
  3. **Error Return Contract** (invalid inputs return `{"status": "error", "message": ...}`).

---

## 4. Strict Security & OPSEC Guardrails
* **Never commit secrets**: `.env` and `my_agent/.env` MUST remain in `.gitignore`. Only commit `.env.example` with placeholder values.
* **Never log or print `GEMINI_API_KEY`**: Do not echo environment variables into terminal logs, screenshots, or trace outputs.
* **Verify before pushing**: Run `git status` before any commit to confirm no `.env` file or `.venv/` directory is staged.
* **Key rotation**: If a real key is ever exposed, delete and rotate it immediately in Google AI Studio (`https://aistudio.google.com/`).
