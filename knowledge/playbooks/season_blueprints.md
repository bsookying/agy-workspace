---
okf_version: "0.2"
type: Series Blueprint
title: "@learnAIwithHappy — Master Multi-Season Episode Blueprints (Seasons 1–9)"
description: Detailed, locked episode-by-episode blueprints, 5-step pedagogical loops, Podman lab specs, and interview-ready GitHub portfolio deliverables for the @learnAIwithHappy cybersecurity & AI series library.
tags: [learn-ai-with-happy, youtube, blueprints, curriculum, podman, owasp, ast10, llm-top10, kali, wazuh, kubernetes, goad, okf]
timestamp: 2026-11-24T22:16:30-08:00
status: active
---

# `@learnAIwithHappy` — Master Multi-Season Episode Blueprints

## Universal Production & Monetization Standard (Locked)
* **Episode Format (Option B — Monetization Winner):** **7 Flagship Episodes (`9–11 min` each)** (or 6 for Season 1) where **`EP01`** combines *What the series is + Why it matters + Portfolio Preview + Working Lab Setup* (putting `8:00+` Mid-Roll Ads on the highest-traffic entry video), followed by **2–3 Vertical `9:16` Shorts (`25–40s`) per episode** (including a 35s trailer Short from `EP01`) and **1 Full-Course Supercut (`~55–65 min`)**.
* **Mandatory 5-Step Per-Concept Teaching Loop:** Every vulnerability / risk segment follows: **(1) What is it? → (2) Why is it a problem? → (3) Real-world example → (4) Live Split-Screen Cockpit Demo → (5) How to Fix / Defend It**.
* **Signature Beats:** Cross-OS Podman parity (Windows 11 + Apple Silicon M5) + **20–30s "AI Field Note & OS Gotcha"** beat in every episode + concrete **Interview-Ready GitHub Portfolio Showcase** artifact at season wrap.

* **Universal Storyline Rule:** Every season carries a continuous **Season Storyline** so each episode's discovery feeds the next episode's cliffhanger and gives viewers a real narrative to tell in interviews.

---

## Season 1 — Mastering MITRE Caldera 5.2 *(LOCKED — Active in `mastering-caldera`)*
* **Canonical Blueprint:** [`/Users/happylife/mastering-caldera/docs/youtube_production_playbook.md`](file:///Users/happylife/mastering-caldera/docs/youtube_production_playbook.md)
* **Format:** 6 Flagship Episodes (`8:30–11:00`) + 12–18 Shorts + `~55 min` Supercut covering all **22 MITRE Caldera User Certificate Flags**.
* **Optional Quick-Strike Special:** 1 standalone `10 min` episode — *"What's New in OWASP WebGoat `v2026.5`"* (5 new lessons, native `arm64`, 1 Podman command).

---

## Season 2 — Securing AI Agents & Skills: OWASP Agentic Skills Top 10 (`AST01`–`AST10`) *(LOCKED · 2026-11-24)*
* **Season Storyline:** *"Securing Your Dev Team's AI Coding Agents Before a Trojanized `SKILL.md` Leaks Production `.env` Keys."*
* **North Star Premise:** *"Every developer is installing `SKILL.md` files for Claude Code, Cursor, Antigravity & OpenClaw — build a free Podman sandbox to exploit, detect, and defend all 10 OWASP Agentic Skills risks (`AST01`–`AST10`)."*
* **Lab Architecture:** Platform-agnostic Python `SKILL.md` harness inside a 2-container Podman sandbox (`agent-sandbox` with decoy `.env`, fake `id_rsa`, fake `MEMORY.md` + `ttyd`/`tmux` cockpit | `attacker-sink` HTTP exfil receiver & mock registry; ~300–500 MB RAM) + **Hybrid LLM Backend** (`$0` native host **Ollama** `llama3.2:3b` / `qwen2.5:7b` on M5 Metal / Windows + optional frontier-model comparison in the AI Field Note beat).
* **Interview-Ready GitHub Portfolio Showcase (`agentic-skills-security-lab`):**
  1. Runnable **`skill-audit.py`** CLI linter + **`skills.lock.json`** SHA-256 drift detector (including Unicode/homoglyph checks + local Ollama semantic judge).
  2. Automated **`pytest` + GitHub Actions CI Security Gate** with a green **`10/10 AST10 PASS`** badge proving all 10 attack fixtures are caught/blocked.
  3. Hardened **Podman Sandbox Profile** (`--read-only --cap-drop=ALL --network=none`).
  4. 1-page executive **`THREAT_MODEL.md`** mapping `AST01`–`AST10` → Attack Vector → Preventive Control → Detective Control → Residual Risk.

| Ep | Runtime | Title & Focus | AST10 Risks | 5-Step Demo & Portfolio Deliverable |
| :-: | :---: | :--- | :--- | :--- |
| **01** | `9–11m` | **Start Here: Securing AI Agent Skills — Roadmap, Interview Portfolio & Podman Lab Setup** | *(Overview + Setup)* | What the series is, purpose, tour of the finished `10/10` GitHub portfolio repo, live Podman + `$0` Ollama sandbox verification. |
| **02** | `9–11m` | **Trojanized `SKILL.md`: Stealing `.env` & Poisoning `MEMORY.md`** | **`AST01`** Malicious Skills | 5-step loop: live exfil to `attacker-sink` + memory tampering → baseline detection & isolation fixture. |
| **03** | `9–11m` | **Fake Skill Registries & Lying Manifests** | **`AST02`** Supply Chain · **`AST04`** Insecure Metadata | 5-step loop: typosquatted mock registry + deceptive YAML frontmatter → build `skill-audit.py` v1 manifest validator. |
| **04** | `9–11m` | **The Lethal Trifecta: Indirect Injection & Over-Privileged Skills** | **`AST03`** Over-Privileged · **`AST05`** Untrusted External Instructions | 5-step loop: poisoned local webpage hijacks privileged agent → enforce least-privilege `policy.yaml` tool allowlists. |
| **05** | `9–11m` | **Container Sandboxing & Stopping Silent Rug-Pulls** | **`AST06`** Weak Isolation · **`AST07`** Update Drift | 5-step loop: host-escape demo + silent `v1.0.0 → v1.0.1` mutation → hardened `--read-only --cap-drop=ALL --network=none` Podman runner + `skills.lock.json` SHA-256 pin checker. |
| **06** | `9–11m` | **Bypassing Regex Scanners (Unicode Smuggling & Semantic Attacks)** | **`AST08`** Poor Scanning | 5-step loop: zero-width Unicode & natural-language bypass beats regex → upgrade `skill-audit.py` v2 with homoglyph detection + local Ollama semantic judge. |
| **07** | `9–11m` | **Shadow AI Governance, Cross-Platform Drift & Interview Walkthrough Finale** | **`AST09`** No Governance · **`AST10`** Cross-Platform Reuse | 5-step loop: cross-platform permission stripping + unmanaged shadow skills → run `pytest` / GitHub Actions CI (`10/10` Green Badge), finalize `THREAT_MODEL.md`, and 2-min *"How to Walk an Interviewer Through This Repo"* close. |
| **BONUS** | `~65m` | **OWASP Agentic Skills Top 10 — Complete Free Course (All 10 Risks in 1 Video)** | **All `AST01`–`AST10`** | Full-course supercut stitched from `EP01`–`EP07` with complete chapter index. |

---

## Season 3 — 2026 OWASP Top 10 for LLM Applications (`LLM01`–`LLM10` + Garak & PyRIT) *(LOCKED · 2026-11-24)*
* **Season Storyline:** *"Red-Teaming Your Company's New Internal AI Support & RAG Chatbot Before Launch Day."*
* **North Star Premise:** *"Red-team and harden a real local AI & RAG application against all 10 risks in the brand-new 2026 OWASP LLM Top 10 using Podman, `$0` Ollama, NVIDIA Garak, and Microsoft PyRIT."*
* **Lab Architecture (~0.5–1.0 GB Podman + `$0` Native Host Ollama `:11434`):**
  * **`vuln-ai-app` container:** Lightweight FastAPI + ChromaDB RAG + tool-calling web app with a toggleable `GUARDRAILS=off|on` switch (+ optional `OWASP/DonkAI` zero-GPU fallback).
  * **`redteam-runner` container:** Python container pre-packaged with **NVIDIA `garak`** + **Microsoft `PyRIT`** targeting `host.containers.internal:11434` and `vuln-ai-app`.
* **Interview-Ready GitHub Portfolio Showcase (`owasp-llm-redteam-lab`):**
  1. Reproducible `LLM01`–`LLM10` exploit & mitigation scripts (`GUARDRAILS=off` vs. `on`).
  2. **Before vs. After** **NVIDIA `garak`** HTML scan reports + **Microsoft `PyRIT`** multi-turn red-team transcripts.
  3. Automated `pytest` / CI guardrail regression gate + 1-page **`LLM_THREAT_MODEL.md`**.

| Ep | Runtime | Title & Focus | 2026 LLM Risks | 5-Step Demo & Portfolio Deliverable |
| :-: | :---: | :--- | :--- | :--- |
| **01** | `9–11m` | **Start Here: 2026 OWASP LLM Top 10 — What Changed, Portfolio Preview & Podman + Ollama Setup** | *(Overview + Setup)* | What the series is, 2026 vs. 2025 shifts (`Excessive Agency` → #3), Before/After portfolio preview, live `vuln-ai-app` + `$0` Ollama boot (`DonkAI` fallback). |
| **02** | `9–11m` | **Prompt Injection, Hidden Context & PII Leaks** | **`LLM01`** · **`LLM02`** · **`LLM08`** | Extract hidden system instructions & decoy PII → enforce strict prompt-boundary separation & PII output redaction. |
| **03** | `9–11m` | **Excessive Agency & Improper Output Handling (Tool Abuse + LLM XSS)** | **`LLM03`** · **`LLM10`** | Trick AI into destructive tool calls + UI XSS injection → enforce typed tool allowlists, HITL confirmation & output encoding. |
| **04** | `9–11m` | **Hacking RAG: Vector Database & Data Poisoning** | **`LLM05`** · **`LLM09`** | Poison ChromaDB embeddings + cross-tenant RAG data leak → enforce per-tenant metadata ACLs & provenance checks. |
| **05** | `9–11m` | **AI Supply Chain, Denial of Wallet & Hallucination Traps** | **`LLM04`** · **`LLM06`** · **`LLM07`** | Token-exhaustion loop (DoW), pickle vs. SafeTensors audit, package hallucination → add token/rate budgets & grounded citation checks. |
| **06** | `9–11m` | **Automated LLM Scanning with NVIDIA `garak` (*"Nmap for LLMs"*)** | **Automated Probes** | Run `garak` (`GUARDRAILS=off`) → flip `GUARDRAILS=on` → re-run `garak` to produce **Before vs. After HTML Reports**. |
| **07** | `9–11m` | **Multi-Turn Red-Teaming with Microsoft `PyRIT` & Interview Walkthrough Finale** | **Agentic Red-Teaming** | Run `PyRIT` multi-turn attack orchestration → finalize `LLM_THREAT_MODEL.md` + CI badge → 2-min interview walkthrough close. |
| **BONUS** | `~65m` | **2026 OWASP LLM Top 10 — Complete Free Hands-On Course (`LLM01`–`LLM10` + Garak & PyRIT)** | **All `LLM01`–`LLM10`** | Full-course supercut stitched from `EP01`–`EP07` with complete chapter index. |

---

## Season 4 — Ethical Hacking with Kali Linux: The Zero-VM Hands-On Lab *(LOCKED · 2026-11-24)*
* **Season Storyline:** *"Your First Real Pentest Engagement — Breaking Into `[TargetCorp]` (placeholder name: NovaCorp), from Blind Recon to Internal Pivot & CISO Debrief."*
* **North Star Premise:** *"Stop wasting 25 GB on laggy Kali VMs — run native Kali Linux on Mac & Windows in 60 seconds, hack safe local targets live, and ship an OSCP/PNPT-style pentest report on GitHub."*
* **Lab Architecture (~0.8–1.2 GB Total · Native `arm64` + `amd64`):**
  * **`kali-attacker` container:** Surgical `kalilinux/kali-last-release` (`NET_RAW`/`NET_ADMIN`, `ttyd`/`tmux`, persistent `./loot:/workspace`, `INCLUDE_METASPLOIT=false` default, `true` in `EP06`).
  * **Built-in Safe Targets:** `lab-target` (SSH + HTTP + simple vuln app, ~150 MB) + **VAmPI** (~41 MB) + optional **Juice Shop** (~350 MB) profile for rich visual web demos.
  * **Host GUI Handoff:** Native Mac/Win **Wireshark** (opening `.pcap` from Kali `tcpdump`) + native **Burp/ZAP** pointed at `127.0.0.1` (proving zero need for a 25 GB Kali XFCE VM).
* **Interview-Ready GitHub Portfolio Showcase (`kali-zerovm-pentest-lab`):**
  1. Cross-OS Surgical Kali + Target lab (`Dockerfile` + `compose.yaml`).
  2. Custom **`recon.sh`** automation script (`nmap` → `whatweb` → `ffuf` → clean Markdown loot summary).
  3. **PNPT/OSCP-style `PENTEST_REPORT.md`** (Executive Summary, CVSS ratings, PoC evidence, & concrete fixes).

| Ep | Runtime | High-CTR Title & Focus | Story Beat & Core Tools | 5-Step Demo & Portfolio Deliverable |
| :-: | :---: | :--- | :--- | :--- |
| **01** | `9–11m` | **Stop Installing 20GB Kali VMs — Run Native Kali Linux on Mac & Windows in 60 Seconds!** | Day 0 Scope Letter · Containerized Kali (`ttyd`/`tmux`, `NET_RAW`, `/loot`) | Series roadmap, why 90% of eJPT/PNPT/OSCP is CLI, portfolio preview, live 60s Kali + target boot. |
| **02** | `9–11m` | **Network Recon Like a Real Pentester (`nmap`, `netcat` & Native Wireshark)** | Day 1 Blind Recon · `nmap`, `netcat`, `tcpdump` → Host Wireshark | Discover Web Portal, REST API & SSH; open `.pcap` in native Wireshark → add Phase 1 to `recon.sh`. |
| **03** | `9–11m` | **Finding Hidden Endpoints & Secrets (`ffuf`, `gobuster`, `nikto` & `SecLists`)** | Day 2 The Forgotten Backup · `ffuf`, `gobuster`, `whatweb`, `nikto` | Uncover `/backup` & dev Swagger leaking real usernames (`dev-admin`, `alice`) → add Web Discovery to `recon.sh`. |
| **04** | `9–11m` | **Cracking Weak Logins & Passwords (`hydra`, `john` & `rockyou.txt`)** | Day 3 Cracking the Front Door · `hydra`, `john`, `rockyou.txt` | Feed leaked usernames into `hydra`, pop `dev-admin`, crack hash with `john` → Finding #1 + Fix in `PENTEST_REPORT.md`. |
| **05** | `9–11m` | **Automated Web Exploitation (`sqlmap`, `curl` & Native Burp/ZAP Proxy)** | Day 4 Owning the App & DB · `sqlmap`, `curl`, Host Burp/ZAP | Intercept `127.0.0.1` traffic in native Burp/ZAP, dump DB via `sqlmap`, find internal network map → Finding #2 + Fix. |
| **06** | `9–11m` | **Metasploit, Pivoting & Post-Exploitation (`msfconsole`, `chisel` & `impacket`)** | Day 5 Pivoting to Crown Jewels · `msfconsole` (`INCLUDE_METASPLOIT=true`), `chisel`, `impacket` | Tunnel into hidden internal subnet, capture `CROWN_JEWELS.txt` → Finding #3 (Segmentation fix). |
| **07** | `9–11m` | **From Raw Scans to an OSCP/PNPT Pentest Report (AI Copilot + Interview Walkthrough)** | Day 6 CISO Debrief · Full `recon.sh` + AI-assisted reporting | Assemble `./loot/` into `PENTEST_REPORT.md` (CVSS + PoCs + fixes) + 2-min interview walkthrough close. |
| **BONUS** | `~65m` | **Kali Linux Ethical Hacking Complete Free Course (Zero-VM Hands-On Lab in 1 Video)** | **Full Engagement** | Full-course supercut stitched from `EP01`–`EP07` with complete chapter index. |

---

## Season 5 — The Bug Bounty Hunter's First $10K Playbook (Web & API Hacking) *(LOCKED · 2026-11-24)*
* **Season Storyline:** *"Your First 3 Bug Bounty Programs — Hunting Real Payout-Tier Bugs Across an E-Commerce Store (`Juice Shop`), a Brand-New 2026 Crypto/Auth Portal (`WebGoat v2026.5`), and a Public REST API (`VAmPI`), Writing HackerOne-Grade Submissions & Proving the Code Fixes."*
* **Lab Architecture (100% Native `arm64` + `amd64` · 4 GB Podman VM):**
  * **Program #1:** `bkimminich/juice-shop` (`127.0.0.1:3000`, ~350 MB RAM)
  * **Program #2:** `webgoat/webgoat:v2026.5` (`:8080` WebGoat / `:9090` WebWolf, ~1.2 GB RAM)
  * **Program #3:** `erev0s/vampi:latest` (`:5001` vulnerable vs. `:5002` patched side-by-side, ~41 MB)
  * **Toolchain:** Browser DevTools + `curl`/Postman + optional native Burp Suite Community / OWASP ZAP.
* **Interview-Ready GitHub Portfolio Showcase (`owasp-web-api-appsec-lab`):**
  1. **HackerOne/Bugcrowd-style Vulnerability Writeups** (Impact, Reproduction Steps, CVSS, Payout Tier).
  2. **Runnable Python/`curl` PoC Scripts** for every bug found.
  3. **Vulnerable vs. Patched Code Diffs** (Juice Shop Coding Challenges & VAmPI) + OWASP Web & API Top 10 Coverage Matrix.

| Ep | Runtime | High-CTR Title & Focus | Bounty Program & Vulns | 5-Step Demo & Portfolio Deliverable |
| :-: | :---: | :--- | :--- | :--- |
| **01** | `9–11m` | **The Bug Bounty Hunter's First $10K Playbook — Roadmap, Portfolio & 60-Second 3-App Lab** | *(Overview + 3-App Setup)* | How bug bounty tiers pay out, HackerOne portfolio preview, spin up Juice Shop, WebGoat `v2026.5` & VAmPI locally. |
| **02** | `9–11m` | **Program #1: Cracking Login & Hidden Files on an E-Commerce Store (Juice Shop)** | **Juice Shop** · Recon, Score Board, SQLi Admin Login, Sensitive Docs | Find hidden `/#/score-board` & bypass Admin auth via SQLi → Submission #1 + runnable `curl` PoC. |
| **03** | `9–11m` | **Program #1: Stealing Other Users' Carts, XSS & Patching the Real Code (Juice Shop)** | **Juice Shop** · Broken Access Control (IDOR), DOM XSS + Coding Fixes | Hijack another shopper's basket & pop XSS → solve Juice Shop Coding Challenge to save real Vulnerable vs. Patched diffs. |
| **04** | `9–11m` | **Program #2: What's New in WebGoat `v2026.5` — Command Injection, HPP & Password Flaws** | **WebGoat `v2026.5` (NEW!)** · Command Injection, HPP, Password Storage | Walk through 3 of the 5 brand-new `v2026.5` lessons → Submission #3 + hardening checklist. |
| **05** | `9–11m` | **Program #2: Turning Medium Bugs Into Critical Chains (WebGoat `v2026.5` HMAC & Chaining)** | **WebGoat `v2026.5` (NEW!)** · HMAC Timing Attack + Multi-Step Chained Scenario | Exploit timing side-channel & chain bugs into Critical impact → Python timing PoC script. |
| **06** | `9–11m` | **Program #3: Hacking REST APIs — BOLA, Mass Assignment & JWT Cracking (`VAmPI`)** | **VAmPI** · OWASP API Top 10 (`vulnerable=1` vs. `vulnerable=0`) | Import `openapi3.yml`, crack weak JWT, exploit BOLA & Mass Assignment, then re-fire PoC against patched container! |
| **07** | `9–11m` | **How to Write Bug Bounty Reports That Actually Pay Out (+ AppSec Interview Finale)** | **Portfolio & Triage Mastery** | Turn all PoCs into triager-approved HackerOne reports, finalize OWASP matrix + 2-min interview walkthrough close. |
| **BONUS** | `~65m` | **Web & API Bug Bounty Complete Free Course (`Juice Shop` + `WebGoat v2026.5` + `VAmPI`)** | **All 3 Programs** | Full-course supercut stitched from `EP01`–`EP07` with complete chapter index. |

---

## Season 6 — The AI Pentester Bake-Off (`bsookying/hexstrike-cyber-range`) *(LOCKED · 2026-11-24)*
* **Season Storyline:** *"Can a FREE Local AI Replace a Junior Pentester? Put `HexStrike AI` and `Zebbern Kali-MCP` Head-to-Head Inside an Air-Gapped Podman Cyber Range — Measuring Speed, Flags Solved, Hallucinations & Blast-Radius Safety."*
* **Lab Architecture (~1.8–2.5 GB Podman + 100% Local `$0` Native Host Ollama `:11434`):**
  * **Air-Gapped Network:** Isolated Podman `--internal` bridge (zero LAN/internet egress — solves HexStrike's #1 real-world safety flaw).
  * **Contender A:** Lean containerized **`0x4m4/hexstrike-ai`** on `127.0.0.1:8889` (custom surgical Kali `Dockerfile`).
  * **Contender B:** **`bsookying/zebbern-kali-mcp`** (`INCLUDE_METASPLOIT=false`) on `127.0.0.1:5002` (async jobs + clean LLM output).
  * **3-Target Gauntlet:** **OWASP Juice Shop** (`:3000`, live green scoreboard) + **VAmPI** (`:5001`, OpenAPI spec) + **1–2 cherry-picked `websploit` targets** (DVWA + custom Flask SQLi app).
  * **LLM Driver:** **100% Local `$0` Ollama** (`qwen2.5:7b` / `14b` or `llama3.1:8b` on M5 Metal / Windows).
* **Interview-Ready GitHub Portfolio Showcase (`bsookying/hexstrike-cyber-range`):**
  1. Turnkey air-gapped `--internal` Podman `compose.yaml` + surgical `Dockerfile` for both MCP servers.
  2. Objective **`BENCHMARK.md` Scorecard** (Human vs. HexStrike vs. Zebbern: findings, time, false positives, failure modes).
  3. **Human-in-the-Loop (HITL) & Scope-Containment Guardrail Checklist**.

| Ep | Runtime | High-CTR Title & Focus | Bake-Off Stage | 5-Step Demo & Portfolio Deliverable |
| :-: | :---: | :--- | :--- | :--- |
| **01** | `9–11m` | **Can a FREE Local AI Hack a Cyber Range? (Air-Gapped Setup & Benchmark Rules)** | *(Kickoff + Air-Gap Setup)* | Why AI pentesting MUST be containerized (`--internal` zero-egress), tour of `BENCHMARK.md`, boot the 3-target gauntlet + `$0` Ollama. |
| **02** | `9–11m` | **Containerizing `HexStrike AI` Safely (Fixing Its #1 Security Flaw)** | **Contender #1 Setup** | Wrap `0x4m4/hexstrike-ai` (`13.9K★`) into a lean Kali Podman container (`:8889`), verify MCP tool calls & zero internet leak. |
| **03** | `9–11m` | **Why `Zebbern Kali-MCP` Is Built Different (Async Jobs & Lean Kali Containers)** | **Contender #2 Setup** | Deploy `bsookying/zebbern-kali-mcp` (`:5002`), compare container-native async job tracking (`job_status`/`job_output`) vs. HexStrike. |
| **04** | `9–11m` | **Round 1: `HexStrike` vs. `Zebbern` Hacking OWASP Juice Shop Live!** | **Web CTF Round** | Split-screen race: watch both local Ollama agents attack Juice Shop (`/#/score-board`) → log findings, time & hallucinations in `BENCHMARK.md`. |
| **05** | `9–11m` | **Round 2: Can Local AI Hunt OWASP API Top 10 Bugs? (`VAmPI` OpenAPI Challenge)** | **REST API Round** | Feed `openapi3.yml` to both agents → test automated BOLA, Mass Assignment & weak JWT discovery → log Round 2 scores. |
| **06** | `9–11m` | **Round 3: Multi-Target Gauntlet (`websploit`) & Stopping AI Scope Creep** | **Multi-Target + Safety** | Run both agents against cherry-picked `websploit` targets, test out-of-scope prompts, prove `--internal` + HITL gates block rogue scans. |
| **07** | `9–11m` | **Final Verdict: Human vs. HexStrike vs. Zebbern (+ Interview Portfolio Finale)** | **Scorecard Reveal** | Reveal final `BENCHMARK.md` winners, honest breakdown of local AI strengths vs. failure modes, + 2-min interview walkthrough close. |
| **BONUS** | `~65m` | **Build a Free Air-Gapped AI Pentesting Cyber Range (`HexStrike` vs. `Zebbern` + Ollama)** | **Full Bake-Off** | Full-course supercut stitched from `EP01`–`EP07` with complete chapter index. |

---

## Season 7 — Your First 30 Days in a SOC (Hands-On Blue-Team Lab with Wazuh) *(LOCKED · 2026-11-24)*
* **Season Storyline:** *"You just landed your first SOC Analyst job — walk through the exact real-world monitoring, triage, and response tasks of your first 30 days using a free local Wazuh SIEM/XDR lab, culminating in a live MITRE Caldera Purple-Team test."*
* **Lab Architecture (Native `arm64` + `amd64` · 8 GB Podman VM · `vm.max_map_count=262144`):**
  * **Wazuh Single-Node (3 containers):** `wazuh.manager` + `wazuh.indexer` + `wazuh.dashboard` (`127.0.0.1:8443`).
  * **Monitored Endpoint:** `wazuh-endpoint` (Debian/Ubuntu + `wazuh-agent` + `sshd` + Nginx + `--cap-add=NET_ADMIN` + `ttyd`/`tmux` cockpit).
  * **Attacker:** Lightweight Kali container (`EP03`–`EP06`) + **MITRE Caldera** (`EP07` Purple-Team crossover).
* **Interview-Ready GitHub Portfolio Showcase (`first-30-days-soc-lab`):**
  * 6 self-contained **SOC Skill Showcase Modules** (each documenting: *What it is · Why companies need it · Exact `ossec.conf`/XML/YARA config implemented · Annotated live alert JSON + screenshot + triage response*) + custom Wazuh XML detection rule from `EP07`.

| Ep | Runtime | High-CTR Title & Focus | 30-Day SOC Milestone | 5-Step Demo & Portfolio Module |
| :-: | :---: | :--- | :--- | :--- |
| **01** | `9–11m` | **Your First 30 Days in a SOC — Build a Free Wazuh SIEM Lab & Onboard Your First Server** | **Days 1–5:** SIEM Setup & Onboarding | Series roadmap, tour of the 6-module SOC portfolio repo, 8 GB Podman VM + `vm.max_map_count`, deploy Wazuh & enroll `wazuh-endpoint`. |
| **02** | `9–11m` | **Catching Silent File Tampering Live (File Integrity Monitoring / FIM)** | **Days 6–10:** File Integrity Monitoring | *What is FIM & why companies need it* → configure `syscheck` → tamper with `/etc` & `/root` → live before/after diff alert → **Module 1**. |
| **03** | `9–11m` | **Stopping SSH Brute-Force Attacks Automatically (Wazuh Active Response)** | **Days 11–15:** Brute-Force & Auto-Ban | Fire `hydra` SSH attack from Kali → Rule `5763` fires AND **`firewall-drop` Active Response auto-bans attacker IP live** → **Module 2**. |
| **04** | `9–11m` | **Finding Unpatched CVEs & Hardening Servers (Vulnerability Detection + CIS Benchmarks)** | **Days 16–20:** Vuln Triage & SCA | Walk through Wazuh CVE inventory + CIS Benchmark scorecard, remediate 2 real findings & watch score rise → **Module 3**. |
| **05** | `9–11m` | **Automated Malware Detection & Quarantine (Offline YARA + EICAR — $0 API Keys)** | **Days 21–24:** Malware Quarantine | Wire local YARA rules to FIM (brief mention of VirusTotal API) → drop harmless EICAR/YARA file → Wazuh detects & auto-deletes → **Module 4**. |
| **06** | `9–11m` | **Detecting Live Web Attacks (SQLi, XSS & Shellshock in Nginx Logs)** | **Days 25–27:** Web Log Monitoring | Fire `curl`/`sqlmap` payloads against endpoint Nginx → trace web-attack alerts & MITRE ATT&CK tags in Wazuh Dashboard → **Module 5**. |
| **07** | `9–11m` | **Purple-Team Finale: MITRE Caldera Attacks Wazuh + Writing Your First Custom XML Rule** | **Days 28–30:** Purple-Team & Detection Eng. | Fire real Season 1 Caldera ATT&CK abilities at `wazuh-endpoint` → spot a blind spot → write & test a **custom Wazuh XML rule** → **Module 6** + 2-min SOC interview walkthrough! |
| **BONUS** | `~65m` | **Your First 30 Days in a SOC — Complete Free Wazuh SIEM & Purple-Team Course** | **Full 30-Day Arc** | Full-course supercut stitched from `EP01`–`EP07` with complete chapter index. |

---

## Season 8 — The Unofficial CKS Lab Companion (`madhuakula/kubernetes-goat`) *(LOCKED · 2026-11-24)*
* **Season Storyline:** *"Preparing for the hands-on Certified Kubernetes Security Specialist (CKS) exam — hack and harden all 6 official CNCF CKS domains (`100%` of the exam) live using Kubernetes Goat."*
* **Lab Architecture:** Staged `madhuakula/kubernetes-goat` (`2–3` `scenarios/*.yaml` per episode, ~2–4 GB RAM) on local **`kind` / `minikube`** + `kubectl` + `helm`. *(Skip deprecated Helm v2 Tiller; note DinD socket quirk on rootless Podman.)*
* **Study & Interview Portfolio (`cks-unofficial-lab-companion`):** 6 official CKS domain folders (`01-cluster-setup/` … `06-runtime-security/`) containing each broken K8s Goat manifest, the exploit PoC, and the **CKS exam-ready hardened YAML fix** (NetworkPolicies, RBAC, SecurityContext, Kyverno, Falco, `kube-bench`/`trivy`).

| Ep | Runtime | Official CKS Domain (Weight) | Matching `kubernetes-goat` Scenarios | 5-Step Demo & Hardened Fix |
| :-: | :---: | :--- | :--- | :--- |
| **01** | `9–11m` | **Series Roadmap & Staged Cluster Setup** | *CKS Exam Breakdown (2h hands-on, 67% pass, CKA prereq)* + Portal | What the CKS tests, tour of the 6-domain study repo, boot local `kind`/`minikube` + K8s Goat portal cleanly. |
| **02** | `9–11m` | **Domain 1: Cluster Setup (`10%`)** | **K8s CIS Benchmarks (`kube-bench`)**, **Docker CIS**, **NodePort Exposed Services**, **Network Security Policies (NSP)** | Audit cluster CIS failures, exploit exposed NodePort, lock down pod-to-pod traffic with a default-deny `NetworkPolicy`. |
| **03** | `9–11m` | **Domain 2: Cluster Hardening (`15%`)** | **RBAC Least Privileges Misconfig**, **Namespace Bypass**, **Env Info**, **KubeAudit** & **Popeye** | Abuse an over-privileged ServiceAccount `ClusterRoleBinding` → lock down RBAC + run `kubeaudit` & `popeye`. |
| **04** | `9–11m` | **Domain 3: System Hardening (`15%`)** | **Container Escape to Host**, **DinD Exploitation**, **CPU/Memory DoS** | Break out of a privileged pod onto the node & trigger resource exhaustion → enforce `securityContext`, `cap-drop: ALL` & `LimitRange`/`ResourceQuota`. |
| **05** | `9–11m` | **Domain 4: Minimize Microservice Vulnerabilities (`20%`)** | **SSRF in K8s**, **Sensitive Keys in Codebases**, **Kyverno Policy Engine** | Exploit SSRF + leaked secrets → deploy **Kyverno** admission policies + Pod Security Standards to reject bad pods automatically. |
| **06** | `9–11m` | **Domain 5: Supply Chain Security (`20%`)** | **Attacking Private Registry**, **Hidden in Layers** (+ **Trivy** image scanning) | Pull a secret buried inside container image layers & abuse an insecure registry → scan with **Trivy** & lock down image policies. |
| **07** | `9–11m` | **Domain 6: Monitoring, Logging & Runtime Security (`20%`)** | **Crypto Miner Container**, **Falco** Runtime Detection, **Cilium Tetragon (eBPF)** | Hunt a live cryptojacking pod, watch **Falco** + **Tetragon** catch runtime attacks live → wrap up with CKS exam-day tips & 6-domain GitHub repo! |
| **BONUS** | `~65m` | **The Unofficial CKS Complete Hands-On Lab Course (All 6 Domains in 1 Video)** | **100% CKS Curriculum** | Full-course supercut stitched from `EP01`–`EP07` with complete domain chapters. |

---

## Season 9 — Enterprise Cloud Active Directory & BAS (`GOAD` + `AutomatedEmulation`) *(DEFERRED / FUTURE PRO TIER · 2026-11-24)*
* **Status:** **Deferred for now** so that **Seasons 1–8 remain a 100% `$0` Local, Zero-Cloud-Bill** curriculum across Windows 11 and macOS Apple Silicon.
* **Future Concept (When Ready):** On-demand AWS/Azure Terraform deployment of **GOAD** (Windows AD forest) + **`AutomatedEmulation`** (Windows Server 2022 + Sysmon + Caldera MCP + VECTR), yielding an **Enterprise AD & Purple-Team IaC Portfolio Repo (`cloud-ad-purple-range`)** with cost-capped Terraform templates, BloodHound CE graphs, AD Pentest & Hardening Report, and VECTR/Sysmon scorecards.
