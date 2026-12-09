---
okf_version: "0.2"
type: Architecture
title: "Google ADK Starter Agent Architecture"
description: Defines the single-agent Google ADK layout, pure-Python tool contracts, security guardrails, and 3-test Definition of Done for the Step 5 starter project.
resource: my_agent/agent.py
tags: [google-adk, gemini, python, agents, tools, okf]
status: stable
---

# Google ADK Starter Agent Architecture

## 1. Purpose
`google-adk-starter` is a minimal, portfolio-ready **Google Agent Development Kit (`google-adk`)** starter repository designed to accompany Step 5 of *5 Steps to Set Up Google AI Pro for Building AI Agents*. It proves an end-to-end local agent workflow: isolated Python environment, secret hygiene, `$0` unit-tested Python tools, CLI execution (`adk run`), and visual tool-call inspection in `adk web` (`http://127.0.0.1:8000`).

---

## 2. Inputs & Outputs

| Boundary | Format | Description |
| :--- | :--- | :--- |
| **User Prompt (Input)** | Natural language string | Sent via `adk run my_agent` (CLI) or `adk web` (browser chat UI at `127.0.0.1:8000`). |
| **Configuration (Input)** | `my_agent/.env` (`GEMINI_API_KEY`) | Loaded at runtime by Google ADK; never committed to Git. |
| **Tool Calls (Internal)** | Strongly-typed Python function calls | ADK translates the Gemini model's function-call JSON into calls to `my_agent/tools.py`. |
| **Tool Result (Internal)** | `dict[str, Any]` | Always includes `"status": "success"` or `"status": "error"` (with `"message"` on error). |
| **Agent Response & Trace (Output)** | Natural language + live ADK Trace Panel | Grounded response returned to the user, plus structured tool input/output spans in `adk web`. |

---

## 3. Module Layout

```text
google-adk-starter/
├── .gitignore              # Blocks .env, my_agent/.env, .venv/, caches
├── .env.example            # Safe placeholder template (zero real secrets)
├── requirements.txt        # google-adk, python-dotenv, pytest
├── AGENTS.md               # Agent rules, verification commands, OPSEC guardrails
├── README.md               # Step 5 quickstart & live trace walkthrough
├── docs/
│   ├── index.md            # OKF progressive disclosure map
│   ├── architecture.md     # This document
│   └── log.md              # Reverse-chronological change log
├── my_agent/
│   ├── __init__.py         # Exports `agent` module for ADK discovery
│   ├── tools.py            # Pure-Python tools (zero ADK runtime import dependency)
│   └── agent.py            # Defines `root_agent` using `gemini-flash-latest`
└── tests/
    └── test_tools.py       # $0 unit tests (pytest & stdlib unittest compatible)
```

### Why `tools.py` Is Decoupled from `agent.py`
Keeping pure Python tool functions in `my_agent/tools.py` allows `pytest` (and `python -m unittest`) to import and verify every tool deterministically at `$0` — without needing a live `GEMINI_API_KEY`, network access, or even `google-adk` installed yet.

---

## 4. Python Tool Contracts (`my_agent/tools.py`)

### 4.1 `check_agent_readiness(project_name: str, has_env_gitignored: bool, has_okf_docs: bool) -> dict[str, Any]`
* **Purpose**: Audits whether a local AI agent project meets baseline engineering readiness (valid project name, `.env` ignored by Git, and OKF `docs/` present).
* **Validation**:
  * `project_name` must be a non-empty, non-whitespace string.
  * `has_env_gitignored` and `has_okf_docs` must be explicit booleans (`bool`).
* **Success Return**:
  ```json
  {
    "status": "success",
    "project_name": "google-adk-starter",
    "ready": true,
    "score": "2/2",
    "missing_checks": [],
    "recommendation": "All baseline checks passed. You are ready to run `adk web` and inspect live traces."
  }
  ```
* **Error Return**:
  ```json
  {
    "status": "error",
    "message": "project_name must be a non-empty string."
  }
  ```

### 4.2 `get_current_utc_time(city: str) -> dict[str, Any]`
* **Purpose**: Returns the current UTC timestamp (ISO-8601) tagged with the requested city so users can immediately see a real-time tool invocation in the `adk web` Trace Panel.
* **Validation**:
  * `city` must be a non-empty, non-whitespace string.
* **Success Return**:
  ```json
  {
    "status": "success",
    "city": "Tokyo",
    "utc_time_iso": "2026-11-28T07:36:00Z",
    "note": "Returned in UTC (Coordinated Universal Time)."
  }
  ```
* **Error Return**:
  ```json
  {
    "status": "error",
    "message": "city must be a non-empty string."
  }
  ```

---

## 5. Security & Reliability Guardrails
1. **No Hardcoded Secrets**: API keys live strictly in local, gitignored `.env` / `my_agent/.env` files. Only `.env.example` is tracked.
2. **No Silent Failures**: Every tool validates inputs and returns an explicit `{"status": "error", "message": ...}` dictionary instead of raising unhandled exceptions or returning `None`.
3. **Deterministic Local Verification**: Tool logic is tested locally before calling paid or rate-limited LLM endpoints.
4. **Scoped Agent Instructions**: `root_agent` is instructed to use its registered tools for readiness checks and UTC time lookups, report tool errors transparently, and never ask users to paste secrets into chat.

---

## 6. Definition of Done (3-Test Standard)
A change to `my_agent/tools.py` is only complete when `tests/test_tools.py` passes all three categories:
1. **Happy Path**: Valid inputs return `status == "success"` with complete, well-typed fields.
2. **Edge Case**: Empty strings, whitespace-only strings, and padded strings are handled cleanly without crashing.
3. **Error Return Format**: Invalid inputs return a dictionary containing `"status": "error"` and a non-empty human-readable `"message"`.
