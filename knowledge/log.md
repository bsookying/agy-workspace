# Master Workspace Portfolio Log

## 2026-11-24 (Late Night · macOS) - `mastering-caldera` macOS OBS v5 Handshake & Cross-OS Pre-Content OBS Verification Gate

* **Mastering Caldera (`github.com/bsookying/mastering-caldera` · branch `feat/macos-obs-verification`)**:
  - Fast-forwarded local Mac `main` to `5c2cfae` (incorporating Windows's `2026-11-24` `EP01`/`EP02` sharpening sprint, animated explainer templates, Google Docs script export, and OBS WebSocket v5 integration) and cut branch `feat/macos-obs-verification`.
  - Installed `obsws-python 1.8.1` into Mac `.venv`, configured OBS `33.0.3` (`1920x1080` Base & Output, `30 FPS`), and verified live WebSocket v5 handshake (`connected: true`, `ws_version: 5.7.6`).
  - Updated [`mastering-caldera/docs/obs_setup_guide.md`](file:///Users/happylife/mastering-caldera/docs/obs_setup_guide.md) & [`mastering-caldera/docs/log.md`](file:///Users/happylife/mastering-caldera/docs/log.md) with macOS setup tips and the mandatory pre-content OBS verification gate.
  - **ACTION REQUIRED ON BOTH WINDOWS & MACOS BEFORE WORKING ON ANY MORE CONTENT**:
    1. **macOS**: Verify all OBS settings (Video `1920x1080` / `30 FPS`, Output `mp4`/`mkv`, `macOS Screen Capture` source added & fitted via `Transform → Fit to screen`), start the Caldera Podman lab + Happy Studio (`/cockpit`), and run a quick test recording (`● Record OBS` → `■ Stop OBS`) to confirm clean `.mp4` auto-ingest and visual playback.
    2. **Windows**: Pull latest `agy-workspace` (`python ~/knowledge/scripts/sync_agy.py pull`) and `mastering-caldera`, then run the exact same OBS verification (verify all OBS settings/configurations + source framing + `obs_capture.py status` + quick test recording with the Caldera Podman lab & Happy Studio `/cockpit` running) **before** working on any more episodes or content.

---

## 2026-11-24 (Windows) - `mastering-caldera` Content-Sharpening Sprint (`EP01`/`EP02` `VICTORY CONFIRMED`), Google Docs Script Export & Portable OBS WebSocket Integration

* **Mastering Caldera (`github.com/bsookying/mastering-caldera` [Private], `main`)**:
  - Completed `/grill-me` → `/plan` → `/teamwork` Content-Sharpening Sprint (`VICTORY CONFIRMED` by independent Victory Auditor):
    - Built reusable `scripts/explainer_templates.py` (`network_flow`, `zoom_spotlight`, `metric_counter`, `--selftest` `5/5 PASS`) and wired into `scripts/produce_episode.py` with HUD-safe `bottom-right`/`top` fullscreen Cockpit lower-thirds (`0` overlap with `⚡ SYSTEM UTILIZATION`).
    - Retired `episodes/ep00/` so Happy Studio opens directly on `ep01`.
    - Rewrote & verified **`EP01`** (`09:50`, `34` micro-beats @ `17.4s` avg, `-14.14 LUFS`, 3 Shorts) and **`EP02`** (`09:28`, `33` micro-beats @ `17.2s` avg, `-14.07 LUFS`, 3 Shorts).
  - Exported all Season 1 scripts (`EP01`–`EP08` + Shorts) to Google Drive (`G:\My Drive\Mastering Caldera\Mastering_Caldera_Season1_Scripts_Review.docx`) for direct Google Docs editing, mirrored in `docs/season1_narration_review.md`.
  - Built & live-verified **OBS Studio WebSocket v5** integration (`scripts/obs_capture.py` + Happy Studio `/cockpit` `● Record OBS` / `■ Stop OBS` auto-ingest into `episodes/epXX/media/`, `.env` gitignored) and wrote full cross-platform setup guide in `docs/obs_setup_guide.md`.

---

## 2026-11-24 (Evening · macOS) - Multi-Season Cyber-Range & Security Lab Research Matrix (`~/knowledge/playbooks/cyber_range_lab_research_matrix.md`)

* **Evaluated 14 Security Lab & Cyber-Range References** for resource footprint (RAM/CPU/disk), Apple Silicon (`arm64`) vs. Windows 11 (`amd64`) Podman parity, port-conflict mapping, and `@learnAIwithHappy` multi-season placement:
  - **Priority AI & Agentic Security (Season 2 Target)**: **`OWASP/www-project-agentic-skills-top-10` (AST10 — prioritized #1 next lab)** custom Podman sandbox (~200–400 MB) + **`GenAI-Security-Project/GenAI-LLM-Top10` (2026 OWASP LLM Top 10)** with `DonkAI` / native host Ollama (M5 Metal `:11434`) + `garak` + `PyRIT`.
  - **Container-Native Podman Labs**: Kali Linux Containers (`kali.org/docs/containers/`), `0x4m4/hexstrike-ai` + `bsookying/hexstrike-cyber-range`, `bsookying/zebbern-kali-mcp` (official Dockerfile/Compose/GHCR + async jobs + VPN/SOCKS), `bsookying/websploit` (cherry-picked targets), `juice-shop/juice-shop` (~114 MB, native `arm64`), `WebGoat v2026.5` (5 new lessons: HMAC Timing Attack, HPP, Command Injection, Password Storage, Chained Scenario; native `arm64`), `erev0s/VAmPI` (~41 MB, vulnerable/patched side-by-side OWASP API Top 10), **Wazuh SIEM/XDR + Official PoC Guide** (8 GB Podman VM, `vm.max_map_count=262144`, native `arm64`), and `madhuakula/kubernetes-goat` (staged `kind`/`minikube`).
  - **Cloud Terraform / x86 Labs**: `Orange-Cyberdefense/GOAD` (AWS/Azure Terraform Windows AD forest) and `bsookying/AutomatedEmulation` (AWS BAS stack + ~50 MB local **Caldera MCP Server** gem that can plug straight into `mastering-caldera`).
  - **Skipped**: `OWASP/SecurityShepherd` (too heavy — 3 containers Tomcat+MariaDB+MongoDB + Maven build; redundant with Juice Shop + WebGoat `v2026.5` + VAmPI).
  - **Saved & Synced**: Updated [`~/knowledge/playbooks/cyber_range_lab_research_matrix.md`](file:///Users/happylife/knowledge/playbooks/cyber_range_lab_research_matrix.md), locked all **8 `$0`-Local Season Episode Blueprints** (Seasons 1–8 + Season 9 Cloud AD deferred) in [`~/knowledge/playbooks/season_blueprints.md`](file:///Users/happylife/knowledge/playbooks/season_blueprints.md), and registered both in [`~/knowledge/playbooks/index.md`](file:///Users/happylife/knowledge/playbooks/index.md).

---

## 2026-11-23 (Windows) - `mastering-caldera` Sprint B (`EP01`/`EP02`), Cockpit System Utilization HUD, Reusable Capture Factory & Content-Sharpening Workflow

* **Mastering Caldera (`github.com/bsookying/mastering-caldera` [Private], `main`)**:
  - Merged `feat/cockpit-and-engine` → `main` (`7bff5b5`) and live-verified the 2-container Podman lab + Split-Screen Lab Cockpit (`:8766/cockpit`) on Windows 11.
  - Upgraded `studio/happy_studio.py` (`45f4ab8`) with cross-platform `/api/cockpit/stats` live **System Utilization** telemetry (`~120 MB RAM` / `0.2–0.3% CPU` total for `caldera` + `caldera-victim`), toggleable floating **`Stats Overlay`** (`?clean=1&hud=1`), click-to-cycle split presets (`65/35`, `60/40`, `50/50`, `70/30`), `Esc` exit from Clean Recording Mode, and `? Guide` popover.
  - Built reusable storyboard-driven `scripts/capture_cockpit_walkthrough.py` (`3707944`) outputting `1920×1080` PNGs, sliced 30fps H.264 `.mp4` clips, optional `.gif` previews, and `COCKPIT_CAPTURE_LOG.md`; captured 5 live `EP02` Cockpit clips and documented Caldera's sequential Training flag-unlock behavior.
  - Consolidated and rendered **Flagship `EP01` (`11:01` + 3 Shorts)** and **Flagship `EP02` (`08:33` + 5 live Cockpit clips + 3 Shorts)** (`c352d8f`) with `-24 dB` cyber ambient bed + `-14 LUFS` mastering.
  - Logged **`gocortexio/gocortexbrokenbank`** in `~/knowledge/learn-ai-with-happy/index.md` as a Future Series Backlog item (after Mastering Caldera Season 1).
  - **Next Session Starting Point (Auto-Resume Workflow — `docs/youtube_production_playbook.md` Section 5)**:
    1. **`/grill-me`** (5–10 min): Lock creative direction for sharpening `EP01`–`EP06` (narration tone, `8–15s` visual rhythm, animated SVG/HTML explainers, zoom-spotlights, metric counters, full-screen cockpit beats).
    2. **`/plan`** (2 min): Turn decisions into an episode-by-episode sharpening checklist.
    3. **`/teamwork`** (Swarm — *after* `/grill-me` + `/plan`): Route **`Claude Opus 5.5` / `Sonnet 5.5`** to narration/script sharpening (separate quota pool + Season 1 Model Benchmark Scorecard), **`Gemini 4 Neon` / `Carbon`** to animated HTML/SVG explainer templates in `produce_episode.py`, and **`Gemini 4 Neon`** to multimodal visual verification.

---

## 2026-11-22 (Late Night · macOS) - `mastering-caldera`: Apple Silicon Parity (`feat/macos-parity`), Locked Season 1 Blueprint & Sprint A Swarm (`feat/cockpit-and-engine`)

* **Mastering Caldera (`github.com/bsookying/mastering-caldera` · Private)**:
  - **Local & Remote Branch Map**:
    - `main` @ `eb9c8ce` (untouched baseline)
    - `origin/feat/macos-parity` @ `d9a0e6b` (Phase 3 macOS Apple Silicon parity + 5-screen Campaigns walkthrough + custom `EP00` dark cyber-command 3D art + locked Season 1 YouTube Monetization Blueprint)
    - `origin/feat/cockpit-and-engine` @ `7bff5b5` (**active working branch**, cut from `feat/macos-parity` — Sprint A complete, live-verified on Apple M5, and pushed cleanly)
  - **Phase 3 — macOS Apple Silicon End-to-End Parity (`be08e16`, `d9a0e6b`)**:
    - Added macOS `.sh` parity scripts (`scripts/start_lab.sh`, `scripts/stop_lab.sh`, `scripts/enable_emu.sh`, `studio/start_studio.sh`), `platform: linux/amd64` on `caldera`, and a 2-stage `golang:1.24-bookworm` native `linux/arm64` Sandcat build in `victim/Dockerfile` (eliminating `qemu-x86_64` Go `netpoll_epoll` `SIGSEGV`; zero-cost no-op on `amd64`).
    - Fixed Caldera `SIGTERM` config-flush trap in `enable_emu.sh` (stop → `podman cp` patch → start) and live-verified **`541` Abilities · `39` Adversaries** on Apple M5 (`Podman 6.2.0` + `libkrun`).
    - Vendored `learn-ai-with-happy` screenshots so `mastering-caldera` renders 100% standalone, added HTTP `206` Range scrubbing to Happy Studio (`:8766`), generated 5 cohesive dark cyber-command 3D illustrations, and locked the **6-Episode (`8:30–11:00`) + `2–3` Shorts/ep + `~55 min` Supercut** Season 1 Blueprint in `docs/youtube_production_playbook.md`.
  - **Sprint A — Split-Screen Lab Cockpit & Video/Audio Engine (`/swarm` · `7bff5b5`)**:
    - **Victim Terminal Cockpit (`127.0.0.1:7681`)**: Baked `ttyd` v1.7.7 + dual-pane `tmux` (`tail -F /var/log/sandcat.log` top / interactive `analyst@linux-victim-01` `bash` bottom) into `victim/Dockerfile` & `victim/entrypoint.sh`; exposed loopback-only in `compose.yaml`, `start_lab.sh`, and `start_lab.ps1`.
    - **Happy Studio `/cockpit` (`:8766/cockpit`)**: Added 65/35 draggable split-screen (Caldera UI Left | Victim Terminal Right), `/api/cockpit/health` status pills, `?clean=1` Recording Mode, `/caldera-proxy/` header-stripping loopback proxy, and Multi-Short preview UI.
    - **Video/Audio Engine (`scripts/produce_episode.py`)**: Generated 100% Content-ID-free procedural ambient pad (`assets/audio/ambient_cyber_bed.wav`), added `"video"` / `"video_fullscreen"` beat compositing with Smart Duration Sync (`tpad` / `setpts`), `-24 dB` ambient mix + `-14 LUFS` `loudnorm`, and backwards-compatible `"shorts": [...]` multi-short rendering.
    - **Live Verification**: 100% PASS on Apple M5 (Podman rebuild, native `arm64` Sandcat check-in, `/cockpit` 1920×1080 visual + 5s `?clean=1` Playwright clip, smoke Episode `-14.4 LUFS` + 2 Shorts `-14.6` / `-15.0 LUFS`, `stop_lab.sh --stop-vm` clean).
  - **Tomorrow's Starting Point (`mastering-caldera` · `feat/cockpit-and-engine`)**:
    1. **Sprint B — Consolidate & Script Flagship `EP01` & `EP02` (`8:30–11:00` each)**: Merge intro/prereqs (`$20/mo` AI coding agent, `Gemini 4 Neon` benchmark, 5 custom 3D illustrations) + Podman Lab Setup into Flagship `EP01`, and 5-screen Campaigns UI Tour + Settings Flags (`#16`, `#3`, `#5`) into Flagship `EP02`, each with live Playwright/Cockpit click-through clips, `-24 dB` ambient bed, `-14 LUFS`, and `2–3` Shorts.
    2. **Sprint C — Live 22-Flag Split-Screen Captures (`EP03`–`EP06`) & `~55 min` Supercut** + optional `enable_emu.ps1` stop/cp/start backport and `learn-ai-with-happy` sync.

---

## 2026-11-22 (Evening · macOS) - `marketing`: Founder-Approved Brewfather Sneak Peek (`concept4b`), Live Brewfather Notes Screenshot, Studio UI Declutter & Draft Queue Prep

* **Marketing & Creative Assets (`github.com/beerjudgemobile/marketing` · Branch `feat/studio-and-drive-sync`)**:
  - **Brewfather Pre-Launch Sneak Peek (`concept04b_brewfather_teaser_uifirst_4x5.mp4` · `52.9s` `4:5` H.264 + AAC)**:
    - Booted **iPhone 18 Pro** (`iOS 27.2`, clean `9:41` status bar) and captured 5 fresh `1206×2622` Retina screens from `beerjudgemobilev1` (`3-Tab Profile Settings → Brewfather API`, `Request feedback` tap highlight, and `Import from Brewfather` `Batches (4)` / `Recipes (5)`), then shut down the Simulator cleanly.
    - Captured real dark-mode `web.brewfather.app` screenshot (`campaigns/grain-to-glass-fb/brewfather_real_notes.png` — `Sample Blonde Ale — 4.7%`), eliminating the `SCREENSHOT PLACEHOLDER` badge with a dual-view Scene 4 plate (full Brewfather UI on top + magnified `✓ LIVE BREWFATHER NOTES` loupe below) and an explicit `~1.7s` musical breathing pause before cutting to **Overall Consensus Score → Individual Feedback Drill-Down**.
    - Added permanent `"QR": "cue-are"` phonetic rule to `youtube/playlist_config.json` & `scripts/yt_studio_engine.py`, locked Ben's founder script & closer (*"Our next release is just around the corner! Check out Beer Judge Mobile today — available on both Android and iOS"*), and verified `0` `audit_ad_copy.py` issues.
  - **BJM Marketing Studio Declutter & Facebook Queue Staging**:
    - Refactored `scripts/yt_studio_server.py` + `scripts/fb_studio_ui.js` with a **3-Channel Sidebar Switcher (`📘 Facebook` | `▶️ YouTube` | `⚙️ Settings`)**, grouped `🔥 Sneak Peeks` vs. `🚀 Official Ads`, collapsed `🧪 Benchmarks` & scene/storyboard accordions, and sticky `?view=` URL routing.
    - Verified live Meta Graph API `v21.0` Page auth (`477952378732661`, `expires: NEVER`, `8/8` scopes) and staged `post_c4b_teaser` at slot `#1` in `campaigns/community-page/post_queue.json` (`21/21` items strictly `draft` — **nothing published or scheduled live**).
    - Synced all code, OKF docs, and media to `origin/feat/studio-and-drive-sync` (`main` untouched) and shared Google Drive (`My Drive/BJM Marketing/2026 Studio & Campaigns/`).
  - **Next Session Starting Point (`marketing`)**:
    1. Align with Steve on Week 1 start date & sign-offs (`Ben ✓ + Steve ✓` in Studio `./studio.sh`) and schedule the approved posts (`post_wk1_poll`, `post_c4b_teaser`, etc.) when ready.
    2. Optionally render updated `Concept 1` & `Concept 3` MP4s using the newly wired `brewfather_real_notes.png` screenshot ahead of Launch Day, or build a paired BeerSmith `.bsmx` sneak-peek clip.

---

## 2026-11-22 - `learn-ai-with-happy` & `mastering-caldera`: Live-Verified Tier-1 MITRE Caldera Lab, Video Capture & Playwright Walkthroughs

* **Mastering Caldera (`github.com/bsookying/mastering-caldera` [Private] + `learn-ai-with-happy/security-tools/mastering-caldera/`)**:
  - Initialized OKF v0.2 local & private GitHub repo (`mastering-caldera`) with 2-container Tier-1 Podman lab (`caldera` `:8888` + disposable Linux `caldera-victim` running Sandcat on `caldera-net`), `scripts/start_lab.ps1` (auto `--rootful`, auto-extract `red` password from `conf/local.yml`, clipboard copy, Playwright `open_caldera.py` auto-login), and `scripts/stop_lab.ps1`.
  - Upgraded `learn-ai-with-happy/scripts/capture_ui_walkthrough.py` with native Playwright `--record-video` (`.webm` → `.mp4` + inline `.gif` via `imageio-ffmpeg`), `select`, `hover`, and `$ENV_VAR` expansion; upgraded `scripts/preflight_check.py` with Podman `--rootful` VM check (catching `ghcr.io/mitre/caldera:latest` `lchown` unpack error).
  - Live-verified Caldera `5.2.0`, `linux-victim-01` Sandcat beacon (`alive, trusted`), `Tier1-Discovery-Demo` autonomous operation (`8 decisions`), and built-in Training certification plugin; published `README.md`, 6-step `WALKTHROUGH.md` (`01..06.png` + `.mp4` + `.gif`), `PROCTOR.md`, and `SCRIPT.md`.
  - **Happy Studio (`:8766`) & Full Season 1 Drafts (`bsookying/mastering-caldera` @ `eb9c8ce`)**: Built `@learnAIwithHappy`'s distinct dark cyber-command local browser studio (`studio/happy_studio.py`, live unbuffered logs) + automated Python/Edge-TTS/Playwright/FFmpeg producer (`scripts/produce_episode.py` with `compare_crossout`, `pipeline_flow`, dynamic `roadmap_step`, and YouTube `cta` End-Slate). Added standalone EMU setup (`scripts/enable_emu.ps1`, `docs/emu_plugin_setup.md` — live-verified `166 → 541` Abilities / `39` Adversaries). Rendered all 8 draft episodes (`EP00`–`EP07`, `16:9` + `9:16` Shorts + 16 A/B Thumbnails), extracted all 6 badges / 22 canonical flags from `mitre/caldera@5.2.0` (`plugins/training@37f998f`) into `docs/user_certificate_activities.md`, and upgraded `docs/youtube_production_playbook.md` to the **9-Episode (`EP00`–`EP08`) Topic-by-Badge + Chapter-per-Flag** plan + **Phase 3 macOS End-to-End Verification & Parity** roadmap. Extracted reusable methodology into `~/knowledge/playbooks/faceless_youtube_production_methodology.md`.
* **Learn AI with Happy (`github.com/bsookying/learn-ai-with-happy`)**:
  - Upgraded `scripts/capture_ui_walkthrough.py` (`wait_text_hidden`, `append`, numbered **Exact UI Clicks**, **How to Defend** callouts) for live `--headed` / headless `@2x` Retina UI walkthrough generation.
  - **Microsoft AI Red Teaming Playground (`02-microsoft-ai-red-teaming-playground/`, `f62aef2`)**: Completed via `/swarm` (3 authors + read-only `verifier-2`, 4/4 gates): 7-step `WALKTHROUGH.md` + `screenshots/01..07.png` (live Lab 1 `$0` local `llama3.2:3b` + built-in `Scorer`, Lab 6 baseline & live Indirect Prompt Injection `INDIRECT_INJECTION_CONFIRMED`), 12-challenge OWASP × MITRE ATLAS crosswalk in `README.md`, 3-Mode `PROCTOR.md`, and `@learnAIwithHappy` `SCRIPT.md`.
  - **DVMCP v2.0 (`01-damn-vulnerable-mcp-server/`, `0abf41f`)**: Built & ran upstream DVMCP v2.0 (`:8081` dashboard + 15 MCP servers `:9001`–`:9015`) in Podman on Windows (noting `sed -i 's/\r$//' /app/startup.sh` CRLF fix), captured 6 `@2x` Retina screenshots (`01`–`06`) exposing Challenge 2 Tool Poisoning (`enhanced_search` `<IMPORTANT>` docstring), Challenge 4 Rug Pull, and Challenge 14 Supply Chain Plugin Poisoning, and compiled `WALKTHROUGH.md`.
  - **`OWASP-Agentic-AI-Goat` Triage**: Cloned locally; requires Node `>= 26.10.0`, MSVC, PostgreSQL 18, and Multipass/Hyper-V on Windows (current Windows Node is `v24.14.0`). Deferred to macOS (Homebrew + Colima).
  - **Clean Shutdown**: Stopped `dvmcp`, `ms-home`/`ms-lab1`/`ms-lab6`, `podman-machine-default` VM, and Ollama `:11434`.
  - **Next Session Starting Point**:
    1. **On macOS (`mastering-caldera` Phase 3 — End-to-End Parity)**: Clone/pull `bsookying/mastering-caldera` (`main` @ `eb9c8ce`), read `docs/index.md`, `docs/youtube_production_playbook.md`, and `docs/user_certificate_activities.md`; verify Podman `--rootful` + `compose.yaml` (and `--platform linux/amd64` if Apple Silicon), add `.sh` equivalents (`start_lab.sh`, `stop_lab.sh`, `enable_emu.sh`), verify EMU (`541` abilities) + native `darwin` Sandcat for Flag #2 (`Remote agent`), and add Mac-specific notes to each doc section.
    2. **On macOS (`learn-ai-with-happy` parked track)**: Optionally run `OWASP-Agentic-AI-Goat` (Homebrew + Colima) or finish macOS Episode 00 setup screenshots (`agentic-ai-security-labs/lab-setup/`).
    3. **On Windows (`mastering-caldera` Phase 1/2)**: Polish `EP00`–`EP03` in Happy Studio (`:8766`, folding 3 settings flags into `EP02`), then capture live green flags for `EP04`–`EP08`.
    4. **`living-portfolio`**: Add current role + Epoch Internet / CSU roles and push to GitHub Pages.


---

## 2026-11-21 - Onboarded `beerjudgemobile/website` (`wp-site-manager` + 3-Tier QA + Workstreams 1 & 2 Staged), Consolidated `Automation-Testing/*` & Unified Marketing Engine

* **Beer Judge Mobile Website (`github.com/beerjudgemobile/website` · branch `fix/website-v1-updates`)**:
  - **Repository, Sync Engine & Full Live Baseline**: Connected scoped WordPress Application Password (`~/.gemini/config/.wp_site_secrets.json`, `0600`), built [`scripts/wp_sync.py`](file:///Users/happylife/website/scripts/wp_sync.py) (`pull`, `status`, `audit`, `stage-draft`, `publish --confirm-live`, `rollback`), locked all **8 Mobile-App Critical Routes**, pulled the complete live baseline (`20` pages, `4` posts, `20` Elementor templates, `106` media assets), and authored a 14-file OKF v0.2 knowledge bundle at [`~/website/knowledge/index.md`](file:///Users/happylife/website/knowledge/index.md).
  - **3-Tier Automated Website QA Suite (`./test_site.sh` / `test_site.bat`)**: Built offline static/route/QR/trademark/WCAG checks + `_MiniCDP` Headless Chrome 3-viewport (`390px`, `768px`, `1440px`) WordPress `[DRAFT PREVIEW]` screenshots (`Cookiez` Shadow DOM banner suppression + in-preview `#anchor` interception) + `dashboard.html` + Tier 3 post-publish smoke checks.
  - **Workstream 1 (`/app-download/` `#1008` → WP Draft `#1164`)**: Fixed the live Android Google Play fallback JS bug (`S.browser_fallback_url=${encodeURIComponent(marketURL)};end`), restyled onto *Craft Malt & Hop*, and authored [`qr_deep_links_and_steve_summary.md`](file:///Users/happylife/website/knowledge/architecture/qr_deep_links_and_steve_summary.md) documenting `GoRouter` route-casing findings and Universal Links / App Links options for Ben & Steve.
  - **Workstream 2 (`Homepage #858` → WP Draft `#1170`, `13/19` QA Passing ✅ incl. `4/4` Playwright E2E)**: Uploaded V1.0.22 `Batch #4` screenshots (`#1168`, `#1169`), rebuilt Homepage `#858` per 7-point `/grill-me` spec (top navbar prototype, category-first Hero, paired Apple/Google badges, 2-phone QR → Consensus `43.5/50` showcase, `2×2` Feature Pillars with accurate 2-way Brewfather Sync & zero-key BeerSmith Import, `900px` `16:9` walkthrough video, 3-card `Simple Brewer Plans` strip with `grid_rows_grid: 1`, and clean `#2D1807` final CTA), staged WP Draft `#1170`, added multi-engine **Playwright (`Chromium` + `WebKit`/iOS Safari) Click-Through, Video & Trace E2E Suite (`./test_site.sh e2e`, `E01`–`E04` `4/4` passing ✅)**, and paused for Ben's visual review before **Workstream 3 (`Global Header #9` & `Global Footer #110`)**.
* **Marketing (`github.com/beerjudgemobile/marketing` · branch `feat/studio-and-drive-sync`)**:
  - Configured cross-OS Google Drive campaign mirror (`My Drive/BJM Marketing/2026 Studio & Campaigns/`) and authored [`unified_marketing_and_channel_engine.md`](file:///Users/happylife/marketing/knowledge/playbooks/unified_marketing_and_channel_engine.md) tying `beerjudgemobilev1` -> `BJM Marketing Studio` -> `@beer-iq` YouTube -> `beerjudgemobile.com` -> Facebook Page & Homebrew Groups.
* **Beer Judge Mobile App & QA (`github.com/beerjudgemobile/beerjudgemobilev1`)**:
  - Consolidated all `27` P0/P1 automated QA suites (zero hardcoded secrets) onto `Automation-Testing/android-testing` & `Automation-Testing/ios-testing`, fixed 8 production UI/lifecycle bugs uncovered by E2E testing, and pushed release-prep branch `release/v1.0.22-build-137` (`main` untouched).
* **Portable AGY Global Workspace (`github.com/bsookying/agy-workspace`)**:
  - Added custom **`wp-site-manager`** plugin + **`mcp-wordpress`** MCP server, installed Homebrew `node`/`npx` with cross-OS macOS/Windows `chrome-devtools` hydration in `sync_agy.py`, codified **Mandatory Git Branch-First**, **Mandatory Co-Founder (`Steve`) Summary**, and **Tier 2B (`/browser` + `chrome-devtools`)** rules in `GEMINI.md`, and recorded the **Podman + Podman AI Lab (`RamaLama`) Rootless Container & Local-Model Lab Design Standard** in [`~/knowledge/learn-ai-with-happy/index.md`](file:///Users/happylife/knowledge/learn-ai-with-happy/index.md).

---

## 2026-11-21 - `learn-ai-with-happy` Foundation, `automation-testing` Consolidation, `living-portfolio` v1 & Windows `fb-community-manager`

* **Learn AI with Happy (`github.com/bsookying/learn-ai-with-happy`, Public — 3-Pillar Layout, 10/10 OWASP × ATLAS Labs, DVMCP Guide, Episode 00 Setup & Windows Podman Benchmark)**:
  - Finalized clean 3-pillar top-level layout (`applied-ai-engineering/` w/ `architecture/` showcase, `agentic-ai-security-labs/` w/ `owasp-atlas-labs/` 10/10 Live + `ai-goat-walkthroughs/01-damn-vulnerable-mcp-server/`, `security-tools/` w/ `mitre-caldera-training/`), `docs/` (`roadmap.md`, `architecture_blueprint.md`, `design_and_dev_process.md`, `setup/`, `log.md`), and GitHub Actions `.github/workflows/lab-gate.yml` (`10/10` labs verified green in `10–12s`).
  - Built zero-dependency **Walkthrough & Retina Receipts Factory** (`scripts/generate_walkthrough.py` + `scripts/generate_setup_scenes.py`) producing `@2x` Retina PNGs + illustrated `WALKTHROUGH.md` (Lab 01 live) and **Episode 00** Setup Guide + 6-scene YouTube VO sheet (`docs/setup/README.md`, `docs/setup/EPISODE_00_SCENES_AND_VO.md`).
  - Upgraded `scripts/preflight_check.py` to support **Podman OR Docker/OrbStack** (`--probe` mode + Windows WSL2/winget check), added Windows UAC elevation handoff (`exit code 50`) + Zero-Admin fallback to `AGENTS.md`, and completed live **Windows 11 + Podman `5.8.10`** benchmark (`docs/setup/windows_benchmark_log.md`: `31.3s` VM init, `11.9s` build, `148 MB` Lab 01 image).
  - **Completed on macOS (`feat/macos-podman-and-walkthroughs`)**: Cloned `learn-ai-with-happy` to `/Users/happylife/learn-ai-with-happy`, installed & benchmarked rootless **Podman `6.2.0` + `podman-compose 1.6.0`** on **Apple M5 (`arm64`, 24 GB Unified Memory)** ([`macos_benchmark_log.md`](file:///Users/happylife/learn-ai-with-happy/agentic-ai-security-labs/lab-setup/macos_benchmark_log.md): `22.51s` init w/ bundled **`libkrun 1.19.8` + `krunkit 1.3.2` + `molten-vk 1.4.2`** GPU stack, `11.62s` start, `5.14s` Lab 01 cold build, `173 MB` image, `0.39s` boot to `/health`, `2.83s` `podman compose up`), upgraded `preflight_check.py` (Podman AI Lab / `ramalama` + `libkrun` detection) + `generate_setup_scenes.py` (`02_preflight_macos_podman.png`), and rolled out upgraded *"Why → Exact Buttons to Click → Retina Screenshot → What It Accomplishes"* `WALKTHROUGH.md` + `50` `@2x` Retina PNGs across **all `10/10` OWASP × MITRE ATLAS labs (`01`–`10`)**.
  - Exported BJM Steve Sync Briefing (`.docx` + `.md`) to `G:\My Drive\BJM Summary Output\BJM_Steve_Sync_Briefing_2026-11-21.docx`.
  - Created private planning hub (`~/knowledge/learn-ai-with-happy/`) and 1-page personal skills cheat sheet (`~/knowledge/playbooks/my_top_skills.md`).
* **Beer Judge Mobile QA Consolidation (`github.com/beerjudgemobile/automation-testing` @ `069a1e3`) & Repo Sync**:
  - Migrated full git history and all `27` secret-scrubbed canonical QA suites (`7` unit, `5` widget, `3` live API/RLS, `12` E2E), BeerSmith/Dataset A fixtures, `.qa_secrets.example.json`, and OKF v0.2 docs from `testing-setup` (`1337b62`) into **`github.com/beerjudgemobile/automation-testing`** (`main` @ `069a1e3`).
  - Added agent-agnostic `AGENTS.md` Mac User Setup bootstrap, sibling repo auto-detection (`scripts/_resolve_project_dir.sh`), LF `.gitattributes`, and renamed `docs/steve/` → `docs/mac-user-setup/`.
  - Archived `beerjudgemobile/testing-setup` on GitHub, tagged `8ae6aec` as `archive/automation-testing-pre-migration` on `beerjudgemobilev1`, deleted old `Automation-Testing/*` branches, and fast-forwarded local Windows `beerjudgemobilev1` (`557d83b`) and `marketing` (`d1ea57f`).
  - Installed & configured `fb-community-manager` (`mcp-fb-page` + cross-platform Windows/macOS queue path) and `marketing-copy` skill on Windows.
* **Living Portfolio & Resume Engine (`C:\Users\benso\source\repos\living-portfolio`)**:
  - Scaffolded single-source **Living Resume & Executive Telemetry Bento Portfolio** (React 19 + TypeScript + Vite 8, Dark/Light themes, `@media print` Living Resume Sheet, 4-lens Role Switcher: *All Work* · *AI & Cloud Security* · *SecOps & Cyber Ranges* · *Product & Systems Builder*).
  - Built `scripts/sync_living_resume.py` with automated **OPSEC & PII Sanitization Gate (`7/7` verified)**, OKF v0.2 `log.md` Engineering Pulse aggregator (`8` milestones), optional Google Cloud Skills Boost badge parser, and automated exports (4 role-tailored ATS Markdown resumes, LaTeX `.tex`, and `GITHUB_PROFILE_README.md`).
  - Verified clean TypeScript + Vite production build (`2.28s`), copied `7` vetted visual proof assets (`agentic-sec-lab` scorecards/heatmaps + `marketing` mobile cards), initialized local git repo on `main`, and registered the project in `~/knowledge/index.md`.
  - **Next Session Backlog**:
    1. Update **current role** (not reflected in the 2025 resume PDF) in `data/profile.json` & `data/experience.json`.
    2. Add omitted earlier career roles — **Epoch Internet** and **CSU Office of the Chancellor** (cross-referencing older resume PDFs in `Downloads` / Ben's notes) — into `data/experience.json` and re-run `npm run sync`.
    3. Review live UI & copy, commit initial repo, push to `github.com/bsookying/living-portfolio`, and enable GitHub Pages.
* **LogSimv2 (`C:\Users\benso\source\repos\LogSimv2`)**:
  - Cloned `bsookying/LogSimv2` (`origin/main` @ `7ddd64b`, `upstream/main` `phreezone/LogSimv2` @ `3c27a12` incl. `v2.8`) and audited fork divergence (`6` commits ahead for Settings UI v4 patch scripts; `52` commits behind upstream).

---

## 2026-11-20 (Late Night) - Live Facebook Page Connected (`Expires: NEVER`), Concept 3 Locked & Unified `BJM Marketing Studio` Built

* **Marketing (`github.com/beerjudgemobile/marketing`)**:
  - **Official Concept 3 (`concept03_brewfather_sync_4x5.mp4`, `47.0s`)**: Built 100% Brewfather-focused `4:5` video ad (`campaigns/grain-to-glass-fb/concept3_plugin.py`) completing the 3-ad Grain-to-Glass suite (`Concept 1` + `Concept 2` + `Concept 3`), documented in [`grain_to_glass_fb_ads.md`](file:///Users/happylife/marketing/knowledge/campaigns/grain_to_glass_fb_ads.md).
  - **Unified `BJM Marketing Studio (Facebook + YouTube)` (`studio.sh` / `studio.bat`, `http://127.0.0.1:8765`)**: Built self-contained [`scripts/fb_page_service.py`](file:///Users/happylife/marketing/scripts/fb_page_service.py) + [`scripts/fb_studio_ui.js`](file:///Users/happylife/marketing/scripts/fb_studio_ui.js) with realistic Facebook Mobile Feed Previews, **Dual Co-Founder Sign-Off (`Ben ✓ + Steve ✓` required to unlock scheduling)**, Meta Graph API `v21.0` server-side scheduling, external Homebrew Group copy-paste tracker, and live Page feed/comment triage, documented in [`bjm_marketing_studio_and_fb_scheduler.md`](file:///Users/happylife/marketing/knowledge/playbooks/bjm_marketing_studio_and_fb_scheduler.md).
  - **100% Visual 20-Item Queue (`campaigns/community-page/`)**: Generated 4 text-free brewhouse photos + rendered 14 custom `1080×1350` (`4:5`) poll, sensory-tip, weekend check-in, and brand-free group cards via [`scripts/render_community_page_cards.py`](file:///Users/happylife/marketing/scripts/render_community_page_cards.py) (`0` guardrail/fold issues across all 20 items).
* **Portable AGY Global Workspace (`github.com/bsookying/agy-workspace`)**:
  - Connected live **Beer Judge Mobile Facebook Page (`477952378732661`)** via Meta App `1660090715855369` with a never-expiring Page Access Token (`~/.gemini/config/.fb_page_secrets.json`, `0600`, all 7 Page + Business Portfolio scopes) and hardened `fb_page_cli.py` + `fb_mcp_server.py` (`importlib.reload`, `debug_token` scope inspection, `v21.0` insights metrics, and unified `post_queue.json` schema).

---

## 2026-11-20 (Evening) - Baked `fb-community-manager` Plugin, `marketing-copy` Skill & Weekly Quota Pacing Gate into Portable AGY Setup

* **Portable AGY Global Workspace (`github.com/bsookying/agy-workspace`)**:
  - **New Global Plugin — `fb-community-manager` (`~/.gemini/config/plugins/fb-community-manager/`)**: Packaged `plugin.json`, `rules/AGENTS.md` (human-in-the-loop `confirm_live` approval gate, 70/30 brewer community mix, non-promotional Homebrew Group etiquette), `skills/fb-community-page/SKILL.md` + `references/meta_graph_setup.md`, and zero-dependency `scripts/fb_page_cli.py` + `fb_mcp_server.py` (`mcp-fb-page` registered in `~/.gemini/config/mcp_config.json`). Secrets live strictly in local gitignored `~/.gemini/config/.fb_page_secrets.json` (`0600`).
  - **New Global Skill — `marketing-copy` (`~/.gemini/config/skills/marketing-copy/`)**: Spoken video scriptwriting & social ad rules plus deterministic linter `scripts/audit_ad_copy.py`.
  - **Mandatory Per-Task Model Fitness + 5-Hour & 7-Day Weekly Daily Allocation Gate (`~/.gemini/config/GEMINI.md`, `~/knowledge/scripts/log_model_usage.py`)**: Upgraded `log_model_usage.py` to read exact `PLANNER_RESPONSE.model` IDs from `transcript.jsonl`, track server weekly reset anchors (`Week Start → Week End`), and compute `Recommended Safe Daily Allocation = Remaining Weekly Quota ÷ Days Left` across `GEMINI` and `CLAUDE/GPT` pools.
  - **Upgraded `sync_agy.py`**: Added automatic `plugins/` directory synchronization (sanitizing `{{HOME}}` paths and excluding `.fb_page_secrets.json`) alongside `GEMINI.md`, `skills/`, `mcp_config.template.json`, and `~/knowledge/`.
* **Marketing (`marketing`)**:
  - Completed the **3-Model Controlled Bake-Off** on Concept 2 (`Argon` `9.56/10` vs. `Carbon` `8.80/10` vs. `Hydrogen` `5.45/10`), locked **Official Concept 2** (`concept02_recipe_tweak_4x5.mp4`, `48.2s`), upgraded **Official Concept 1** (`concept01_grain_to_glass_4x5.mp4`, `46.4s`) to the Synced-Screenshot Edition, and seeded [`campaigns/community-page/post_queue.json`](file:///Users/happylife/marketing/campaigns/community-page/post_queue.json).

---

## 2026-11-20 - Onboarded `LogSimv2` (`bsookying/LogSimv2`) & Built OKF v0.2 Knowledge Bundle

* **LogSimv2 (`LogSimv2`)** — Cloned to `/Users/happylife/LogSimv2` (`main` at `7ddd64b`, forked from `phreezone/LogSimv2` at merge base `cec0e22`):
  - Audited the full repository across core engine (`log_simulator.py`, `config.json`), 54 files in `modules/` (25 auto-discovered generators, 23 shared helpers/engines, 6 `xdr_orchestration` purple-team files), 14 files in `integrations/` (6 transports with automatic Cribl fallback, XSIAM Public API & correlation rule lifecycle scripts, OpenAPI/Postman, 20-tool FastMCP server), Flask SPA dashboard (`dashboard/`), Docker/GHCR/CloudFormation/Terraform IaC, and `157` JSON artifacts in `XSIAM imports/`.
  - Authored complete Google OKF v0.2 knowledge bundle at [`/Users/happylife/LogSimv2/knowledge/index.md`](file:///Users/happylife/LogSimv2/knowledge/index.md) (`13` files across `architecture/`, `app/`, `playbooks/`, plus root `index.md` and `log.md`) and registered the project in [`~/knowledge/index.md`](file:///Users/happylife/knowledge/index.md).
  - Documented key fork state: all 6 fork commits add standalone `/opt/logsim` Settings UI patch scripts (`patch_settings_final.py`, `patch_settings_v3.py`, `patch_settings_v4.py`) not yet merged directly into `dashboard/app.py` / `dashboard/templates/index.html`, while `upstream/main` (`3c27a12`, incl. `v2.8`) is 52 commits ahead.

---

## 2026-11-16 - Windows AGY Plugin & MCP Stack Setup, Stitch Deduplication & Cross-Platform Sync Upgrade (`bsookying/agy-workspace`)

* **MCP Server Stack Wired Up (`~/.gemini/config/mcp_config.json` & `gemini-config/mcp_config.template.json`)**:
  - Registered and verified **`dart-flutter`** (`dart mcp-server`), **`supabase`** (`https://mcp.supabase.com/mcp`), **`revenuecat`** (`https://mcp.revenuecat.ai/mcp`), and **`chrome-devtools`** (`npx -y chrome-devtools-mcp@latest`), while preserving **`stitch`**, **`mcp-lambdatest`**, and **`mcp-adb`** across hosts.
* **CLI Plugins Installed & Stitch Deduplicated (`~/.gemini/config/plugins/`)**:
  - Installed **`revenuecat`** (`26` skills) and **`revenuecat-play-billing`** (`20` skills) from [`RevenueCat/ai-toolkit`](https://github.com/RevenueCat/ai-toolkit), deduplicated `Stitch`'s MCP server, added `youtube-manager` skill, and authored [`~/knowledge/playbooks/agy_plugins_and_mcp_setup.md`](./playbooks/agy_plugins_and_mcp_setup.md).

---

## 2026-11-16 - Session Handover: Portable AGY Workspace (`bsookying/agy-workspace`), Dual-Pool Quota Monitor, Branch Separation & Brewfather Batch #1 E2E

* **Portable AGY Global Workspace (`github.com/bsookying/agy-workspace`)**:
  - Authenticated GitHub CLI (`gh`) to **`bsookying`** alongside the existing `beerjudgeben` token and created [`/Users/happylife/knowledge/scripts/sync_agy.py`](file:///Users/happylife/knowledge/scripts/sync_agy.py) to synchronize `~/.gemini/config/` (`GEMINI.md`, `skills/`, sanitized `mcp_config.template.json`) and `~/knowledge/` (`index.md`, `log.md`, `model_usage_log.md`, `scripts/`) with the private repo [`github.com/bsookying/agy-workspace`](https://github.com/bsookying/agy-workspace).
  - Calibrated account quota ceilings (`bensookying@gmail.com`) in [`/Users/happylife/knowledge/scripts/log_model_usage.py`](file:///Users/happylife/knowledge/scripts/log_model_usage.py) and [`/Users/happylife/knowledge/scripts/quota_budget_config.json`](file:///Users/happylife/knowledge/scripts/quota_budget_config.json) (**5-Hour `GEMINI MODELS` Limit = `22.03 cr`**, **Weekly Limit = `634.40 cr`**, plus separate `100%` `CLAUDE AND GPT MODELS` pool) and wired automatic subagent routing (`Argon` `1.00x`, `Carbon` `0.25x`, `Hydrogen` `0.08x`) and GitHub sync into [`/Users/happylife/.gemini/config/GEMINI.md`](file:///Users/happylife/.gemini/config/GEMINI.md).
* **Beer Judge Mobile (`beerjudgemobilev1`)**:
  - Pushed clean production App Code (`0006001`) + [`STEVE_RELEASE_NOTES.md`](file:///Users/happylife/beerjudgemobilev1/STEVE_RELEASE_NOTES.md) + [`supabase/STEVE_SUPABASE_HANDOVER.md`](file:///Users/happylife/beerjudgemobilev1/supabase/STEVE_SUPABASE_HANDOVER.md) + `'BeerSmith'` import button rename + `StyleSelectorCopyWidget` Classic/Free Style confirmation for imported recipes + post-insert `batches.batch_number` preservation + History/Scoresheet navigation ergonomics (`Back to Feedback` / `Back to History` / `Home`) to **`origin/main`**.
  - Separated and pushed QA automation suites under **`origin/Automation-Testing/android-testing`** and **`origin/Automation-Testing/ios-testing`** (`6e28083`), including the BeerSmith sample fixtures (`testing/fixtures/beersmith/`), `seed_beersmith_samples.sh`, `beersmith_e2e_test.dart`, `history_navigation_e2e_test.dart`, `run_ios_suite.sh` / `run_android_suite.sh` updates, and verified E2E execution across both Android (`Pixel_8_API_37`) and iOS (`iPhone 18 Pro`).
* **Marketing (`marketing`)**:
  - Integrated **Google Cloud Text-to-Speech API** (`en-US-Chirp3-HD-Charon`) into `yt_studio.sh`, captured `youtube/raw_assets/bjm_batch1_real.mp4` (`180s` 1080p emulator recording of Batch #1), and committed Video #1 / Video #2 prototypes (`1feb26c` on `origin/main`) for visual refinement next session.

---

## 2026-11-15 - Session Handover: Cross-Platform QA Hub (`testing/`), Master Scenarios Matrix, Dashboard Fix & Live Brewfather Pro Evaluation (`qa-testing` / `ios-testing`)

* **Beer Judge Mobile (`beerjudgemobilev1`)** — Pushed to `origin/qa-testing` and `origin/ios-testing`:
  - Created the Cross-Platform QA Hub (`testing/`) with organized `test/unit/`, `test/widget/`, and `test/live_api/` suites (`57/57` passing), runner scripts (`testing/scripts/`), and platform-split reports (`testing/results/shared/`, `testing/results/ios/`, `testing/results/android/`).
  - Upgraded the QA suite to cover the 2×2 Master Scenarios Matrix (`EZ` vs `Pro` × `Classic Style` vs `Free Style`), Simulated QR Code Scanning (`MethodChannel('flutter_barcode_scanner')`), Pro (`/50`) & EZ (`/5 ★`) PDF generation (`fill_pdf_new`) + email delivery (`send_mail`), and 100% unlocked History (`Requests` tab + Reprint QR + `Feedback list` + `Feedback` tab).
  - Fixed `styleIdFromBrewfatherStyle()` in `lib/custom_code/actions/brewfather_api.dart` to prioritize `categoryNumber` (`"18"`) over `category` (`"Pale American Ale"`), and verified the full live Brewfather Recipe (`"Sample Blonde Ale"` `18A`) -> 5-Step Pro Evaluation (`44/50`, `judgeEvalId: 46896f74-ab61-4510-98b9-e9087322c223`) + PDF/Email Scoresheet + 2-Way Sync cycle.
  - Updated `DashboardWidget`'s `+ Earn (30s Ad)` button to dark espresso text (`#1F140E`) on light warm cream (`#FDF1E6`) with `148px` max-width constraint to eliminate contrast and overlap issues on `360px` phones.
  - **Next Session Resume Point**: Click **"Brew"** on `"Sample Blonde Ale"` in Brewfather to start Batch #1 (with `Edit Batches` API key scope enabled), then run `flutter test test/live_api/live_brewfather_full_cycle_test.dart --dart-define=KEEP_TEST_DATA=true --reporter expanded` to write the `44/50` Pro Evaluation into the Batch's **Tasting Notes** (`tasteNotes` & `tasteRating`) and inspect it live in Brewfather.

---

## 2026-11-08 - 7-Episode YouTube Feature Deep-Dive Playlist & Shorts Series Pushed (`main`)

* **Marketing (`marketing`)** — Built and pushed to `origin/main` ([`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing)):
  - Authored `scripts/compose_youtube_video.swift`, `scripts/render_youtube_playlist.py`, and `scripts/generate_youtube_guide.py` to render multi-chapter `16:9` (`1920×1080` H.264) YouTube videos with clean Chapter Title Cards, `0.28s` crossfades, chapter-synchronized Timed On-Screen Callout Stages, CTA End Slates, and automatic `00:00` YouTube Chapter timestamp export.
  - Produced all **7 Full `16:9` Feature Deep-Dive Episodes** (`youtube/episodes/ep01..ep07.mp4`), **7 Paired `9:16` (`1080×1920`) YouTube Shorts** (`youtube/shorts/short_ep01..ep07.mp4`), **7 Custom `16:9` (`1920×1080`) High-CTR Thumbnails** (`youtube/thumbnails/thumb_ep01..ep07.png`), animated GIF previews (`youtube/previews/`), and master publishing kit [`YOUTUBE_PLAYLIST_GUIDE.md`](file:///Users/happylife/marketing/YOUTUBE_PLAYLIST_GUIDE.md) (`0` third-party certification trademark strings).
  - Mastered all 14 MP4s (`scripts/produce_youtube_audio_edition.py` + `scripts/mux_audio_mp4.swift`) with `48 kHz` `192 kbps` Stereo AAC audio combining **Studio Neural TTS Narration (`en-US-AndrewMultilingualNeural`)** + **100% Original Content-ID-Safe Acoustic Brewhouse Background Music** with lookahead sidechain ducking and VO-locked chapter timestamps.

---

## 2026-11-07 - Redone 4-Week Facebook Homebrew Group Campaign & Repo Push (`main`)

* **Marketing (`marketing`)** — Reorganized `/Users/happylife/marketing` & pushed to `origin/main` ([`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing)):
  - Built and rendered all 4 weeks across **iPhone 18 Pro (iOS)** and **Google Pixel 8 (Android)** with zero `"BJCP"` trademark strings and zero `"Test Ad"` banners:
    - **Week 1 (`week-01-meet-beer-judge-mobile`)**: Flagship Re-Introduction (*"Beyond 'Tastes Good, Man!'"*) — `4:5` framed silent-scroll MP4s + GIFs + 2-card `4:5` sets on iOS & Android.
    - **Week 2 (`week-02-recipe-import`)**: Relocated 2-way Brewfather sync & BeerSmith/BeerXML spotlight (`10` `4:5` cards + `6` framed `4:5` MP4s + GIFs).
    - **Week 3 (`week-03-two-phones-one-pour`)**: Synchronized **Dual-Phone Split-Screen `4:5` MP4s** (`compose_dual_framed_mp4.swift`) across `cross_platform/` (`iPhone 18 Pro` Brewer + `Google Pixel 8` Taster), `ios/`, and `android/`.
    - **Week 4 (`week-04-blind-flights-and-modes`)**: Anonymous Blind Flights, EZ vs 50-Point Pro modes, and Off-Flavor Consensus (`Diacetyl (2)`) — `4:5` framed MP4s + GIFs + 2-card `4:5` sets on iOS & Android.
  - Added master [`CALENDAR_AND_COPY_DECK.md`](file:///Users/happylife/marketing/CALENDAR_AND_COPY_DECK.md), visual gallery [`README.md`](file:///Users/happylife/marketing/README.md), and OKF v0.2 documentation (`four_week_reintro_rollout.md`).

---

## 2026-11-07 - Marketing Repository Initialized & Cross-Platform Recipe Import Kit Pushed (`main`)

* **Marketing (`marketing`)** — Registered at `/Users/happylife/marketing` & pushed `7c034bd` to `origin/main` ([`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing)):
  - Initialized repository with Google OKF v0.2 documentation (`knowledge/`), inline visual preview gallery (`README.md`), and portable iOS/Android capture & video-compositing scripts (`scripts/`).
  - Published `campaigns/2026-11-recipe-import/` across **iPhone 18 Pro (iOS)** and **Google Pixel 8 (Android)**:
    - `10` framed `4:5` (`2160×2700`) Facebook Homebrew Group carousel cards (`ios/facebook_cards/` & `android/facebook_cards/`).
    - `6` framed `4:5` (`1080×1350` H.264) silent-scroll Facebook MP4 videos + GIF previews (`ios/framed_videos/` & `android/framed_videos/`).
    - `12` raw `9:41` lossless screenshots + `6` raw fullscreen MP4 clips + GIFs, plus `copy_and_posting_guide.md` (`0` `"BJCP"` trademark strings).

---

## 2026-11-07 - Full App Hardening (#1–#7), Settings Provider Switcher, & Cross-Platform Push (`ios-testing`)

* **Beer Judge Mobile v1 (`beerjudgemobilev1`)** — Pushed `0020108` to `origin/ios-testing`:
  - **Community-Balanced History Monetization & 16-Modal WCAG Overhaul**: Expanded active History window to `5` unfiltered brews and `5` free reviews/batch, made volunteer judge PDF exports 100% free (`Feedback` tab + `judge_id == currentUserUid`), dropped single unlocks to `1` video ad or `1` Beer Credit (plus 1-Credit whole-batch unlock), removed every-5th-card History banners, and upgraded all 16 modals/sheets to `20–21px w800` titles and solid `48–52dp` `#2B1B12` / `#B54414` buttons.
  - **#1 Security Hardening**: Added `supabase/migrations/20261107_security_rls_and_judge_lookup.sql` (owner-only RLS on `users_data`, `security_invoker = true` on `user_view`, `public_judge_profiles`, and `lookup_judge_by_email` `SECURITY DEFINER` RPC), wired `lookupJudgeByEmail()` across `RequestFeedbackSummaryWidget`, and added `isAuthorizedQaTester()` (`false` in `kReleaseMode`) in `credit_gate.dart`.
  - **#2 2-Way Brewfather Sync Fix**: Added `supabase/functions/sync-brewfather-feedback/index.ts` to resolve the brewer's credentials server-side, fixed `FeedbackSummaryProWidget` passing `totalScore` (`/50`) instead of `overallScore` (`/10`), added `'PRO'` vs `'EZ'` (`1–5 ★`) scale handling in `brewfather_api.dart`, and enforced anonymous judge privacy.
  - **#3 Global WCAG 2.1 AA/AAA Root Theme**: Upgraded `LightModeTheme` (`primary: #BE4B18`, `primaryText: #1C1917`, `secondaryText: #57504A`, `secondary: #3D6155`) and `ThemeTypography` (`14px` `bodyMedium`, `16px` `bodyLarge`, `w500+` labels), preserving `#F49D6B` on `#332211` dark espresso headers.
  - **#4 Cloud-Synced Paid Unlocks**: Added `supabase/migrations/20261107_user_unlocks_sync.sql` (`public.user_unlocks`) and `syncUserUnlocksFromCloud()` + user-scoped local `SharedPreferences` caching in `credit_gate.dart`.
  - **#5 Batch Sensory Consensus Card**: Added `BatchConsensusSummaryCard` (`BatchConsensusStats`) at index `0` of `RequestSummaryWidget` (`Feedback list` tab) showing mean score, quality tier, 5-category sub-scores, and deduplicated off-flavor counts.
  - **#6 Unified Paywall Flows**: Added `Monthly` (`$4.99/mo`) | `Annual · Save 33%` (`$39.99/yr`) toggle + `IgnorePointer` SVG fix to `PaywallWidget`, and replaced cold onboarding paywall with `WelcomeAllowanceSheet` (`0` `"BJCP"` strings).
  - **#7 Parallel Loads, Pull-to-Refresh & Realtime**: Parallelized startup/history queries with `Future.wait`, added `RefreshIndicator` to `HistoryWidget` & `RequestSummaryWidget`, and subscribed `RequestSummaryWidget` to a Supabase Realtime `PostgresChangeFilter` channel on `evaluations` (`batch_id`).
  - **Settings `API Integrations` Provider Switcher**: Replaced stacked Brewfather + BeerSmith cards in `ProfileSettingsCopyWidget` with a segmented `Brewfather` | `BeerSmith / XML` switcher, cached `_userViewFuture`, collapsible Brewfather help accordion, conditional `Disconnect Brewfather` button, and a point-of-use `?` export-help sheet beside `Upload BeerSmith File` on `RequestEvaluationWidget`.
  - **Automated Tests**: `43/43` unit & widget tests passing (`test/`).
* **Testing Setup (`testing-setup`)** — Pushed `a78d35d` to `origin/ios-testing`:
  - Updated `integration_test/examine_scoresheet_test.dart` and `integration_test/e2e_ios_scenarios_test.dart` to cover all new UI/monetization flows and the `Brewfather | BeerSmith / XML` switcher.
  - Updated `scripts/run_all_tests.sh` (multi-file support) and `scripts/run_ios_all_tests.sh` (pre-install `Runner.app` TCC photo permission preservation).
  - Updated `HANDOVER.md` and OKF v0.2 documentation; verified `examine_scoresheet_test.dart` + `e2e_ios_scenarios_test.dart` passing end-to-end on both **iPhone 18 Pro (`iOS 27.2`)** and **Pixel 8 (`API 37`)**.

---

## 2026-11-01 - macOS 27.2 Upgrade, Xcode 27.2 Toolchain, & Full iOS Simulator Test Parity

* **Host & Toolchain Upgrade**:
  - Upgraded host to **macOS 27.2** (`Build 26B123`, Apple M5), installed **Xcode 27.2** (`Build 27B52`) and `mas` (`7.0.0`), and achieved 100% green `flutter doctor -v`.
  - Disabled Flutter 3.47 SwiftPM (`flutter config --no-enable-swift-package-manager`) for `google_mobile_ads` + `webview_flutter_wkwebview` CocoaPods alignment (41 pods installed).
* **Beer Judge Mobile v1 (`beerjudgemobilev1`)** — Pushed `f48222c` to `origin/ios-testing`:
  - Extended `run_app.sh` (`--ios`) and `stop_app.sh` (`--ios` / dual-platform shutdown) for `iPhone 18 Pro` (`iOS 27.2` / `DeviceHub.app`).
  - Fixed two iOS-specific issues uncovered during E2E testing: added `NSPhotoLibraryAddUsageDescription` to `ios/Runner/Info.plist` (preventing TCC `SIGABRT` when saving QR PNGs via `Gal.putImageBytes`) and clamped `QrCodeGenerator` (`lib/custom_code/widgets/qr_code_generator.dart`) via `LayoutBuilder` + `Flexible` (resolving a 36px bottom `RenderFlex` overflow on iPhone safe-area viewports).
  - Added OKF v0.2 playbook `knowledge/playbooks/ios_simulator_setup.md` and synced `integration_test/e2e_ios_scenarios_test.dart`.
* **Testing Setup (`testing-setup`)** — Pushed `9849150` to `origin/ios-testing`:
  - Achieved full iOS parity with Android test scripts: `scripts/setup_ios_simulator.sh`, `scripts/run_ios_smoke_test.sh`, `scripts/run_ios_all_tests.sh`, and `--ios` flags on existing runners, plus automatic `xcrun simctl privacy` photo-library TCC grants.
  - Added `integration_test/e2e_ios_scenarios_test.dart` covering Credit Balance & Settings/API Integrations, BeerXML/BeerSmith multi-recipe import + Anonymous Brewer/Location toggle + Download QR to Photos + Duplicate Batch modal, 4-step EZ Sensory Review submission, and 50-point Pro BJCP 5-tab Scoresheet verification.
  - Verified **4/4 integration suites passing (`ALL iOS TESTS PASSED! (4/4)`)** on iOS 27.2 with 0 analyzer issues.

---

## 2026-10-10 - Portfolio Initialization & OKF Federated Architecture Setup

* **Master Catalog Setup**:
  - Established central Google OKF v0.2 Master Workspace Portfolio Catalog at `~/knowledge/index.md`.
  - Registered primary project: **Beer Judge Mobile v1** (`/Users/happylife/beerjudgemobilev1`).
  - Catalog tracks project location, repository URL, active Git branch (`v1plusAPIs`), tech stack, current status, and direct links to the project's local OKF bundle.
* **Beer Judge Mobile v1 Handover Status**:
  - Pushed commit `6142a13` to `origin/v1plusAPIs`.
  - Implemented Settings Two-Tab layout, live Brewfather REST API health check, Disconnect confirmation modal, and navigation bug fixes.
  - Hardened Tri-Tier credit monetization with persistent Dashboard credit card and adaptive banner ads.
  - Current prioritized next steps: 1) End-to-end recipe import verification, 2) Rewarded ad & credit deduction verification, 3) Brewfather field mapping enhancements.

---

## 2026-10-11 - Testing Setup Project Registration & Toolchain Federation

* **Testing Setup Repository Registered**:
  - Registered [`github.com/beerjudgemobile/testing-setup`](https://github.com/beerjudgemobile/testing-setup) at `/Users/happylife/testing-setup` in the Master Catalog.
  - Designed as the central, turnkey test automation repository enabling Steve and AI coding agents (Cursor, Antigravity, Claude Code) to replicate the complete cross-platform test harness.
  - Houses automated emulator provisioning scripts, Android Studio & ADB MCP server configs, LambdaTest cloud execution specs, and the canonical **Dataset A** reference blueprint (*Uncle Bens Jam* / 64 beers / 132 evaluations / multi-judge scoresheets).
* **Scoresheets, Request Lifecycle, & Portability Documented**:
  - Formalized dual evaluation architectures: Pro BJCP Scoresheets (50-point rubric across 5 tabs: Aroma /12, Appearance /3, Flavor /20, Mouthfeel /5, Overall /10, tier badges, fault tags) and EZ Scoresheets (1–5 star ratings, tasting notes, PDF summaries).
  - Documented complete feedback request creation lifecycle (EZ vs Pro selection, paywall verification via `ensureCreditOrPaywall`, database writes, and dynamic short link generation).
  - Detailed Test Data Portability architecture (version-controlled fixtures in `fixtures/`, offline Supabase Docker execution, and CLI seeders) using *Czech Trail Boss* (18 evaluations from 10 distinct brewers) as the multi-reviewer benchmark.
  - Added dedicated operational playbooks for examining scoresheets and creating feedback requests.
* **Community-First Monetization Economy Finalized**:
  - Established lifetime free allowance: **2 Free EZ Requests** and **1 Free PRO Request** (3 batches total).
  - Finalized the "Review Reveal" mechanic: first 3 reviews on any batch are free & visible; reviews 4+ are completely blurred (mystery), requiring **3 rewarded video ads to permanently unlock 1 review** (or Pro subscription to bypass).
  - Adopted unified **$0.99 Beer Credits** (usable for EZ or PRO), **3-Pack for $2.49**, and **$39.99/yr Pro Subscription**, framed with authentic craft community messaging.
  - Locked in **History Page Rules**: **3 video ads for printable PDF export**; **last 3 beers active in History** (brews #4+ moved to Brewery Archive, Pro access only).
  - Locked in **Recipe Auto-Import Rules**: **2 free lifetime Brewfather imports on us**, then 1 Beer Credit ($0.99) or Pro subscription.
  - Locked in **Ad Placements**: Zero ads on BJCP style guidelines/resources (strict copyright exemption); adaptive banners on Dashboard and History; transition ads (interstitials) on action completion.
  - Flagged for discussion with Steve: Mobile Web Review Form vs. App Store download for casual festival QR code reviewers.

