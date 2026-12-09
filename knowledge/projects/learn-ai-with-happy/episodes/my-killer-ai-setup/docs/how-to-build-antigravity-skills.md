---
okf_version: "0.2"
type: Guide
title: "How to Build Reusable Antigravity Skills (OKF-Ready)"
description: "Hands-on guide explaining what Antigravity Skills are, how SKILL.md works, how to create your first adk-agent-bootstrap skill, and how to reuse skills across future AI agent projects."
tags: [antigravity-cli, skills, okf, google-adk, nlm, workflow, learn-ai-with-happy]
status: active
---

# How to Build Reusable Antigravity Skills (`SKILL.md`)

## Why Skills Matter
Every time you start a new AI agent project, you could re-type the same 15-line setup prompt (*"query my Gemini Notebook, create OKF docs, add `.gitignore`, scaffold `google-adk`, add `pytest`..."*)—or you can **package that entire workflow once into an Antigravity Skill**.

Think of the symmetry across your Google AI Pro stack:
* **Gemini Skill *(formerly Gem)*** in `gemini.google.com` = Your reusable **Browser Planning Architect** (`prompts/agent-planner-skill.md`).
* **Antigravity Skill (`SKILL.md`)** in `agy` = Your reusable **Terminal Builder Architect** (`skills/adk-agent-bootstrap/SKILL.md`).

---

## Anatomy of an Antigravity Skill (`SKILL.md`)

Every Skill is simply a folder containing a **`SKILL.md`** file with **3 clean parts**:

1. **YAML Frontmatter (The Auto-Trigger)**
   ```yaml
   ---
   name: adk-agent-bootstrap
   description: >-
     Bootstrap a new, OKF-documented Google ADK project from a Gemini Notebook
     Agent Build Plan. Activate when the user asks to start or scaffold a new
     ADK agent project.
   okf_version: "0.2"
   ---
   ```
   Antigravity scans every installed Skill's `name` and `description` automatically—it only loads the full instructions when your request matches, saving context tokens.

2. **Mandatory Guardrails**
   Explicit rules the agent must never break (e.g., never commit `.env`, always query Gemini Notebook via `nlm` before guessing ADK syntax, always `/plan` before editing code).

3. **Step-by-Step Repeatable Workflow**
   Clear numbered steps (Pull from Notebook → Create OKF `docs/` + `AGENTS.md` → Scaffold `google-adk` + `pytest` → Verify 3-test Definition of Done in `adk web`).

---

## Where to Install Your Skill for Global Reuse

Copy the skill folder into your global Antigravity skills directory so it works in **every future project**:

```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force "$HOME\.gemini\antigravity-cli\skills\adk-agent-bootstrap"
Copy-Item ".\applied-ai-engineering\my-killer-ai-setup\skills\adk-agent-bootstrap\SKILL.md" "$HOME\.gemini\antigravity-cli\skills\adk-agent-bootstrap\SKILL.md"
```

*(macOS / Linux: copy to `~/.gemini/antigravity-cli/skills/adk-agent-bootstrap/SKILL.md`.)*

---

## How to Apply It on Any Future Agent Project

1. Create a fresh folder inside your `agents/` directory and open `agy`.
2. Type one short sentence:
   > *"Bootstrap a new Google ADK agent from my Gemini Notebook called `Job Prep Agent`."*
3. Antigravity automatically activates `adk-agent-bootstrap`, pulls your Drive Build Plan + official ADK docs via `nlm`, builds your OKF `docs/` bundle, scaffolds `google-adk` + `pytest`, and walks you straight to `adk web` verification.
