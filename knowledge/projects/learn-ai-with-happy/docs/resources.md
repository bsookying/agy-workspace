---
okf_version: "0.2"
type: Resource Catalog
title: "Curated AI Security, Cyber Range & Tooling Resources"
description: Categorized directory of vetted open-source AI red-teaming playgrounds, agent/MCP scanners, AppSec ranges, and cyber range builders mapped to learn-ai-with-happy's 3 pillars.
tags: [resources, ai-security, red-teaming, mcp, cyber-range, owasp, learn-ai-with-happy]
status: active
---

# Curated Resource Directory (`@learnAIwithHappy`)

A living, vetted catalog of open-source playgrounds, scanners, standards, and cyber ranges — mapped directly to our 3 top-level pillars so we build walkthroughs around **real, battle-tested tools** rather than reinventing synthetic demos.

---

## 1. Agentic AI Security Labs (`agentic-ai-security-labs/`)

### Real Vulnerable AI & Red-Teaming Playgrounds
| Project | Repository | What It Is & Why It Matters |
| :--- | :--- | :--- |
| **Microsoft AI Red Teaming Playground Labs** | [`microsoft/AI-Red-Teaming-Playground-Labs`](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | Official Microsoft AI Red Team hands-on labs (from Black Hat *AI Red Teaming in Practice* + PyRIT notebooks). Real prompt injection, metaprompt extraction & adversarial ML challenges. |
| **OWASP Agentic AI GOAT** | [`OWASP/OWASP-Agentic-AI-Goat`](https://github.com/OWASP/OWASP-Agentic-AI-Goat) | Official OWASP "Juice Shop for AI Agents" — *OWASP AI SecureShop*, prompt-injection CTFs, and MCP security labs (Docker + Ollama). |
| **Damn Vulnerable MCP Server (DVMCP)** | [`harishsg993010/damn-vulnerable-MCP-server`](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | Lightweight Python MCP server with 10 progressive challenges (`:9001`–`:9010`: tool poisoning, rug pulls, shadowing, token theft, RCE). |

### AI Agent / MCP Scanners & Red-Team Fuzzers
| Project | Repository | What It Is & Why It Matters |
| :--- | :--- | :--- |
| **Snyk Agent Scan** *(ex-Invariant `mcp-scan`)* | [`snyk/agent-scan`](https://github.com/snyk/agent-scan) | CLI scanner that auto-discovers local AI agent setups (Cursor, Claude, Gemini CLI, MCP servers, skills) and flags tool poisoning, shadowing, secrets & malicious skills. |
| **Agentic Security** | [`msoedov/agentic_security`](https://github.com/msoedov/agentic_security) | Open-source LLM vulnerability scanner and automated agentic red-team fuzzer. |
| **T3MP3ST** | [`elder-plinius/T3MP3ST`](https://github.com/elder-plinius/T3MP3ST) | Adversarial LLM red-teaming & jailbreak research toolkit. |

### Standards & Reference Directories
| Project | Repository | What It Is & Why It Matters |
| :--- | :--- | :--- |
| **OWASP AISVS** | [`OWASP/AISVS`](https://github.com/OWASP/AISVS) | Official **OWASP AI Security Verification Standard** — concrete engineering verification controls (the ASVS equivalent for AI). |
| **Awesome AI Security Tools** | [`scadastrangelove/awesome-ai-security-tools`](https://github.com/scadastrangelove/awesome-ai-security-tools) | Master community catalog spanning AI agent/MCP security, red-teaming, AI-SAST, supply chain, and SOC triage. |
| **AI/ML Security Free Resources** | [`anmolksachan/AI-ML-Free-Resources-for-Security-and-Prompt-Injection`](https://github.com/anmolksachan/AI-ML-Free-Resources-for-Security-and-Prompt-Injection) | Curated free learning tracks for AI/ML security and prompt injection. |

---

## 2. Security Tools & Cyber Ranges (`security-tools/`)

### AI-Assisted Offensive, Pentest & SOC Platforms
| Project | Repository | What It Is & Why It Matters |
| :--- | :--- | :--- |
| **HexStrike AI** | [`0x4m4/hexstrike-ai`](https://github.com/0x4m4/hexstrike-ai) | MCP-powered offensive security framework connecting AI agents to real pentest/Kali tooling. |
| **CyberStrike** | [`CyberStrikeus/CyberStrike`](https://github.com/CyberStrikeus/CyberStrike) | AI-assisted offensive security and assessment platform. |
| **AiSOC** | [`beenuar/AiSOC`](https://github.com/beenuar/AiSOC) | AI-assisted Security Operations Center (SOC) triage & investigation workflow. |

### Classic Vulnerable Web / API Targets
| Project | Repository | What It Is & Why It Matters |
| :--- | :--- | :--- |
| **OWASP Juice Shop** | [`juice-shop/juice-shop`](https://github.com/juice-shop/juice-shop) | Gold-standard modern vulnerable web application (100+ challenges, Docker-ready). |
| **OWASP API Security Top 10** | [`OWASP/API-Security`](https://github.com/OWASP/API-Security) | Canonical API security risk reference (`API1`–`API10`) for modern web & agent backends. |
| **OWASP WebGoat PHP** | [`OWASP/OWASPWebGoatPHP`](https://github.com/OWASP/OWASPWebGoatPHP) | Classic PHP vulnerable web app for foundational web exploitation labs. |

### Cyber Range Builders & Project Ideas
| Project | Repository | What It Is & Why It Matters |
| :--- | :--- | :--- |
| **Tectonic** | [`GSI-Fing-Udelar/tectonic`](https://github.com/GSI-Fing-Udelar/tectonic) | Infrastructure-as-Code cyber range generator for repeatable multi-host lab topologies. |
| **SecDevOps CyberRange** | [`secdevops-cuse/CyberRange`](https://github.com/secdevops-cuse/CyberRange) | Open-source cyber range setup and lab templates. |
| **Cyber-Range** | [`chipmanfu/Cyber-Range`](https://github.com/chipmanfu/Cyber-Range) | Practical local/cloud cyber range build reference. |
| **Cybersecurity Projects** | [`CarterPerez-dev/Cybersecurity-Projects`](https://github.com/CarterPerez-dev/Cybersecurity-Projects) | Hands-on cybersecurity project ideas for learners and portfolio builders. |

---

## 3. Applied AI Engineering (`applied-ai-engineering/`)

| Project | Repository | What It Is & Why It Matters |
| :--- | :--- | :--- |
| **Anthropic Claude Code Security Review** | [`anthropics/claude-code-security-review`](https://github.com/anthropics/claude-code-security-review) | Official AI-powered GitHub Action for automated pull-request security code reviews. |
