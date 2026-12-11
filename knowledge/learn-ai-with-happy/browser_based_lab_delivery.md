---
okf_version: "0.2"
type: Architecture Note
title: "Zero-Install Browser Delivery for Lab Videos (Colab, Codespaces & Cloud Shell)"
description: Decision matrix and future implementation plan for simplifying viewer setup across Python/AI labs and multi-container security/network labs without local Podman/Docker friction.
tags: [learn-ai-with-happy, google-colab, github-codespaces, google-cloud-shell, killercoda, podman, docker-compose, lab-delivery, okf]
timestamp: 2026-12-10T21:07:00-08:00
status: planned
---

# Zero-Install Browser Delivery for Lab Videos

## 1. Problem Statement
Local lab setup (installing Podman/Docker, WSL2, handling Windows UAC prompts, Apple Silicon `arm64` emulation quirks, or corporate laptop restrictions) is the #1 friction point for viewers following along with `@learnAIwithHappy` and `ai-bootcamp` lab videos.

The goal is a **"click one link in the browser → lab boots automatically"** viewer experience, matched to the right tool for each lab type.

---

## 2. Platform Decision Matrix (Right Tool per Lab Type)

| Platform | Best Fit | Free Tier | Launch UX | Notes & Guardrails |
| :--- | :--- | :--- | :--- | :--- |
| **Google Colab** | Python, Gemini API / `google-adk`, `ai-bootcamp` beginner labs, security telemetry & log analysis (`LogSimv2` / Caldera JSONL/CSV), free GPU demos | Free CPU + quota-limited GPU/TPU (expanded Gemini assistance with Google AI Pro) | 1-click **"Open in Colab"** badge from GitHub `.ipynb` | **Do not force** for multi-container Podman/Docker labs or local MCP/IDE workflows. Use Colab Secrets (`userdata.get(...)`) so API keys never appear on screen. |
| **GitHub Codespaces** *(Top Pick for Containers)* | Multi-container & network labs (`mastering-caldera` Tier 1, `GoCortex Broken Bank`, `LogSimv2`) | **120 core-hours/mo** (60 hrs on 2-core / 30 hrs on 4-core) + 15 GB storage on free GitHub accounts | 1-click **"Open in GitHub Codespaces"** badge via `.devcontainer/devcontainer.json` + `compose.yml` | Runs native `linux/amd64` Linux VM (eliminates Windows WSL2 & Apple Silicon `arm64` emulation issues). Auto-forwards `:8888` (Caldera UI) and `:7681` (`ttyd` Victim Terminal) to private HTTPS URLs. |
| **Google Cloud Shell** | Container labs when staying 100% inside the **Google ecosystem** | Free with any Google account (5 GB persistent home dir, Docker pre-installed) | 1-click **"Open in Cloud Shell"** button in GitHub README | Includes built-in **Web Preview** for forwarded ports. Tighter RAM/disk limits than Codespaces; viewers must accept GCP terms once. |
| **Killercoda** | Short, guided interactive browser scenarios (~1 hr) | Free for public scenarios | Direct browser link (minimal account friction) | Built-in split-screen instructions + live terminal + web tabs, with optional automated flag verification (good fit for Caldera's 22 flags). |

---

## 3. Recommended "Write Once, Run Everywhere" Pattern for Container Labs

Standardize each container lab repo (`mastering-caldera`, `gocortexbrokenbank`, etc.) around **two files**:

1. **`compose.yml`** — Defines all services (`caldera`, `caldera-victim`), isolated bridge network (`caldera-net`), and loopback port bindings (`127.0.0.1:8888`, `127.0.0.1:7681`).
   * Simplifies **local** runs to a single command: `podman compose up -d` or `docker compose up -d`.
2. **`.devcontainer/devcontainer.json`** — Uses `docker-in-docker`, runs `docker compose up -d` on startup, and auto-forwards `:8888` and `:7681` with friendly port labels.
   * Powers 1-click **GitHub Codespaces** directly from the public repo README.
3. *(Optional)* **Open in Google Cloud Shell** button pointing to the same repo & `compose.yml`.

### Safety & ToS Guardrails
* Bind all services strictly to internal bridge networks (`caldera-net`) and private/loopback forwarded ports.
* Never scan or target external IPs from Codespaces, Cloud Shell, or Colab.
* **Tier-2 Windows Eval VM + Sysmon** labs remain local-VM only (not suitable for browser container sandboxes).

---

## 4. Parked Action Items (When Ready to Publish Viewer Repos)
- [ ] Add `compose.yml` + `.devcontainer/devcontainer.json` + **"Open in Codespaces"** badge to `mastering-caldera` (and mirror to `learn-ai-with-happy/security-tools/mastering-caldera/`).
- [ ] Test **Google Cloud Shell** Web Preview with the same `compose.yml` as a secondary Google-ecosystem launch option.
- [ ] Add an **"Open in Colab"** companion notebook for `ai-bootcamp` and/or Caldera/LogSimv2 telemetry analysis.
