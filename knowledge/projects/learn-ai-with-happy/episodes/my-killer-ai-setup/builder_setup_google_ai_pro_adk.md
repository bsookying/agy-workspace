---
okf_version: "0.2"
type: Script
title: "5 Steps to Set Up Google AI Pro for Building AI Agents"
description: "Plain-English, jargon-free verbatim spoken script (~9 min) for the @learnaiwithhappy Builder Setup episode launching the Google Agent Development from Scratch lab series."
tags: [google-ai-pro, okf, gemini-skills, gemini-notebook, notebooklm, antigravity-cli, antigravity-skills, nlm-mcp, google-ai-studio, google-adk, youtube-script]
status: refined-plain-english
---

# 5 Steps to Set Up Google AI Pro for Building AI Agents

* **Channel**: `@learnaiwithhappy`
* **Role in Series**: **Setup Episode** for the **Google Agent Development from Scratch** labs *(Prerequisite: separate video on installing GitHub + Antigravity CLI)*.
* **Target Runtime**: **~8:45–9:15** (clears the 8:00 YouTube mid-roll threshold naturally).

---

## Hook (`0:00–0:35`)

**[VISUAL: (1) Cluttered Desktop/Downloads with random `agent_test_v2_final.py`, `notes.txt`, `prompt_copy.docx` scattered everywhere → (2) messy project folders stuffed with random files → (3) one clean `agents/` folder holding `agent-1/`, `agent-2/`, `agent-3/`, each neatly organized with a `docs/` folder and runnable code]**

Look at most people's computer after a few weeks of messing around with AI. Random test files all over the Desktop, half-finished prompts lost in old browser tabs, and messy folders that nobody—not even your AI coding tool—can make sense of.

The missing piece that keeps your AI in order is a simple documentation format called **Open Knowledge Format—or OKF**—and in a minute I'll show you how pairing clean project folders with just a couple of plain Markdown files turns that chaos into organized agent projects you can actually put on GitHub to show off your skills.

In this series, we're taking your **Google AI Pro** subscription and using it to build **real, working AI agents from scratch**. Before we build our first agent in Lab 1, I'm going to walk you through the exact **five-step setup** we'll use for every lab—from turning a rough idea into a real plan, all the way to running your first live agent on your own computer.

Quick heads up: if you haven't set up GitHub or installed the Antigravity CLI yet, watch my quick install video linked in the description first, then come right back here.

---

## Step 1: Plan Your Agent With a Reusable Gemini Skill (`0:35–2:15`)

**[VISUAL: `gemini.google.com` → Skills manager (formerly Gems) → pasting `prompts/agent-planner-skill.md` → short Q&A demo → clicking "Export to Docs" to save in Google Drive]**

Every working agent starts with a solid plan—not guessing at code. In this step, we're creating a reusable **Skill** inside **Gemini** at `gemini.google.com` that prepares you to build any AI agent by asking you a series of focused questions and documenting everything needed for your **Agent Build Plan**. *(If you used Gemini before, you probably remember these as **Gems**—Google recently renamed them to **Skills**.)*

There are plenty of ways to build an AI agent. In this series, we're focused on leveraging **Google AI Studio** and **Google's Agent Development Kit**—and across the upcoming episodes, we'll show you how to build agents from the **command line**, inside the **Antigravity IDE**, and right from **Google AI Studio** itself. No matter which method you choose, starting with the same clear plan is what keeps your build on track.

I put the exact copy-paste prompt for our **Agent Planner Skill** in the repo linked below. Whenever you have an idea for an agent, you open this Skill and it interviews you like an experienced engineer—two or three questions at a time—across **six simple things**:

First, **the problem and the user**: who is this agent actually for, what annoying manual task are they doing today, and what does a real win look like?

Second, **inputs and outputs**: what goes into the agent—for example, a job posting link and your resume PDF—and what exact result comes back—like a clean one-page interview prep sheet instead of a random wall of text?

Third, **what the agent reads versus what the agent does**. People mix these up all the time. **Data sources** are things your agent *reads*, like PDFs, Google Docs, or a spreadsheet. **Tools** are actual Python functions your agent *runs*, like grabbing a webpage, looking up a database, or calling an API.

Fourth, **one agent or multiple agents**: ninety percent of great first versions should start as **one simple agent** with two to four focused tools—it's faster, cheaper, and way easier to debug. You only split into multiple agents when different jobs genuinely need different rules or permissions.

Fifth, **guardrails and failure modes**: thinking ahead about how agents actually break—like making up bad arguments, returning a confident wrong answer when a tool fails, getting tricked by hidden text inside a webpage, or getting stuck in a retry loop—and adding simple safety rules so a human approves risky actions.

And sixth, **how you know it's done**: writing down three exact test prompts—one normal test, one messy edge-case test, and one test where the agent should politely say no—so you can prove it actually works.

When the interview finishes, the Skill writes out a clean **Agent Build Plan**. Click **Export to Docs**, and it saves straight to your **Google Drive**.

---

## Step 2: Ground Your Plan With Data Sources in Gemini Notebook (`2:15–3:55`)

**[VISUAL: `notebook.google.com` → New notebook → clicking `+ Add sources` → (1) selecting Google Drive → Agent Build Plan doc, (2) selecting Website/Link → pasting `adk.dev` & `ai.google.dev/gemini-api/docs` → Studio panel: Activity 1 Mind Map click-a-node + Save to note, Activity 2 Reports, Activity 3 Audio Overview]**

Next, open **Gemini Notebook**—you probably know it by its older name, **NotebookLM**.

Before we write any code, we want to **ground** our notebook—which just means locking the AI onto our own trusted sources instead of letting it guess from random internet posts. That gives us three real wins:
* First, it stops the AI from guessing or mixing in outdated blog posts that break your code.
* Second, every answer comes with direct citations back to the exact line in your sources.
* And third, it lets you catch missing pieces in your plan in minutes instead of hours of debugging later.

Create a new notebook for your agent, and let's add **two exact data sources**:
* **Data Source One is your Agent Build Plan**, sitting right in your **Google Drive** from Step 1. Click **`+ Add sources`** on the left, choose **Google Drive**, and select your Build Plan document.
* **Data Source Two is Google's official documentation**—specifically the **Agent Development Kit** docs at `adk.dev` and the **Gemini API** docs at `ai.google.dev/gemini-api/docs`, both linked in the description below. Click **`+ Add sources`**, choose **Website**, and paste those URLs right in.

Once both sources are loaded, don't just stare at them—run these **three quick hands-on activities** in the Studio panel on the right:
1. **Activity One — Mind Map & Branch Drill-Down**: Instead of reading a hundred pages top to bottom, click **Mind Map**. It turns your Build Plan and the official ADK docs into a clickable visual tree. Click on one node—like **Tools** or **Guardrails**—and ask in the chat: *"Based on my Build Plan and the official ADK docs, what exact pattern should I use here, and am I missing any edge cases?"* When you get a cited answer, click **Save to note** to pin it.
2. **Activity Two — Technical Briefing (Reports)**: Click **Reports** to generate a clean technical summary merging your Build Plan with exact official ADK references.
3. **Activity Three — Learn on the Move (Audio Overview)**: Click **Audio Overview** to turn your own agent design into a five-minute walkthrough you can listen to away from your desk—awesome for locking the architecture into your head and explaining it in interviews.

---

## Step 3: Organize Your Folder, Connect NotebookLM, and Build Your First Antigravity Skill (`3:35–6:15`)

**[VISUAL: Clean `agents/my-first-agent/` folder tree (`docs/index.md`, `docs/log.md`, `AGENTS.md`, `.gitignore`) → terminal running the 4 `nlm` commands → `skills/adk-agent-bootstrap/SKILL.md` walkthrough → opening `agy` and running the skill]**

Now let's set up your computer so your coding AI stays fast, organized, and stops burning through your quota.

First, **clean project folders paired with Open Knowledge Format—or OKF**. Don't let the name sound fancy; OKF is just a simple Markdown documentation format—structured headers plus an `index.md` map and a `log.md` journal—so your coding AI can find exact context fast without digging through every file. Each agent gets its own clean folder with four small files:
* **`docs/index.md`** — a short table of contents so your coding AI reads only the files it needs instead of digging through your whole computer.
* **`docs/log.md`** — a simple running journal of what you built today so when you come back tomorrow, your AI reads the top of that file and knows exactly where you left off.
* **`AGENTS.md`** — rules for just this project, like how to run tests, kept separate from your personal global settings in `~/.gemini/GEMINI.md`.
* And **`.gitignore`** blocking your `.env` file on day one—so your private API keys never get uploaded to GitHub by mistake.

Second, let's connect your **Gemini Notebook** straight to **Antigravity CLI** so you never have to copy and paste from the browser. We use a free community tool called **`nlm`** (`notebooklm-mcp-cli`). You don't even have to leave Antigravity to set it up—just type an exclamation mark (**`!`**) in your `agy` prompt to run shell commands directly, one step at a time:

```text
!pip install notebooklm-mcp-cli
!nlm setup add antigravity
!nlm login
!nlm login --check
!nlm notebook list
```

Here is what to expect as you run those:
* **`!pip install notebooklm-mcp-cli`** installs the tool.
* **`!nlm setup add antigravity`** wires it into your Antigravity configuration automatically.
* **`!nlm login`** is the one interactive step—a Chrome browser window will pop open automatically. Sign into your Google account just like normal and wait a few seconds; don't close the window early. Once it saves your session, you'll see a confirmation back in your terminal.
* Finally, run **`!nlm login --check`** and **`!nlm notebook list`**. When you see your actual Gemini Notebooks listed right there in the terminal, you know the connection is live.

You can also run **`!nlm --ai`** to print the full command guide so Antigravity knows the exact syntax without guessing. One quick note: `nlm` is a community-built tool that uses your browser login, not an official Google enterprise API—so never upload private company secrets to consumer notebooks, and keep the `--confirm` safety checks on.

Third—instead of typing the same long setup instructions every time you start a new agent—let's **build your first reusable Antigravity Skill** at `~/.gemini/antigravity-cli/skills/adk-agent-bootstrap/SKILL.md`.

An Antigravity Skill is just a plain Markdown file with three parts:
* A short header at the top with a **name** and **description**, so Antigravity automatically knows when to use it.
* **Safety rules**: never commit `.env`, always check your Gemini Notebook for real ADK code instead of guessing, and show you the plan before editing files.
* **Your repeatable checklist**: pull your Build Plan from Gemini Notebook, create the `docs/` files, set up the agent folder and tests, and walk you through verifying it works.

Look how clean that is: your **Gemini Skill** in the browser helps you *plan* every agent consistently, and your **Antigravity Skill** in the terminal helps you *build* every agent consistently. Open `agy` in any empty folder, name your notebook in one sentence, and remember—your Google AI Pro plan gives you both **Gemini** and **Claude** models inside Antigravity on separate quota pools, plus `/antigravity-guide`, `/context`, and `/compact` whenever you need them.

---

## Step 4: Test Prompts & Grab Your API Key in Google AI Studio (`6:30–7:45`)

**[VISUAL: `aistudio.google.com` → Playground + System instructions drawer on right → clicking Get API key icon bottom-left → Create API key dialog → opening local `.env` file and pasting `GEMINI_API_KEY` → running `!git status` inside `agy` confirming `.env` is ignored]**

Next, open **Google AI Studio** at `aistudio.google.com`.

AI Studio is your quick testing sandbox in the browser. Before writing Python, you can pick a Gemini model on the right, open **System instructions** to test how you want your agent to behave, and try out prompts right away.

When you're ready to connect your local code to **Google AI Studio**, follow these exact steps:
1. Click the **Get API key** icon in the bottom-left corner of Google AI Studio.
2. Click **Create API key**, select or create a Google Cloud project if it prompts you, and copy the key it generates.
3. Open the **`.env`** file inside your project folder and paste this single line—replacing the placeholder with your real key:

```env
GEMINI_API_KEY="paste_your_api_key_here"
```

4. Back in your `agy` terminal, run **`!git status`** and verify that **`.env` does NOT show up** as a tracked file—meaning `.gitignore` is doing its job.

Now, one honest security note before we move on: pasting an API key straight into a local `.env` file is the fastest way to get learning on your own machine, **but it is not best security practice for real production apps**. To keep things clean and safe:
* Never screenshot or paste your real key into a chat or commit—only commit a blank **`.env.example`** template to GitHub.
* If you ever accidentally leak a key, go right back to **Get API key** in Google AI Studio and **delete and rotate it** immediately.
* When you graduate from local labs to real production deployments, move keys out of plaintext `.env` files and into your OS keychain or a cloud secret manager.

---

## Step 5: Install Google ADK, Build Your Starter Agent & Verify Everything Works (`7:45–9:25`)

**[VISUAL: Inside `agy` terminal running `!python -m venv .venv` → `!.venv\Scripts\pip install google-adk` → `!.venv\Scripts\adk create my_agent` → opening `my_agent/agent.py` showing Python tool + `root_agent` → running `!.venv\Scripts\adk run my_agent` → launching `!.venv\Scripts\adk web` and opening `http://127.0.0.1:8000` in browser showing live chat + real-time tool-call trace panel]**

In this final step, we're not just installing a library—we are **proving that your entire agent development setup works end to end**. Here is what we're going to do: install Google's free, open-source **Agent Development Kit** (`google-adk`), generate a real starter agent, wire in the Google AI Studio API key from Step 4, and run a live test.

Remember, there are several ways to build AI agents—and we'll explore the other methods like the Antigravity IDE and Google AI Studio directly in upcoming episodes. Today we're locking in the code-first **Google ADK** foundation from the command line so you have a **100% verified, running AI agent** on your own machine, complete with a local browser dashboard where you can inspect every tool call in real time. Once you see that work, your agent development setup is ready for **Lab 1**.

Stay right inside your `agy` terminal and run these **`!`** commands one step at a time:

```text
!python -m venv .venv
!.venv\Scripts\pip install google-adk
!.venv\Scripts\adk create my_agent
```

Here is what each one does:
* **`!python -m venv .venv`** creates a clean, isolated Python environment inside your project folder so this agent's packages never clash with anything else on your computer.
* **`!.venv\Scripts\pip install google-adk`** installs Google's Agent Development Kit directly into that isolated environment.
* **`!.venv\Scripts\adk create my_agent`** scaffolds your starter agent folder with three files: `agent.py`, `__init__.py`, and `.env`.

Make sure your **`GEMINI_API_KEY`** from Step 4 is inside `my_agent\.env` (and still hidden by `.gitignore`), then open **`my_agent\agent.py`**. Look how readable it is: you write a normal Python function as a **tool**, describe what it does in plain English, and hand it to your main `root_agent` along with its instructions.

Now let's verify the whole setup live in two ways:
1. **Quick terminal check**: Run **`!.venv\Scripts\adk run my_agent`** to chat with your agent right inside the terminal and confirm your API key connects cleanly.
2. **Full visual trace check**: Run **`!.venv\Scripts\adk web`**. Expect a local server URL—usually **`http://127.0.0.1:8000`**—to appear in your terminal. Open that link in your browser, pick **`my_agent`** from the dropdown, and send a prompt that triggers your tool. Watch the **Trace Panel** light up with the exact tool call, inputs, and response in real time. *(When you're done inspecting, press `Ctrl+C` in the terminal to stop the local server.)*

When that trace panel lights up cleanly, congratulations—your entire Google AI Pro agent development setup is officially live and verified.

---

## Wrap-Up & Next Up: Lab 1 (`9:25–10:15`)

**[VISUAL: Split comparison plate — "Browser Sandbox Prototype (AI Studio)" vs. "Full Engineering Ownership (OKF + GitHub + ADK + Tests + Traces)" → Clean 5-step recap graphic → Lab 1 preview card]**

Now you might be asking: *wait, can't I just build an agent directly inside Google AI Studio?* Yes—you totally can, and Google AI Studio is awesome for fast browser prototyping. We'll actually show you that method in an upcoming episode.

The reason we set up this five-step method first is because **building locally with real engineering habits makes you a dramatically stronger agent builder**. Instead of an agent trapped in a browser sandbox, you own clean, version-controlled code on GitHub, real Python tools you can unit-test, proper API-key hygiene, real execution traces you can walk a teammate or hiring manager through—and reusable Skills that act like your own repeatable **CI/CD pipeline for agent development**, scaling cleanly across every project you build.

Look at the complete five-step agent development setup you now have ready on your machine:
1. Your **Gemini Skill** turns rough ideas into clear Build Plans in Google Drive.
2. **Gemini Notebook** combines your plan with Google's official docs.
3. Your organized folder, **`nlm` tool**, and **Antigravity Skill** keep every build consistent and grounded.
4. **Google AI Studio** gives you fast testing and your `GEMINI_API_KEY`.
5. And **Google's Agent Development Kit** runs and traces your live agent right in your browser.

Everything from today—both Skill templates, the folder guide, and all official Google doc links—is in the GitHub repo linked below. Push your clean setup to GitHub without `.env`, and I'll see you in **Lab 1**, where we build our first real portfolio agent from scratch. Grab a drink, and let's build!

---

## Official Documentation Links & Starter Resources (For Video Description)
1. **Starter Repo (Gemini Agent Planner Skill + Antigravity Bootstrap Skill + Guides)**: `https://github.com/bsookying/learn-ai-with-happy`
2. **Google Agent Development Kit (ADK) Docs**: `https://google.github.io/adk-docs/` · `https://adk.dev`
3. **Google AI Studio & Gemini API Docs**: `https://ai.google.dev/gemini-api/docs`
4. **Google Antigravity Docs & Skills Lab**: `https://antigravity.google/docs/projects/` · `https://www.skills.google/focuses/163036`
5. **Gemini Notebook (formerly NotebookLM) Help Center**: `https://support.google.com/gemininotebook/`
6. **Community `nlm` Gemini Notebook CLI & MCP Bridge**: `https://github.com/jacob-bd/gemini-notebook-mcp-cli`
