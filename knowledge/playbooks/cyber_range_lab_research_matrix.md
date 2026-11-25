---
okf_version: "0.2"
type: Research Matrix
title: "Cyber-Range & Security Lab Research Matrix (Podman, MCP, SIEM, AppSec & Cloud AD)"
description: Comprehensive architectural, resource-footprint (RAM/CPU/disk), Apple Silicon (arm64) vs. Windows 11 (amd64) compatibility, port-mapping, and multi-season YouTube (@learnAIwithHappy) roadmap across 10 evaluated security lab platforms.
tags: [cyber-range, podman, kali, hexstrike, zebbern-kali-mcp, websploit, goad, automated-emulation, wazuh, kubernetes-goat, juice-shop, webgoat, vampi, okf]
timestamp: 2026-11-24T21:28:00-08:00
status: active
---

# Cyber-Range & Security Lab Research Matrix

This document consolidates the architecture, live repo metadata, resource consumption, cross-OS parity (**macOS Apple Silicon M5 `arm64` · 24 GB RAM** & **Windows 11 `x86_64` · i7-11700**), and multi-season YouTube (`@learnAIwithHappy`) placement for every security lab reference evaluated on `2026-11-24`.

---

## 1. Master Comparison Matrix

| # | Project / Reference | Primary Role | Runtime / Host | Native `arm64` (M5)? | Disk Footprint | Idle → Active RAM | Podman VM Target | Planned Series / Slot |
| :-: | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **`bsookying/mastering-caldera`** | Post-Exploit C2 & ATT&CK Emulation (22 Flags) | Podman (2 containers) | Victim native / Caldera QEMU | ~3.0 GB | 0.7 → 1.5 GB | 4 GB | **Season 1** *(Active)* |
| 2 | **[Kali Linux Containers](https://www.kali.org/docs/containers/)** | Lightweight CLI Attacker Toolbox | Podman (1 surgical container) | **Yes** | ~0.5–0.8 GB (surgical) | 0.03 → 0.3 GB | 4 GB | **Dedicated Series / Reusable Attacker Base** |
| 3 | **[`0x4m4/hexstrike-ai`](https://github.com/0x4m4/hexstrike-ai)** + **`bsookying/hexstrike-cyber-range`** | AI-Driven Pentesting MCP (13.9K★, viral hype) | DIY Kali Podman container (no official Dockerfile) | **Yes** (if built on Kali `arm64`) | ~1.2–2.0 GB (curated) | 0.1 → 0.8 GB | 4 GB | **AI Pentesting Season** *(with targets)* |
| 4 | **[`bsookying/zebbern-kali-mcp`](https://github.com/bsookying/zebbern-kali-mcp)** *(fork of `zebbern/zebbern-kali-mcp`)* | Container-First Kali MCP (121–139+ tools, async jobs, VPN/SOCKS) | Podman / Docker (official Dockerfile + Compose + GHCR) | Check GHCR / `TARGETARCH` | ~2–3 GB (lean) / ~5–8 GB (full) | 0.2 → 1.5 GB | 4–6 GB | **AI Pentesting Season** *(head-to-head w/ HexStrike + GOAD attacker)* |
| 5 | **[`bsookying/websploit`](https://github.com/bsookying/websploit)** *(fork of `The-Art-of-Hacking/websploit`)* | Multi-App Vulnerable Target Suite (`10.6.6.0/24`) | Podman / Docker Compose | Mostly QEMU *(avoid Go `y-wing` on `arm64`)* | ~1.5–2.5 GB (cherry-picked) / ~8 GB (all) | 0.6–1.0 GB (2–3 apps) / 4–6 GB (all) | 4–6 GB | **Target Range** for Kali / AI Pentest labs |
| 6 | **[`juice-shop/juice-shop`](https://github.com/juice-shop/juice-shop)** (`bkimminich/juice-shop`) | Modern OWASP Top 10 Web CTF + Coding Challenges (100+ challenges) | Podman (1 container) | **Yes** | **~114 MB DL** (~350 MB disk) | **0.15 → 0.5 GB** | 4 GB | **OWASP AppSec Season** + Default AI Target |
| 7 | **[`WebGoat v2026.5`](https://github.com/WebGoat/WebGoat/releases/tag/v2026.5)** (`webgoat/webgoat:v2026.5`) | Guided OWASP Lessons + WebWolf (5 new `v2026.5` lessons!) | Podman (1 container) | **Yes** | ~500–700 MB | 1.0 → 1.5 GB (JVM) | 4 GB | **Timely "What's New" Video** + OWASP AppSec Season |
| 8 | **[`erev0s/VAmPI`](https://github.com/erev0s/VAmPI)** (`erev0s/vampi:latest`) | OWASP API Security Top 10 (Vulnerable vs. Patched toggle + Swagger) | Podman (1 container) | **Yes** (`python:3.11-alpine`) | **~41 MB DL** | **0.03 → 0.06 GB** | 4 GB | **OWASP AppSec Season** + AI API Target |
| 9 | **[Wazuh SIEM/XDR](https://documentation.wazuh.com/current/installation-guide/index.html)** + **[PoC Guide](https://documentation.wazuh.com/current/proof-of-concept-guide/index.html)** | Open-Source SIEM + XDR (FIM, Brute-Force Auto-Block, CVEs, YARA, MITRE) | Podman (3 core containers + endpoint) | **Yes** | ~10–20 GB (ephemeral) / ~50 GB (long-term) | **6.0 → 8.0 GB** | **8 GB** (`vm.max_map_count=262144`) | **Blue-Team / SOC Season** + Caldera Purple-Team Crossover |
| 10 | **[`madhuakula/kubernetes-goat`](https://github.com/madhuakula/kubernetes-goat)** | Cloud-Native / Kubernetes Security (~20+ K8s scenarios + Falco/Kyverno) | `kind` / `minikube` / `k3d` | Mostly native *(some `amd64` pods via QEMU)* | ~6–10 GB (staged) / ~15–20 GB (full) | 2–4 GB (staged) / 6–8 GB (full) | 6–8 GB | **Cloud-Native / DevSecOps Season** |
| 11 | **[`Orange-Cyberdefense/GOAD`](https://github.com/Orange-Cyberdefense/GOAD)** | Full Windows Active Directory Forest (2–5 Windows Server VMs) | **AWS / Azure Terraform** (or Proxmox + Ludus x86) | **No** (`x86_64` Windows Server VMs) | 40–100+ GB (if local x86) | 16–64 GB RAM (Cloud ~$0.30–$0.60/hr) | Cloud / x86 Host | **Enterprise Cloud AD Season** |
| 12 | **[`bsookying/AutomatedEmulation`](https://github.com/bsookying/AutomatedEmulation)** *(fork of `iknowjason/AutomatedEmulation`)* | AWS Terraform BAS (Caldera v5.3 + MCP + VECTR + MLflow + Win2022/Sysmon/ART) | **AWS Terraform** *(or extract ~50 MB Caldera MCP locally)* | MCP: **Yes** · Full stack: **No** (Win2022) | Cloud EC2 | Cloud (~$0.15–$0.35/hr) · Local MCP: ~50 MB | Cloud / Local MCP | **Caldera MCP Bonus** + Cloud Purple-Team Season |

---

## 2. Detailed Findings & Technical Gotchas

### A. Kali Linux Containers (`kali.org/docs/containers/`)
- **Runtimes Reviewed:**
  - **Podman** *(Winner)*: Daemonless, zero licensing friction, native `arm64` + `amd64`, identical `compose.yaml`/`Dockerfile` compatibility for Docker users.
  - **Docker**: Compatible alias using the exact same official OCI images.
  - **LXC / LXD (Incus)**: Full system containers with `systemd` — great on Proxmox/Linux servers, poor cross-OS parity for macOS/Windows viewer laptops.
- **Official Image Branches (`docker.io/kalilinux/*`):**
  - Use **`kalilinux/kali-last-release`** (quarterly snapshot) for reproducible YouTube/GitHub labs; use **`kalilinux/kali-rolling`** for personal pentest boxes. Skip `dev`/`bleeding-edge`/`experimental`.
- **Resource & Capability Rules:**
  - Base image is bare (~50 MB, zero tools). **Never** install `kali-linux-default` (~12–15 GB) or `everything` (20–35 GB) in a container. Pin a surgical `apt install --no-install-recommends` list (~500–800 MB).
  - No `systemd` inside OCI containers (`systemctl` fails; start services directly or via entrypoint).
  - Pass `--cap-add=NET_RAW --cap-add=NET_ADMIN` on attacker containers so `nmap -sS` and `tcpdump` work inside isolated bridge networks.
  - Skip GUI/VNC in the container — pair CLI tools with our **`ttyd` + `tmux` Split-Screen Cockpit**.

### B. AI-Driven Pentesting MCPs (`hexstrike-ai` vs. `zebbern-kali-mcp`)
- **`0x4m4/hexstrike-ai`** (13,885★, 2,857 forks, MIT, last pushed `2026-08-03`, 135 open issues):
  - **Codebase Reality:** Just 2 Python files (`hexstrike_server.py` + `hexstrike_mcp.py`), `requirements.txt`, `hexstrike-ai-mcp.json`. **Zero official Dockerfile/Compose.**
  - **Safety Flaw Solved by Containers:** Running HexStrike natively gives an LLM unconstrained network reach (flagged by Check Point for rapid weaponization / scope creep). Trapping `hexstrike_server.py` inside a Podman `--internal` bridge network with only intentional target containers eliminates LAN/internet blast radius.
  - **Port Collision:** Defaults to `:8888` (same as Caldera) — remap to `127.0.0.1:8889:8888`.
  - **`bsookying/hexstrike-cyber-range` Status:** Fresh scaffold on `main` (`terraform/placeholder.txt` only).
- **`bsookying/zebbern-kali-mcp`** (fork of `zebbern/zebbern-kali-mcp`, last pushed `2026-04-13`):
  - **Superior Container Engineering:** Official `Dockerfile`, `docker-compose.yml`, GHCR image (`ghcr.io/zebbern/zebbern-kali-mcp:latest`), modular lean/full toggles (`INCLUDE_METASPLOIT=false`), LLM-clean env vars (`NO_COLOR=1`, `TERM=dumb`, `PWNLIB_NOTERM=1`), async job tracking (`job_status`/`job_output`/`job_cancel`), and built-in VPN (`/dev/net/tun`, `./vpn:/vpn:ro`) + SOCKS proxy (`:1080`) for pivoting into GOAD/HTB/TryHackMe.
  - **Port Note:** API runs on `127.0.0.1:5000` (collides with macOS AirPlay Receiver & VAmPI — remap as needed).

### C. Web & API Vulnerable Target Ranges (`websploit`, `juice-shop`, `WebGoat v2026.5`, `VAmPI`)
- **`bsookying/websploit`** (fork of Omar Santos's `The-Art-of-Hacking/websploit`, `10.6.6.0/24`):
  - Do **not** launch all 10+ containers at once (eats 4–6 GB RAM). Cherry-pick 2–3 targets per lab (~0.6–1.0 GB RAM).
  - Avoid `amd64` Go-compiled targets (e.g., `y-wing`) on Apple Silicon M5 due to QEMU `lfstack.push` Go runtime crashes.
- **`juice-shop/juice-shop`** (`bkimminich/juice-shop`):
  - Featherweight champion: ~114 MB download, native `arm64`, ~150–500 MB RAM, 100+ challenges (1★–6★), `/#/score-board`, and in-browser Coding Challenges. Best default target for AI Pentesting & AppSec.
- **`WebGoat v2026.5`** (`webgoat/webgoat:v2026.5`):
  - **5 Brand-New `v2026.5` Lessons:** HMAC Timing Attack (`#2548`), HTTP Parameter Pollution (`#2546`), Command Injection (`#2257`), Password Storage (`#2551`), and a new Multi-Step Chained Security Scenario (`#2570`), plus Alpine `3.24.2` & Challenge 8/XXE fixes.
  - Native `arm64` + `amd64`, bundles both WebGoat (`:8080`) and WebWolf (`:9090`), ~1.0–1.5 GB RAM (JVM). Prime candidate for a timely **"What's New in WebGoat v2026.5"** standalone episode.
- **`erev0s/VAmPI`** (`erev0s/vampi:latest`):
  - Micro-container (~41 MB, `python:3.11-alpine`, ~30–60 MB RAM). Covers OWASP API Top 10 (BOLA, Mass Assignment, Weak JWT, SQLi, RegexDoS, Excessive Data Exposure).
  - Killer teaching feature: `vulnerable=1` vs. `vulnerable=0` side-by-side Compose mode + built-in Swagger UI (`/ui/`), `openapi3.yml`, and Postman collection. Call `GET /createdb` once after boot; bind `127.0.0.1:5001:5000` on macOS to avoid AirPlay `:5000`.

### D. Blue-Team / SIEM & XDR (`Wazuh` + Official PoC Guide)
- **Single-Node Podman Stack:** 3 native `arm64`/`amd64` containers (`wazuh.manager`, `wazuh.indexer` OpenSearch, `wazuh.dashboard`).
- **Mandatory Prerequisites:** Podman VM bumped to **8 GB RAM / 4 CPUs** (`podman machine set --memory 8192 --cpus 4`) AND **`vm.max_map_count=262144`** set inside the Podman VM / WSL2 (otherwise OpenSearch crash-loops).
- **Wazuh PoC Guide (`documentation.wazuh.com/current/proof-of-concept-guide/`) Container Feasibility:**
  - **Works 100% in Podman:** File Integrity Monitoring (FIM), SSH Brute-Force + Active Response IP Auto-Block (`--cap-add=NET_ADMIN` on endpoint), Vulnerability Detection (CVEs) + SCA (CIS Benchmarks), EICAR/YARA/VirusTotal Malware Removal, Web Attack Detection (SQLi/XSS/Shellshock), and **MITRE Caldera Purple-Team Crossover**.
  - **Skip / Save for Cloud VMs:** `auditd` command monitoring (kernel netlink restriction in containers), kernel-module rootkits, Windows RDP/Sysmon/Mimikatz, and AWS CloudTrail.

### E. Cloud-Native (`kubernetes-goat`) & Enterprise Cloud AD / BAS (`GOAD`, `AutomatedEmulation`)
- **`madhuakula/kubernetes-goat`:** ~20+ K8s security scenarios + Falco/Kyverno/Tetragon. Deploy **staged** (`2–3` `scenarios/*.yaml` per episode, 2–4 GB RAM) rather than all 20+ at once (6–8 GB RAM). Watch-out: 1–2 Docker-in-Docker (`/var/run/docker.sock`) escape scenarios can behave quirkily on Podman socket emulation vs. Docker/`kind`.
- **`Orange-Cyberdefense/GOAD`:** Full Windows Server `x86_64` AD VMs (`GOAD-Mini` 16 GB, `GOAD-Light` 32 GB, `Full GOAD` 32–64 GB). **Do not run locally on Apple Silicon M5.** Deploy on-demand in **AWS/Azure via GOAD's Terraform provider (~$0.30–$0.60/hr)** or a dedicated x86 Proxmox + Ludus mini-PC, and attack over WireGuard from a local Kali / `zebbern-kali-mcp` Podman container.
- **`bsookying/AutomatedEmulation` (`iknowjason/AutomatedEmulation`):** AWS Terraform BAS stack (Caldera v5.3 + Caldera MCP + EMU + Bountyhunter + VECTR + MLflow + Windows Server 2022 w/ Sysmon & Atomic Red Team).
  - **Immediate Local Gem:** Extract the lightweight **Caldera MCP Server (~50 MB Python wrapper)** to point directly at local `mastering-caldera` (`127.0.0.1:8888`) as a zero-cost AI "Ability Factory" bonus episode.

---

## 3. Loopback Port Allocation Map (Preventing Local Collisions)

| Port (`127.0.0.1`) | Service | Notes |
| :---: | :--- | :--- |
| `:3000` | OWASP Juice Shop | Native default |
| `:5000` | *(macOS AirPlay Receiver)* | Avoid binding directly on macOS |
| `:5001` | VAmPI (Vulnerable API) | Remapped from `:5000` |
| `:5002` | `zebbern-kali-mcp` API | Remapped from `:5000` on macOS (or disable AirPlay) |
| `:1080` | `zebbern-kali-mcp` SOCKS Proxy | VPN/AD pivoting |
| `:7681` | `caldera-victim` `ttyd` Cockpit | Active in `mastering-caldera` |
| `:7682` | Kali / Endpoint `ttyd` Cockpit | Reserved for secondary attacker/endpoint terminals |
| `:8080` / `:9090` | WebGoat / WebWolf (`v2026.5`) | Native defaults |
| `:8766` | Happy Studio (`/cockpit`) | Active in `mastering-caldera` |
| `:8888` | MITRE Caldera UI | Active in `mastering-caldera` |
| `:8889` | HexStrike AI HTTP Backend | Remapped from `:8888` to avoid Caldera collision |
| `:443` / `:8443` | Wazuh Dashboard | Map to `127.0.0.1:8443:5601` for rootless safety |

---

## 4. Multi-Season `@learnAIwithHappy` Roadmap

1. **Season 1 *(In Progress)* — Adversary Emulation & C2:** `mastering-caldera` (2-container Podman lab, 22 flags, + optional local Caldera MCP bonus from `AutomatedEmulation`)
2. **Season 2 — Lightweight Attacker Toolbox:** Kali Linux Containers in Podman (native `arm64`/`amd64`, surgical Dockerfile + `ttyd`/`tmux` cockpit)
3. **Season 3 — AI-Driven Pentesting Cyber Range:** `hexstrike-cyber-range` comparing **`0x4m4/hexstrike-ai`** vs. **`zebbern-kali-mcp`** against isolated **`juice-shop` / `VAmPI` / cherry-picked `websploit`** targets
4. **Season 4 — OWASP Web & API AppSec:** **"What's New in WebGoat `v2026.5`"** + **Juice Shop** + **VAmPI** (all native `arm64`, all < 1.5 GB RAM)
5. **Season 5 — Blue-Team SOC & SIEM:** **Wazuh PoC Guide** in Podman (8 GB VM) + **MITRE Caldera Purple-Team Crossover**
6. **Season 6 — Cloud-Native Security:** **`kubernetes-goat`** (staged `kind`/`minikube` + Falco/Kyverno)
7. **Season 7 — Enterprise Cloud Active Directory & BAS:** **`GOAD`** + **`AutomatedEmulation`** via AWS/Azure Terraform (~$1–$2/session) attacked from local Kali Podman over VPN
