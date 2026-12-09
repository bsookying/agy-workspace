# Google ADK Starter (`google-adk-starter`)

A clean, runnable, OKF-documented **Google Agent Development Kit (`google-adk`)** starter project for **Step 5** of *5 Steps to Set Up Google AI Pro for Building AI Agents*.

Clone this folder, drop in your Google AI Studio `GEMINI_API_KEY`, run `$0` unit tests on your Python tools, and launch **`adk web`** at `http://127.0.0.1:8000` to watch real-time tool calls light up in the **Trace Panel**.

---

## Project Structure

```text
google-adk-starter/
├── .gitignore              # Keeps .env, my_agent/.env, .venv/, and caches out of Git
├── .env.example            # Safe placeholder template (zero real secrets)
├── requirements.txt        # google-adk, python-dotenv, pytest
├── AGENTS.md               # Coding agent rules, test commands, and security guardrails
├── docs/
│   ├── index.md            # OKF v0.2 progressive disclosure map
│   ├── architecture.md     # Inputs/outputs, tool contracts, guardrails, 3-test DoD
│   └── log.md              # Reverse-chronological session log
├── my_agent/
│   ├── __init__.py         # Exposes `agent` for ADK discovery
│   ├── tools.py            # Pure-Python tools (`check_agent_readiness`, `get_current_utc_time`)
│   └── agent.py            # `root_agent` configured with `model="gemini-flash-latest"`
└── tests/
    └── test_tools.py       # $0 unit tests (pytest + stdlib unittest compatible)
```

---

## Step 5 Quickstart (Windows / Antigravity `agy` Terminal)

> **Tip**: Inside the Antigravity CLI (`agy`), prefix shell commands with `!` (shown below). If you are in a normal PowerShell window, run the same commands without the leading `!`.

### 1. Create an isolated Python environment & install Google ADK
```text
!python -m venv .venv
!.venv\Scripts\pip install google-adk
!.venv\Scripts\pip install -r requirements.txt
```

### 2. Add your Google AI Studio API key (never commit `.env`)
Copy `.env.example` to `my_agent\.env` and paste your key from [Google AI Studio](https://aistudio.google.com/):

```env
GEMINI_API_KEY="paste_your_api_key_here"
```

Verify `.env` is ignored by Git:
```text
!git status
```
Confirm that neither `.env` nor `my_agent/.env` appears as an untracked file.

### 3. Run the `$0` Python tool unit tests
Because `my_agent/tools.py` is pure Python, you can test every tool locally without spending API quota:
```text
!.venv\Scripts\pytest tests/test_tools.py -v
```

### 4. Quick terminal verification (`adk run`)
```text
!.venv\Scripts\adk run my_agent
```

### 5. Launch the visual dashboard & Trace Panel (`adk web`)
```text
!.venv\Scripts\adk web
```
1. Open **`http://127.0.0.1:8000`** in your browser.
2. Select **`my_agent`** in the top-left dropdown.
3. Try one of these prompts to trigger live tool calls in the **Trace Panel**:
   * *"Check readiness for my project `lab-01-agent` — `.env` is gitignored and OKF docs are ready."*
   * *"What is the current UTC time in Tokyo?"*
4. Press `Ctrl+C` in the terminal when finished to stop the local server.

---

## macOS / Linux Equivalent Commands

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example my_agent/.env   # then paste your GEMINI_API_KEY
.venv/bin/pytest tests/test_tools.py -v
.venv/bin/adk run my_agent
.venv/bin/adk web
```

---

## Security & Hygiene Checklist
* Never commit `.env` or `my_agent/.env` — only `.env.example` belongs in Git.
* Never paste real API keys into chat prompts, screenshots, or GitHub issues.
* If a key is ever leaked, delete and rotate it immediately in **Google AI Studio → Get API key**.
* Read [`docs/architecture.md`](docs/architecture.md) and [`AGENTS.md`](AGENTS.md) before extending the starter agent.
