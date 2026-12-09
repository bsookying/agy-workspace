---
okf_version: "0.2"
type: Applied Lab
title: "Lab 01: Why I Stopped Letting AI Edit Code First (The /plan Workflow)"
description: Starter lab demonstrating plan-first multi-file changes with an explicit verification gate.
tags: [learn-ai-with-happy, plan-workflow, lab-01]
---

# Lab 01: Plan Before Code (`/plan` + Verification Gate)

* **Track**: `agentic-engineering`
* **Video**: `@learnAIwithHappy` — *Coming Soon*
* **Capability**: Plan-first execution (`/plan`) + automated verification before finishing
* **Estimated Time**: `15 minutes`
* **Prerequisites**: `git`, Antigravity CLI / Cursor / Claude Code

---

## 1. The Problem
When you ask an AI agent to refactor or merge across multiple files directly, it often starts editing before understanding hidden dependencies, breaks working code, and forces you to untangle a messy diff.

## 2. The Exact Prompt Pattern
Point your AI agent at any real repository where you need a multi-file change and start with `/plan`:

```text
/plan Inspect the repo and current git status first. Propose an atomic step-by-step plan listing every file you will touch, potential risks/conflicts, and the exact verification command you will run to prove nothing broke. Wait for my approval before editing any files.
```

## 3. What to Watch Under the Hood
* **Read-before-write discipline**: The agent reads real files and git history instead of guessing.
* **Risk surfacing**: Conflicts, missing tests, or hidden assumptions appear in a 1-page plan *before* your working tree gets dirty.
* **Explicit finish line**: You agree on a concrete pass/fail test command up front.

## 4. Verification Gate
* Plan reviewed and approved before any file edit.
* Target build / test command exits with code `0` after execution.
* Clean `git diff --stat` matching only the files listed in the approved plan.
