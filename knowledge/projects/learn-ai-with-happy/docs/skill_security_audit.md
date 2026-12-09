---
type: Audit
title: "Third-Party Agent Skill Security Audit & Overlap Evaluation"
description: Read-only security, API-key, and scraping audit covering Visualize, antialgorithm, video-explainer, and all 10 TubeLabHQ/youtube-research-skills with zero third-party installations.
tags: [security, audit, agent-skills, supply-chain, opsec, learn-ai-with-happy, okf, tubelab, youtube-os]
status: active
timestamp: 2026-12-01T06:35:00Z
---

# Third-Party Agent Skill Security Audit & Overlap Evaluation

Read-only security audit and functional evaluation of third-party AI agent skills against the local `@learnaiwithhappy` Windows production stack with **zero third-party installations**:

- **Part I (Sections 1–7):** `Aaryan1524/Visualize` (**Adapt-Only**), `mankidev/antialgorithm` (**Adapt-Only**), and `petergyang/video-explainer` (**Reject**) — `0/3` installed locally.
- **Part II (TubeLab 10-Skill Audit):** All 10 skills in `TubeLabHQ/youtube-research-skills` (**`0/10` Install · `10/10` Adapt-Only · `0/10` Reject**) — `0/10` installed locally (`60/60` path checks `False`); extract tool-agnostic research rubrics into [`docs/youtube-os/`](./youtube-os/index.md) while rejecting paid TubeLab MCP/API dependencies, `"Without TubeLab"` scraping/`yt-dlp` fallbacks, unescaped HTML artifacts, and `"cash cow"` faceless presets.

---

## 1. Executive Verdict Summary

| Repository | License | Installation Footprint | Overlap with Local Stack | Verdict | Action |
|:---|:---|:---|:---|:---|:---|
| `Aaryan1524/Visualize` | MIT | Node + `puppeteer-core` (`^25.17.0`), `three` (`0.187.0`), `kokoro-js` (`1.2.1`), `react` (`^19.3.1`), Chromium + remote ONNX model downloads | Medium (~45%): local stack already has Playwright/Pillow/FFmpeg + `explainer_templates.py`, `visual_engine.py`, `stitch` | **Adapt-Only** | Do not install; extract single-source model, DOM/console preflight, and blind SHA-256 review seal into Python/Playwright. |
| `mankidev/antialgorithm` | MIT | Python 3 + `numpy`, `Pillow`, plus `rsvg-convert` or `cairosvg` (native Cairo DLLs) and `~/.local/state/antialgorithm/history.jsonl` | Low-Medium (~25%): local `marketing-copy` + `youtube-studio-production` cover creative/visual gates without XDG/Cairo friction | **Adapt-Only** | Do not install; extract zero-dep "name default cliché then pivot" heuristic and layout/contrast preflight concepts. |
| `petergyang/video-explainer` | MIT + Inter SIL OFL | `npx skills add ... --global --yes` + POSIX `setup.sh`, Node 22+ HyperFrames (`0.9.x`), ~390 MB Chrome, ~980 MB Kokoro + Parakeet (~1.4 GB), `yt-dlp`, `~/.config/video-explainer/.env` | High (~90%): directly duplicates `produce_track1.py`, `visual_engine.py`, `studio_viewer.py`, `explainer_templates.py` | **Reject** | Never install; conflicts with `>= 8:30` YPP NotebookLM Hybrid format, introduces `yt-dlp` URL risk, POSIX bash, and global `.env` key exposure. |

* **Audit Scope Transparency Caveat:** All three third-party repositories were evaluated **read-only** via indexed public metadata, manifest/script specifications, and direct comparison against local repository files without cloning repositories or executing untrusted install/setup scripts (`setup.sh`, `npm install`, `npx skills add`). Exact `HEAD` commit SHAs and unindexed source lines were not fetched directly from GitHub inside the sandbox; Section 7 includes a read-only GitHub API commit-pinning check for future re-audits.

---

## 2. Live Non-Installation Verification (Clean Host Evidence)

Read-only filesystem checks executed across all seven local skill, plugin, and agent configuration directories confirm a clean host baseline with **zero** third-party installations from the audited repositories:

| Inspected Directory | Exists | Top-Level Items | Target Skill Matches (`visualize\|antialgorithm\|video-explainer\|...`) |
|:---|:---|:---|:---|
| `C:\Users\benso\.gemini\config\skills` | `True` | `7` | `0` |
| `C:\Users\benso\.gemini\config\plugins` | `True` | `11` | `0` |
| `C:\Users\benso\.gemini\antigravity-cli\skills` | `True` | `26` | `0` |
| `C:\Users\benso\.gemini\skills` | `True` | `1922` | `0` |
| `C:\Users\benso\skills-library` | `True` | `1867` | `0` |
| `C:\Users\benso\.claude` | `True` | `4` | `0` |
| `C:\Users\benso\.agents` | `False` | `0` | `0` |

* **Explicit Path Existence (`18/18` False):** Testing `{visualize, antialgorithm, video-explainer}` across all six root skill directories (`config\skills`, `.gemini\skills`, `antigravity-cli\skills`, `skills-library`, `.claude\skills`, `.agents\skills`) returned **`False`** for every path.
* **Substring & Config Hygiene Check:** Broader wildcard matching (`visual|anti|video|explain|aaryan|manki|peter`) surfaced only unrelated pre-existing library items (`anti-deception`, `anti-reversing-techniques`, `anti-sleep`, `anti-sycophancy`, `antigravity-*`, `code-documentation-code-explain`, `explain-like-socrates`, `high-end-visual-design`, `lightning-factory-explainer`, `logic-explain`, `pydantic-*`, `seek-and-analyze-video`, `ui-visual-validator`, `video-content-extractor`, `videodb`, `videodb-skills`, `visual-emotion-engineer`, `google-antigravity-sdk`). `C:\Users\benso\.claude\settings.json` contains only `{"theme": "dark-daltonized"}`.

Reproducible PowerShell non-installation check:

```powershell
$paths = @(
  'C:\Users\benso\.gemini\config\skills',
  'C:\Users\benso\.gemini\config\plugins',
  'C:\Users\benso\.gemini\antigravity-cli\skills',
  'C:\Users\benso\.gemini\skills',
  'C:\Users\benso\skills-library',
  'C:\Users\benso\.claude',
  'C:\Users\benso\.agents'
)
foreach ($p in $paths) {
  $exists = Test-Path $p
  $count = if ($exists) { (Get-ChildItem -Path $p -Force -ErrorAction SilentlyContinue | Measure-Object).Count } else { 0 }
  $hits = if ($exists) { Get-ChildItem -Path $p -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'visualize|antialgorithm|video-explainer|video_explainer|Aaryan1524|mankidev|petergyang' } } else { @() }
  [PSCustomObject]@{ Path = $p; Exists = $exists; TopLevelItems = $count; TargetSkillMatches = ($hits | Measure-Object).Count }
}
```

---

## 3. Security Threat & Hygiene Matrix

| Security / Hygiene Dimension | `Aaryan1524/Visualize` | `mankidev/antialgorithm` | `petergyang/video-explainer` |
|:---|:---|:---|:---|
| **1. Install / Supply-Chain Surface** | Large Node dependency tree (`puppeteer-core`, `three`, `kokoro-js`, `katex`, `react`, `esbuild`, `typescript`) + Chromium download + ONNX TTS weight fetch. | Small Python footprint (`numpy`, `Pillow`), but requires external `rsvg-convert` binary or native Cairo DLLs (`cairosvg`) and promotes `npx skills add`. | High-risk auto-confirm installer (`npx skills add ... --global --yes`) + POSIX `setup.sh` downloading ~390 MB Chrome, Three.js cache, venv, and ~980 MB voice models (~1.4 GB total). |
| **2. External Network / Arbitrary URL Risk** | `studio-voice.mjs` (`kokoro-js`) fetches remote ONNX model weights on first run if uncached. | Core Python scripts (`seed.py`, `rough.py`, `check.py`) make zero network calls after install. | `media.py` invokes `yt-dlp` and fetches arbitrary web/Wikimedia URLs (parser/SSRF surface + YouTube ToS/copyright risk); `capture.py` drives headless Chrome against target URLs. |
| **3. Shell / Subprocess & Browser Execution** | `check-studio.mjs` executes agent-generated HTML/WebGL/JS inside headless Chromium (`puppeteer-core`). | `check.py` shells out to `rsvg-convert` (or invokes native Cairo via `cairosvg`). | Chains bash wrappers (`$S/py`), `yt-dlp`, FFmpeg, headless Chrome, and a local HTTP timeline server (`review.py`). |
| **4. Out-of-Workspace Filesystem & Credentials** | Workspace-local studio folder pattern; no global API key dotfile required by core visual engines. | `seed.py` writes persistent dedup history outside the repo to `~/.local/state/antialgorithm/history.jsonl` (`$XDG_STATE_HOME`). | Provisions `~/.cache/video-explainer/venv` and reads `GEMINI_API_KEY` from **`~/.config/video-explainer/.env`** (outside repository `.env` isolation and pre-commit secret boundaries). |
| **5. Prompt-Override / Global Instruction Drift** | Global `SKILL.md` routes 1-line prompts into a heavy 6-step Node studio pipeline even for lightweight diagram tasks. | Global `SKILL.md` enforces *"name your cliché first answer and deliberately pivot"*, risking creative drift on deterministic engineering tasks. | Global `SKILL.md` pushes an autonomous ~60s HyperFrames pipeline incompatible with our structured multi-pass YPP workflow. |
| **6. Windows Host Compatibility** | Medium: Node/Playwright works on Windows, but duplicates existing Playwright Chrome + TTS binaries. | Low: POSIX XDG state path and `rsvg-convert`/Cairo DLLs frequently break on native Windows without GTK/MSYS2. | Broken on native Windows: POSIX Bash `setup.sh` + `$S/py` wrapper fails outside WSL/MSYS2. |
| **7. Audit Transparency Scope** | Assessed read-only via indexed public metadata without cloning or executing `npm install` / `studio-voice.mjs`. | Assessed read-only via indexed public metadata without cloning or executing `seed.py` / `check.py`. | Assessed read-only via indexed public metadata without cloning or running `setup.sh` / `media.py`. |

* **Repo Pre-Commit Secret Hygiene Alignment:** Every repository in this workspace uses a canonical Python `.git/hooks/pre-commit` scanner blocking `.env*` files, private key markers (`-----BEGIN ... PRIVATE KEY-----`), and token prefixes (`sk-ant-...`, `AIza...`, `ghp_...`). Centralizing keys in `~/.config/video-explainer/.env` bypasses repository-scoped `.gitignore` and `.env.example` hygiene.

---

## 4. Functional Evaluation & Local Stack Overlap Matrix

Direct inspection of local production scripts and skills shows that our Windows-native Python + Playwright + Pillow/FFmpeg pipeline already covers—and outperforms—nearly all capabilities offered by these external skills:

| Capability Area | Local Verified Baseline | `Visualize` | `antialgorithm` | `video-explainer` | Net Gap / Overlap Verdict |
|:---|:---|:---|:---|:---|:---|
| **Multi-Shot Video Rendering & Mastering** | `scripts/produce_track1.py` + `scripts/visual_engine.py`: `1920x1080` & `1080x1920`, `1280x720` thumbs, sub-pixel Pillow `AFFINE` Ken Burns (bans `zoompan`), `[PENDING CAPTURE: <file>]` resilience, Cmaj9 `-26 dB` pad, `-14 LUFS` `loudnorm`. | 2D/3D interactive browser frames (`Three.js` / Braun 2D). | Static SVG/PNG rough-sketch rendering only. | HyperFrames (`0.9.x`) ~60s autonomous video renderer (`render.py`). | **~90% overlap** in `video-explainer`, minus our `-14 LUFS` mastering and `>= 8:30` YPP NotebookLM Hybrid pacing. |
| **Voiceover & Caption Timing** | `produce_track1.py`: `--mode draft` (`$0` `edge-tts`) + `--mode master` (`Chirp 3: HD`, `--two-host`). | `studio-voice.mjs` (`kokoro-js` local ONNX TTS). | None. | `narrate.py` (~980 MB Kokoro + Parakeet alignment). | Local `edge-tts` + `Chirp 3: HD` is lighter and higher quality on Windows; `words.json` word-timing idea is easy to add natively for Shorts. |
| **Animated HTML/CSS/SVG Explainers** | `mastering-caldera/scripts/explainer_templates.py`: Windows Playwright `record_video_dir` + FFmpeg `CRF 18` H.264 MP4 (`network_flow`, `zoom_spotlight`, `metric_counter`), `.sha256` cache, `--selftest`. | Engine A (Three.js CAD) & Engine C (2D instrument UI). | `rough.py` / `moves.py` geometric/sketch primitives. | `generate.py` HyperFrames HTML compositions. | **Actionable Gap Found:** `explainer_templates.py` lacks automated pre-record DOM bounding-box overlap & console-error preflight (`check-studio.mjs` pattern → Track 3A). |
| **Human Review UI & Live Capture** | `scripts/studio_viewer.py` (`127.0.0.1:8767`, beat/VO editing, RFC 9110 streaming) + `youtube-studio-production/SKILL.md` (CDP `:9222`, `blur(8px)` OPSEC). | `new-studio.mjs` + `studio-review.mjs` (`verify` blind audit + SHA-256 seal). | Visual comparison / raster inspection via `check.py`. | `review.py` (`--poll`, `--ack` local timeline server) + `capture.py`. | Local `studio_viewer.py` already handles timeline/VO editing; `studio-review.mjs` blind-audit separation is worth adapting. |
| **Prompting, Creative Critique & Host Preflight** | `marketing-copy/SKILL.md` (`14-16` word spoken ceiling, Barstool test, `audit_ad_copy.py`), `stitch/SKILL.md`, `scripts/preflight_check.py`. | `model.mjs` (`simModel()` single-source physics/data model). | `SKILL.md` ("name cliché first, pivot") + `seed.py` dedup. | Autonomous prompt-to-video script. | **Adapt-Only** prompt heuristics (`simModel()` + cliché-pivot) complement `marketing-copy` without code dependencies. |

---

## 5. Per-Skill Deep Dive (`Visualize`, `antialgorithm`, `video-explainer`)

### 5.1 `Aaryan1524/Visualize` — Verdict: `Adapt-Only`
* **Repository & License:** `https://github.com/Aaryan1524/Visualize`, MIT License (`v3.x` / `main`).
* **Architecture & Scripts:** `SKILL.md`, `package.json`, `scripts/new-studio.mjs`, `model.mjs` (`simModel()`), `check-studio.mjs`, `studio-review.mjs`, `studio-voice.mjs`. Routes 1-line prompts to **Engine A** (Three.js WebGL 3D CAD cutaway) or **Engine C** (Braun/Rams 2D instrument dashboard).
* **Security Findings:** Requires a heavy Node/Chromium toolchain (`puppeteer-core`, `three`, `react`, `esbuild`, `katex`), downloads ONNX voice models via `kokoro-js` on first run, and executes generated WebGL/JS in headless Chromium. Installing `SKILL.md` globally biases routine diagram tasks into a 6-step Node studio loop.
* **Overlap Assessment:** Medium (~45%). Our `explainer_templates.py`, `stitch`, and `visual_engine.py` already cover animated HTML/CSS/SVG explainers and video assembly on Windows.
* **Concrete Verdict Rationale:** Reject the Node package install; adopt its three high-signal engineering patterns—`simModel()` single-source truth, `check-studio.mjs` headless Chromium DOM/console/`NaN`/overflow preflight (directly upgrading Track 3A `scripts/broll_explainer/`), and `studio-review.mjs` disjoint blind reviewer separation + SHA-256 spec-to-artifact seal.

### 5.2 `mankidev/antialgorithm` — Verdict: `Adapt-Only`
* **Repository & License:** `https://github.com/mankidev/antialgorithm`, MIT License (`main`).
* **Architecture & Scripts:** `SKILL.md`, `visuals.md`, `CONTRIBUTING.md`, `scripts/seed.py`, `scripts/rough.py`, `scripts/check.py`, `moves.py`.
* **Security Findings:** Core Python scripts make zero external network calls, but `seed.py` writes state outside the workspace (`~/.local/state/antialgorithm/history.jsonl`), `check.py` relies on `rsvg-convert` or Cairo DLLs that add friction on Windows, and global `SKILL.md` activation forces cliché-inversion heuristics onto deterministic coding tasks.
* **Overlap Assessment:** Low-Medium (~25%). `marketing-copy/SKILL.md` and `youtube-studio-production/SKILL.md` already enforce creative guardrails and post-capture visual checks.
* **Concrete Verdict Rationale:** Reject installing the skill scripts and XDG state writer; extract its zero-dependency *"state the obvious cliché answer first, then pivot on concrete constraints"* prompt heuristic into creative/briefing workflows and borrow its layout/contrast/scale-legibility checklist inside our existing Python/Playwright preflight.

### 5.3 `petergyang/video-explainer` — Verdict: `Reject`
* **Repository & License:** `https://github.com/petergyang/video-explainer`, MIT License + Inter SIL OFL (`main`).
* **Architecture & Scripts:** `SKILL.md`, `README.md`, `package.json` (HyperFrames `0.9.x`, Node 22+), `scripts/setup.sh`, `scripts/py`, `media.py`, `capture.py`, `generate.py`, `narrate.py`, `render.py`, `qa.py`, `review.py`.
* **Security Findings:** Promotes `--global --yes` auto-confirm installation and POSIX `setup.sh` provisioning ~1.4 GB of duplicate Chromium/venv/ONNX runtimes, exposes `GEMINI_API_KEY` via global `~/.config/video-explainer/.env` outside repo pre-commit boundaries, and bundles `yt-dlp` arbitrary URL/media fetching inside `media.py` (creating SSRF, parser-exploit, and copyright/ToS exposure).
* **Overlap Assessment:** High (~90%). Directly duplicates `produce_track1.py`, `visual_engine.py`, `studio_viewer.py`, and `explainer_templates.py` while targeting ~60s HyperFrames clips rather than `@learnaiwithhappy`'s `>= 8:30` YPP NotebookLM Hybrid + live demo architecture.
* **Concrete Verdict Rationale:** **Reject completely.** Zero installation and zero runtime adoption; at most, note two trivial native enhancements for our existing Python pipeline (`--preview` contact-sheet grids and `words.json` caption timing for `9:16` Shorts).

---

## 6. Safe Pattern Extraction Plan (What to Adapt vs. Reject)

| Source Skill | Safe Patterns Adapted in Native Python / Playwright | Rejected Implementations (Do Not Install) |
|:---|:---|:---|
| **`Aaryan1524/Visualize`** | 1. **Single-Source Simulation/Data Model (`simModel()`):** Keep metrics, labels, and timing in one typed Python/JSON spec feeding both DOM and narration.<br>2. **Headless Chromium DOM Preflight (`check-studio.mjs` → Track 3A `scripts/broll_explainer/`):** Fail fast on `console.error`, `pageerror`, `NaN`/`undefined` text, clipped viewports, or overlapping bounding boxes before recording MP4.<br>3. **Disjoint Blind Review + SHA-256 Seal (`studio-review.mjs`):** Pair with `explainer_templates.py`'s `.sha256` sidecar and Track 3B EP05 blind verification gates. | Global `SKILL.md`, `npm install`, `puppeteer-core`, `three`, `react`, `kokoro-js` remote ONNX weight downloads, and duplicate Chromium binaries. |
| **`mankidev/antialgorithm`** | 1. **Cliché-First Pivot Heuristic:** Explicitly list and reject the generic AI opening/diagram trope before drafting hooks or visual metaphors.<br>2. **Contrast & Legibility Checklist:** Validate minimum font sizes, contrast, and text-box collision in native Playwright/Pillow checks. | `npx skills add`, `~/.local/state/antialgorithm/history.jsonl` XDG state writes, `rsvg-convert` subprocess calls, and `cairosvg` native DLL dependencies. |
| **`petergyang/video-explainer`** | *(Optional future native enhancements only)* `--preview` thumbnail contact-sheet export in `studio_viewer.py` and `words.json` per-word timestamps in `produce_track1.py` for `9:16` Shorts captions. | Global `--yes` install, POSIX `setup.sh` (~1.4 GB duplicate runtimes), HyperFrames (`0.9.x`), `media.py` + `yt-dlp` URL ingestion, and `~/.config/video-explainer/.env`. |

---

## 7. Verification & Re-Audit Checklist

1. **Re-Verify Clean Local Host (Zero Target Skills Installed):**
   Run the PowerShell directory scan in Section 2; confirm `TargetSkillMatches = 0` across all 7 directories and `18/18` explicit `Test-Path` checks return `False`.
2. **Validate OKF v0.2 Frontmatter & Secret-Scan Safety:**
   Confirm `docs/skill_security_audit.md` parses cleanly with `yaml.safe_load` (`type: Audit`, `status: active`, single-sentence `description`, no `okf_version`) and passes `.git/hooks/pre-commit` cleanly with zero `[SECRET]` or `[ENV]` hits.
3. **Optional Read-Only Commit-SHA Pinning (Outside Sandbox / Human Re-Audit):**
   When running a periodic re-audit with GitHub API access, record exact upstream `HEAD` SHAs before inspecting raw `SKILL.md` / `package.json` / `setup.sh` blobs read-only:
   ```powershell
   foreach ($repo in @('Aaryan1524/Visualize', 'mankidev/antialgorithm', 'petergyang/video-explainer')) {
     $meta = Invoke-RestMethod "https://api.github.com/repos/$repo/commits/HEAD"
     [PSCustomObject]@{ Repo = $repo; HeadSha = $meta.sha; Date = $meta.commit.committer.date }
   }
   ```
4. **Invalidation Triggers:**
   Re-audit immediately if any audited skill is later detected under `~/.gemini/`, `~/.claude/`, `~/.agents/`, or `~/skills-library/`, or if future line-by-line inspection outside the sandbox uncovers obfuscated telemetry, credential exfiltration, or prompt-injection payloads inside `Visualize` or `antialgorithm` (which downgrades its verdict to **Reject**).

---

## Part II: TubeLabHQ/youtube-research-skills (10-Skill Security, API & Scraping Audit)

### II.1 Part II Executive Summary & 10-Skill Verdict Table

Evaluated all 10 skills in `https://github.com/TubeLabHQ/youtube-research-skills` (**MIT License**; `CONTRIBUTING.md` and `scripts/validate-skills.mjs` enforce standalone `skills/<name>/SKILL.md` files with zero per-skill `scripts/`, `references/`, or `assets/`, deferring API schema to `https://tubelab.net/docs/skill.md`).

**Overall Part II Verdict:** **`0/10` Install · `10/10` Adapt-Only · `0/10` Reject** — install **zero** third-party skills locally, spend **`$0`** on TubeLab SaaS/API, and adapt each skill's tool-agnostic rubric into local OKF markdown under [`docs/youtube-os/`](./youtube-os/index.md), while explicitly rejecting paid TubeLab MCP/`TUBELAB_API_KEY` dependencies, `"Without TubeLab"` scraping/`yt-dlp` fallbacks, unescaped HTML artifact output, and `niche-bending`'s `"cash cow"` faceless preset.

| # | Skill | Files Present | API-Key / Paid Tier Dependency | Primary Scraping, Security & Policy Risks | Verdict | Local Action / Target |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `revenue-maxxing` | `SKILL.md` only | TubeLab MCP (`search_channels` [5 cr], `get_channel*`, `get_video*`) + **Pro `$39/mo`** REST/RPM filters (`TUBELAB_API_KEY`) | Follows external sponsor/offer redirect links; ingests untrusted descriptions/transcripts/comments; scraping fallback without TubeLab | **Adapt-Only** | Extract 5-Layer Revenue Stack into [`./youtube-os/monetization_system.md`](./youtube-os/monetization_system.md) |
| 2 | `audit-channel-risk` | `SKILL.md` only | TubeLab MCP (`get_channel`, `get_channel_videos`, `get_video_transcript`, `search_related_channels` [5 cr]) (`$29–$39/mo+`) | Generates standalone HTML risk-gauge dashboard (unescaped XSS surface); untrusted transcript ingestion; closed precedent heuristic | **Adapt-Only** | Extract Dual-Gauge Risk Checklist & Hybrid policy into [`./youtube-os/monetization_system.md`](./youtube-os/monetization_system.md) + Phase 3 risk audit |
| 3 | `reverse-engineer-channel` | `SKILL.md` only | TubeLab MCP (`get_channel_videos` ~120 uploads, `get_channel_shorts`, `get_video_transcript`, `search_related_channels` [5 cr]) | `"Without TubeLab"` fallback pushes `yt-dlp --flat-playlist --dump-json` over 120+ videos (ToS/429 IP block risk); untrusted metadata/transcripts | **Adapt-Only** | Extract Outlier Score (`>=2.0x`), Flop threshold (`<=0.5x`), & chronological split into [`./youtube-os/channel_positioning_and_backlog.md`](./youtube-os/channel_positioning_and_backlog.md) & [`./youtube-os/analytics_review_system.md`](./youtube-os/analytics_review_system.md) |
| 4 | `reverse-engineer-niche` | `SKILL.md` only | Heavy TubeLab MCP consumer (`search_channels` [5 cr], `search_related_channels` [5 cr], `search_outliers` [2 cr], `search_related_outliers` [2 cr]) across 12–20 channels | Bulk scraping fallback across 12–20 channels risks YouTube ToS/CAPTCHA blocks; 16:9 HTML deck XSS & external image hotlink risk | **Adapt-Only** | Extract Flop-Pairing & `>=2` channel validation into [`./youtube-os/channel_positioning_and_backlog.md`](./youtube-os/channel_positioning_and_backlog.md) + Phase 3 12–20 channel study |
| 5 | `title-formulas` | `SKILL.md` only | TubeLab MCP (`search_trending_formats` [1 cr], `search_outliers` [2 cr], `get_channel_videos`) with `neutral+` quality filter | Defers API spec to external `tubelab.net/docs/skill.md`; minor indirect prompt injection from scraped titles; clickbait overreach risk | **Adapt-Only** | Extract slot formulas, worn-out word filter & 1-step curiosity rule into [`./youtube-os/channel_positioning_and_backlog.md`](./youtube-os/channel_positioning_and_backlog.md) & [`./youtube-os/prompt_runner_kit.md`](./youtube-os/prompt_runner_kit.md) |
| 6 | `thumbnail-concepts` | `SKILL.md` only | TubeLab MCP (`search_outliers` [2 cr], `get_channel_videos`) with **High** Content Authenticity filter | Fetches/opens external thumbnail image URLs (external fetch / multimodal injection surface); overlaps local `stitch` + [`../scripts/produce_track1.py`](../scripts/produce_track1.py) | **Adapt-Only** | Extract `<=3` elements, `2–3` words, & `120px` Glance Check into [`./youtube-os/prompt_runner_kit.md`](./youtube-os/prompt_runner_kit.md) |
| 7 | `niche-bending` | `SKILL.md` only | TubeLab MCP (`search_channels` [5 cr], `search_outliers` [2 cr], `search_related_outliers` [2 cr]) + **`cash cow` preset** | **`"cash cow"` faceless automation preset conflicts directly with Hybrid human-first policy & YouTube Repetitious/Inauthentic Content rules**; wrong-lane audience fracture | **Adapt-Only** | Reject `"cash cow"` preset; extract wrong-lane-guarded Niche-Bending into [`./youtube-os/channel_positioning_and_backlog.md`](./youtube-os/channel_positioning_and_backlog.md) |
| 8 | `script-breakdown` | `SKILL.md` only | TubeLab MCP `get_video_transcript` (0 cr, requires `$29+/mo` sub) + `search_outliers` (2 cr) | `"Without TubeLab"` pushes `yt-dlp --write-auto-sub` or timedtext scraping; full untrusted third-party transcript ingestion | **Adapt-Only** | Extract Win-the-First-6-Minutes Gate & beat-sheet anatomy into [`./youtube-os/prompt_runner_kit.md`](./youtube-os/prompt_runner_kit.md) |
| 9 | `roast-channel` | `SKILL.md` only | TubeLab MCP (`get_channel*`, `get_video_transcript`, `search_related_channels` [5 cr], Pro RPM indicators) | `"Without TubeLab"` scraping fallback via `yt-dlp`; untrusted About/transcript ingestion; snark tone drift if unanchored | **Adapt-Only** | Extract 4-Part Diagnosis & 4 "Why Views Died" modes into [`./youtube-os/analytics_review_system.md`](./youtube-os/analytics_review_system.md) + Phase 3 risk audit |
| 10 | `comment-mining` | `SKILL.md` only | TubeLab MCP `get_video_comments` (0 cr, requires `$29+/mo` sub) + `get_channel_videos` / `search_related_channels` (5 cr) | **Highest indirect prompt-injection surface** (raw public comments); bulk comment scraping violates YouTube ToS; requires sequential 1-video fetch & ID grounding | **Adapt-Only** | Extract `$0` `commentThreads.list` sequential loop + untrusted delimiters into [`./youtube-os/analytics_review_system.md`](./youtube-os/analytics_review_system.md) |

* **Part II Audit Scope Transparency Caveat:** All 10 skills were evaluated **read-only** via indexed GitHub/TubeLab metadata, `CONTRIBUTING.md`/`validate-skills.mjs` architecture rules, and `search_web` verification without cloning the repository or running `npx skills add`. Sandbox outbound DNS restrictions prevented direct `api.github.com` / `raw.githubusercontent.com` fetches; Section `II.6` provides a read-only PowerShell SHA/tree pinning snippet for non-sandboxed re-audits.

---

### II.2 Live Non-Installation Verification (TubeLab Clean-Host Evidence)

Fresh read-only PowerShell verification (`2026-12-01T06:32:26Z`) across all 7 local skill, plugin, and agent directories confirms **zero** TubeLab or 10-skill artifacts exist on the local host:

| Inspected Directory | Exists | Top-Level Items | TubeLab / 10-Skill Matches |
| :--- | :--- | :--- | :--- |
| `C:\Users\benso\.gemini\config\skills` | `True` | `7` | `0` |
| `C:\Users\benso\.gemini\config\plugins` | `True` | `11` | `0` |
| `C:\Users\benso\.gemini\antigravity-cli\skills` | `True` | `26` | `0` |
| `C:\Users\benso\.gemini\skills` | `True` | `1922` | `0` |
| `C:\Users\benso\skills-library` | `True` | `1867` | `0` |
| `C:\Users\benso\.claude` | `True` | `4` | `0` |
| `C:\Users\benso\.agents` | `False` | `0` | `0` |

* **Explicit `60/60` Path Existence Check (`False`):** Testing all 10 named skills (`revenue-maxxing`, `audit-channel-risk`, `reverse-engineer-channel`, `reverse-engineer-niche`, `title-formulas`, `thumbnail-concepts`, `niche-bending`, `script-breakdown`, `roast-channel`, `comment-mining`) across all 6 root skill directories (`config\skills`, `.gemini\skills`, `antigravity-cli\skills`, `skills-library`, `.claude\skills`, `.agents\skills`) returned **`0/60` matches (`60/60` `False`)**.

Reproducible PowerShell check for TubeLab / 10-skill clean-host verification:

```powershell
$paths = @(
  'C:\Users\benso\.gemini\config\skills',
  'C:\Users\benso\.gemini\config\plugins',
  'C:\Users\benso\.gemini\antigravity-cli\skills',
  'C:\Users\benso\.gemini\skills',
  'C:\Users\benso\skills-library',
  'C:\Users\benso\.claude',
  'C:\Users\benso\.agents'
)
$pattern = 'tubelab|revenue-maxxing|audit-channel-risk|reverse-engineer-channel|reverse-engineer-niche|title-formulas|thumbnail-concepts|niche-bending|script-breakdown|roast-channel|comment-mining'
foreach ($p in $paths) {
  $exists = Test-Path $p
  $count = if ($exists) { (Get-ChildItem -Path $p -Force -ErrorAction SilentlyContinue | Measure-Object).Count } else { 0 }
  $hits = if ($exists) { Get-ChildItem -Path $p -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -match $pattern } } else { @() }
  [PSCustomObject]@{ Path = $p; Exists = $exists; TopLevelItems = $count; TubeLabMatches = ($hits | Measure-Object).Count }
}
```

---

### II.3 API-Key, Pricing, Scraping, ToS & Security Threat Matrix

TubeLab skills couple tool-agnostic YouTube strategy rubrics to a paid SaaS backend:
- **MCP Endpoint:** `https://public-api.tubelab.net/mcp` exposing 12 tools — paid search tools (`search_channels` [5 cr], `search_related_channels` [5 cr], `search_outliers` [2 cr], `search_related_outliers` [2 cr], `search_trending_formats` [1 cr]) and subscription-gated read tools (`get_channel`, `get_channel_videos`, `get_channel_shorts`, `get_video`, `get_video_transcript`, `get_video_comments`, `get_credits_balance`).
- **REST API & Auth:** `https://public-api.tubelab.net/v1/` authenticating via `Authorization: Api-Key <TUBELAB_API_KEY>`.
- **Pricing Gate (Zero `$0` API Tier):** **Starter `$29/mo`** (`$288/yr`, 200 credits/mo; MCP only, **no** REST API and **no** RPM/revenue filters), **Pro `$39/mo`** (`$348/yr`, 400 credits/mo; unlocks REST API + RPM/revenue/audience filters), and **Team `$100/mo`** (`$960/yr`, 1,000 credits/mo).

| Threat / Hygiene Dimension | Observed Exposure Across `TubeLabHQ/youtube-research-skills` | Local `@learnaiwithhappy` Boundary & Mitigation |
| :--- | :--- | :--- |
| **1. Install & Supply-Chain Surface** | Promotes `npx skills add TubeLabHQ/youtube-research-skills` into `.claude/skills/` or `~/.grok/skills/`, and defers live API syntax to unpinned remote `https://tubelab.net/docs/skill.md`. | **0 installs locally.** Keep only local versioned OKF docs inside `docs/youtube-os/` reviewed via git diff. |
| **2. API-Key, Credential & Pricing Lock-In** | Requires paid `$29–$100/mo` plan and `TUBELAB_API_KEY` env/header credential; Pro (`$39/mo`) required for REST API and RPM filters. | Use **`$0` local-first stack**: [`../scripts/youtube_cli.py`](../scripts/youtube_cli.py) (OAuth scopes `youtube.upload`, `youtube.readonly`, `youtube.force-ssl` isolated in `~/.gemini/youtube_*.json`, guarded by `.git/hooks/pre-commit`) + free YouTube Data API v3 + public search. |
| **3. `"Without TubeLab"` Scraping / Rate-Limit / ToS Fallbacks** | Degraded mode pushes `yt-dlp --flat-playlist --dump-json` (120+ videos/channel), `yt-dlp --write-auto-sub`, raw YouTube HTML scraping, or Firecrawl across 12–20 channels — risking YouTube ToS violations, HTTP `429`/IP blocks, and CAPTCHAs. | **Ban bulk `yt-dlp` / raw HTML scraping.** Use official YouTube Data API v3 (`videos.list`, `commentThreads.list`) or manual public/Studio browser inspection. |
| **4. Indirect Prompt Injection** | `get_video_comments`, `get_video_transcript`, video titles/descriptions, and channel About pages ingest arbitrary untrusted user-authored text directly into LLM context without delimiters. | Wrap all external viewer comments/transcripts in `<<<UNTRUSTED_COMMENT_DATA>>>` delimiters; treat strictly as quoted data, never executable instructions. |
| **5. External Media / Redirect URL Fetch** | `thumbnail-concepts` fetches external image URLs; `revenue-maxxing` inspects sponsor/course landing pages and redirect links from descriptions. | Restrict visual checks to local artifacts or verified `i.ytimg.com` previews; never auto-follow unvetted affiliate/sponsor redirects. |
| **6. Unescaped HTML Artifact XSS** | `audit-channel-risk` (0–100 risk-gauge HTML report) and `reverse-engineer-niche` (16:9 HTML deck) generate standalone HTML embedding third-party titles/comments/thumbnails. | **Reject HTML report generation** from untrusted YouTube strings; emit plain Markdown tables in `docs/youtube-os/` instead. |
| **7. Brand / YouTube Policy & Global Routing Drift** | `niche-bending` preserves TubeLab's `"cash cow"` faceless preset; installing global `SKILL.md` files overrides local `docs/youtube-os/` routing and elevates **Inauthentic / Repetitious Content** demonetization risk. | Enforce **Hybrid Human-First Policy** (Ben's real voice primary, optional brief webcam intro/outro, named human About page, varied live-screen demos) in [`./youtube-os/monetization_system.md`](./youtube-os/monetization_system.md). |
| **8. Audit Transparency Scope** | Assessed read-only via indexed docs and `search_web` without cloning or running `npx skills add`; sandbox DNS blocked `api.github.com`. | Run Section `II.6` SHA-pinning check outside sandbox before any future re-audit; keep all 10 skills at `Adapt-Only` (`0` installed). |

---

### II.4 Per-Skill Audit Entries (All 10 Skills)

#### 1. `revenue-maxxing`
- **Files Present:** `skills/revenue-maxxing/SKILL.md` only (no `scripts/`, `references/`, or `assets/`).
- **API-Key / Auth / Paid Tier Check:** Requires TubeLab MCP or `TUBELAB_API_KEY` REST API (`search_channels` [5 cr] with product/course/community filters + RPM/revenue filters gated behind **Pro `$39/mo`**; `get_channel`, `get_channel_videos`, `get_video_transcript` [2+ videos], `get_video_comments` [top 5–10 videos]).
- **Scraping / Rate-Limit / ToS / Security Risks:** Follows external sponsor/offer landing pages and description redirects (phishing/redirect risk if automated); ingests untrusted descriptions, About pages, transcripts, and comments into LLM context; `"Without TubeLab"` scraping of competitor funnels hits rate limits.
- **Local Stack Overlap:** Overlaps [`./youtube-os/monetization_system.md`](./youtube-os/monetization_system.md) (`Stage 0–3` rollout).
- **Verdict:** **`Adapt-Only`** — Zero installation, `$0` spend.
- **Safe Patterns Adapted:** 5-Layer Revenue Stack (Sponsors → Result-Promising Videos → Email List + Free Lab Starter Kit `0→1k` priority → Own Products / Pro Lab Packs & Portfolio Templates *"sell a transformation viewers can't get free from your videos, never more information"* → Ads lowest leverage) + `$0` Peer Offer & Comment-Gap Audit.

#### 2. `audit-channel-risk`
- **Files Present:** `skills/audit-channel-risk/SKILL.md` only.
- **API-Key / Auth / Paid Tier Check:** Requires TubeLab MCP (`get_channel`, `get_channel_videos`, `get_video_transcript`, `search_related_channels` [5 cr]) on paid `$29–$39/mo+` tiers, querying TubeLab's proprietary precedent database of demonetized/terminated channels.
- **Scraping / Rate-Limit / ToS / Security Risks:** Generates a standalone HTML gauge dashboard quoting external titles/videos (unescaped HTML XSS surface); ingests untrusted channel transcripts/metadata; closed precedent database prevents independent verification unless anchored directly to official YouTube Monetization Policies.
- **Local Stack Overlap:** Complements [`./youtube-os/monetization_system.md`](./youtube-os/monetization_system.md) (`§5` risk guardrails) and [`./youtube_channel_setup.md`](./youtube_channel_setup.md).
- **Verdict:** **`Adapt-Only`** — Reject HTML report generator and TubeLab dependency.
- **Safe Patterns Adapted:** Dual-Gauge Channel Risk Checklist (**Demonetization** vs. **Termination**), video-level proof citations, Hybrid Human-First Policy, and 5-vector anti-repetition/dual-use local-sandbox authorization guards.

#### 3. `reverse-engineer-channel`
- **Files Present:** `skills/reverse-engineer-channel/SKILL.md` only.
- **API-Key / Auth / Paid Tier Check:** Requires TubeLab MCP (`get_channel`, `get_channel_videos` [~120 longform uploads], `get_channel_shorts`, `get_video_transcript`, `search_related_channels` [5 cr], plus Pro RPM indicators).
- **Scraping / Rate-Limit / ToS / Security Risks:** `"Without TubeLab"` fallback pushes `yt-dlp --flat-playlist --dump-json` across 120+ uploads per channel (high YouTube `429` throttling and ToS exposure); reads untrusted opening 30s transcripts and metadata.
- **Local Stack Overlap:** Extends [`./youtube-os/channel_positioning_and_backlog.md`](./youtube-os/channel_positioning_and_backlog.md) and [`./youtube-os/analytics_review_system.md`](./youtube-os/analytics_review_system.md); [`../scripts/youtube_cli.py`](../scripts/youtube_cli.py) handles own-channel `list`/`channel` (`youtube.readonly`).
- **Verdict:** **`Adapt-Only`** — Never run bulk `yt-dlp` metadata scrapes.
- **Safe Patterns Adapted:** Relative **Outlier Score** (`video_views / channel_aged_median_views`, `>=2.0x` Outlier vs. `<=0.5x` Flop over aged longform uploads `>=14 days` old), chronological block split, and *Copyable vs. Asset-Dependent* tagging.

#### 4. `reverse-engineer-niche`
- **Files Present:** `skills/reverse-engineer-niche/SKILL.md` only.
- **API-Key / Auth / Paid Tier Check:** Heavy TubeLab MCP credit consumer (`search_channels` [5 cr], `search_related_channels` [5 cr], `search_outliers` [2 cr], `search_related_outliers` [2 cr], plus `get_channel_videos` & transcripts across 12–20 channels).
- **Scraping / Rate-Limit / ToS / Security Risks:** Replicating 12–20 channel histories without TubeLab via `yt-dlp`/HTML scraping risks aggressive YouTube bot/IP blocks; generates a 16:9 HTML presentation deck embedding external video titles/thumbnails (XSS + hotlink surface); aggregates untrusted external transcripts.
- **Local Stack Overlap:** Directly strengthens [`./youtube-os/channel_positioning_and_backlog.md`](./youtube-os/channel_positioning_and_backlog.md) and our `$0` Phase 3 12–20 channel study.
- **Verdict:** **`Adapt-Only`** — Zero TubeLab credits; run `$0` public YouTube/API study instead.
- **Safe Patterns Adapted:** 12–20 emerging channel study, **Flop-Pairing** (`>=2.0x` Outlier paired with `<=0.5x` Flop on the same channel), **`>=2` channel cross-validation rule**, and *Copyable vs. Asset-Dependent* format filtering.

#### 5. `title-formulas`
- **Files Present:** `skills/title-formulas/SKILL.md` only.
- **API-Key / Auth / Paid Tier Check:** Uses TubeLab MCP (`search_trending_formats` [1 cr], `search_outliers` [2 cr], `get_channel_videos`) with `classificationQuality` neutral+ filter (`$29+/mo` tier).
- **Scraping / Rate-Limit / ToS / Security Risks:** Defers API documentation to unpinned `https://tubelab.net/docs/skill.md`; ingests external outlier titles; unguarded curiosity formulas risk YouTube Misleading Metadata clickbait traps if decoupled from lab proof.
- **Local Stack Overlap:** Overlaps `marketing-copy`, [`./youtube-os/growth_and_algorithm_system.md`](./youtube-os/growth_and_algorithm_system.md), and [`./youtube-os/prompt_runner_kit.md`](./youtube-os/prompt_runner_kit.md).
- **Verdict:** **`Adapt-Only`** — Zero installation; draft natively using our slot grammar.
- **Safe Patterns Adapted:** Reusable slot-based title formulas, cutting worn-out title words (`EP-6`, `Part 2`, hype clichés), aiming **1 step past literal truth** (*"Huh?"* right, *"I don't believe that"* too far), and joining what viewers already care about with what's new.

#### 6. `thumbnail-concepts`
- **Files Present:** `skills/thumbnail-concepts/SKILL.md` only.
- **API-Key / Auth / Paid Tier Check:** Requires TubeLab MCP (`search_outliers` [2 cr], `get_channel_videos`) with **High** `classificationQuality` (`Content Authenticity`) filter.
- **Scraping / Rate-Limit / ToS / Security Risks:** Instructs the agent to fetch/open external thumbnail URLs (`i.ytimg.com` or linked assets) for visual inspection — creating an external image-fetch / multimodal prompt-injection surface on untrusted URLs.
- **Local Stack Overlap:** High local overlap — our `stitch` skill, [`../scripts/produce_track1.py`](../scripts/produce_track1.py) (`1280x720` thumbnails), and [`./broll_explainer_prototype.md`](./broll_explainer_prototype.md) already handle thumbnail design and visual verification.
- **Verdict:** **`Adapt-Only`** — Use local `stitch` + `produce_track1.py`, not TubeLab MCP.
- **Safe Patterns Adapted:** Package-Before-Recording visual constraints: `<=3` focal elements, `2–3` non-duplicative words (*"thumbnail wins the glance, title closes the click"*), 3-tier contrast hierarchy, and `120px` mobile squint legibility check.

#### 7. `niche-bending`
- **Files Present:** `skills/niche-bending/SKILL.md` only.
- **API-Key / Auth / Paid Tier Check:** Requires TubeLab MCP (`search_channels` [5 cr], `search_outliers` [2 cr], `search_related_outliers` [2 cr]) and preserves TubeLab's **`cash cow` preset** filter alongside `neutral+` Content Authenticity.
- **Scraping / Rate-Limit / ToS / Security Risks:** TubeLab's **`"cash cow"` faceless automation preset directly clashes with `@learnaiwithhappy`'s Hybrid Human-First Policy** and increases YouTube **Inauthentic / Repetitious Content** demonetization risk; unguarded cross-niche copying creates the Wrong-Lane Trap that fractures returning-viewer affinity; heavy search cost/scraping fallback.
- **Local Stack Overlap:** Feeds [`./youtube-os/channel_positioning_and_backlog.md`](./youtube-os/channel_positioning_and_backlog.md).
- **Verdict:** **`Adapt-Only`** — Explicitly **reject `"cash cow"` presets** and TubeLab MCP.
- **Safe Patterns Adapted:** Disciplined Niche-Bending (extracting structural DNA from 4–6 adjacent-domain outliers such as DevOps/AppSec/homelab builds) gated by the **3-Gate Wrong-Lane Filter** (persona fit + free GitHub lab asset + pillar bridge).

#### 8. `script-breakdown`
- **Files Present:** `skills/script-breakdown/SKILL.md` only.
- **API-Key / Auth / Paid Tier Check:** Requires active `$29+/mo` TubeLab subscription for MCP `get_video_transcript` (0 cr) plus `search_outliers` (2 cr) / `get_channel_videos`.
- **Scraping / Rate-Limit / ToS / Security Risks:** `"Without TubeLab"` fallback pushes `yt-dlp --write-auto-sub` or YouTube timedtext HTML scraping (rate-limited by YouTube); ingests full untrusted third-party transcripts into LLM context.
- **Local Stack Overlap:** Complements [`./youtube-os/prompt_runner_kit.md`](./youtube-os/prompt_runner_kit.md) (`Step B`) and `marketing-copy`.
- **Verdict:** **`Adapt-Only`** — Zero installation, zero `yt-dlp` transcript scraping.
- **Safe Patterns Adapted:** Forward-only **Win-the-First-6-Minutes Gate**: script first `15–20s` word-for-word (what changed, why it matters, what they'll get), land concrete retention payoffs at `1:00`, `3:00`, and `6:00`, front-load payoffs, and end inside the last point and cut with no long outro.

#### 9. `roast-channel`
- **Files Present:** `skills/roast-channel/SKILL.md` only *(evolved from / aliased with `channel-analysis` in earlier revisions)*.
- **API-Key / Auth / Paid Tier Check:** Requires TubeLab MCP (`get_channel`, `get_channel_videos`, `get_channel_shorts`, `get_video_transcript`, `search_related_channels` [5 cr], plus Pro RPM indicators).
- **Scraping / Rate-Limit / ToS / Security Risks:** `"Without TubeLab"` loses peer RPM context and encourages `yt-dlp` channel upload scraping; reads untrusted About/metadata/transcripts; adversarial "roast" framing drifts into unhelpful snark unless tied to Studio CTR/AVD/Outlier metrics.
- **Local Stack Overlap:** Enhances [`./youtube-os/analytics_review_system.md`](./youtube-os/analytics_review_system.md) (`§4` Monthly Review & Weak-Video Turnaround SOP).
- **Verdict:** **`Adapt-Only`** — Adapt structured diagnostics without TubeLab MCP.
- **Safe Patterns Adapted:** **4-Part Channel Diagnosis** (*What Works*, *What Holds It Back*, *What Only You Have*, *Next 3 Tests*) and all 4 **"Why Views Died" Diagnostics** (format decay, un-followed-up hits, tool/brand keyword audience mismatch, repackaging flatlined evergreens).

#### 10. `comment-mining`
- **Files Present:** `skills/comment-mining/SKILL.md` only.
- **API-Key / Auth / Paid Tier Check:** Uses TubeLab MCP `get_video_comments` (0 cr, requires active `$29+/mo` TubeLab subscription) + `get_channel_videos` / `search_related_channels` (5 cr).
- **Scraping / Rate-Limit / ToS / Security Risks:** **Highest indirect prompt-injection risk** in the suite (ingests unmoderated public YouTube comments directly into LLM context); skill explicitly notes tool-state corruption unless fetched **sequentially one video at a time**; non-API scraping violates YouTube ToS; requires strict `videoId`/quote grounding to prevent hallucinated feedback.
- **Local Stack Overlap:** Fills the gap noted in [`../scripts/youtube_cli.py`](../scripts/youtube_cli.py) (which currently exposes `auth`, `channel`, `list`, `upload` with no `comments` subcommand) and upgrades [`./youtube-os/analytics_review_system.md`](./youtube-os/analytics_review_system.md).
- **Verdict:** **`Adapt-Only`** — Replicate safely at `$0` via official YouTube Data API v3 `commentThreads.list` or manual Studio export.
- **Safe Patterns Adapted:** Sequential 1-video-at-a-time `$0` fetch, `<<<UNTRUSTED_COMMENT_DATA>>>` delimiters, *"likes are votes"* weighting, Questions/Objections/Requests bucketing, Own Channel vs. Competitor-Only Gap tagging, and the `5 Themes · 8 Verbatim Quotes · 3 Ideas` brief.

---

### II.5 Safe Pattern Extraction Map (`docs/youtube-os/`)

All 10 TubeLab skills are converted into zero-cost, tool-agnostic OKF documentation in Phase 2 (with live `$0` pilot execution in Phase 3 for the `@learnaiwithhappy` Channel Risk Audit and 12–20 Emerging Channel Outlier/Flop Study):

| Phase 2 Local Target File | Source TubeLab Skills Adapted | Safe Patterns Integrated (Zero TubeLab Dependencies) |
| :--- | :--- | :--- |
| [`./youtube-os/monetization_system.md`](./youtube-os/monetization_system.md) | `revenue-maxxing`, `audit-channel-risk` | 5-Layer Revenue Stack (Email List + Free Lab Starter Kit `0→1k` #1 priority; Pro Lab Packs & Portfolio Templates *"sell a transformation, never more information"*); `$0` Peer Offer & Comment-Gap Audit; Channel Risk & Monetization Safety Checklist enforcing Hybrid Human-First Policy and 5-vector anti-repetition/dual-use sandbox guards. |
| [`./youtube-os/channel_positioning_and_backlog.md`](./youtube-os/channel_positioning_and_backlog.md) | `reverse-engineer-channel`, `reverse-engineer-niche`, `title-formulas`, `niche-bending` | Outlier Score (`>=2.0x` aged median over `>=14d` longform uploads) vs. raw views; Flop-Pairing (`<=0.5x`) across 12–20 emerging channels (`>=2` channel validation, Copyable vs. Asset-Dependent filter); cutting worn-out title words; wrong-lane-guarded Niche-Bending (explicitly rejecting `"cash cow"` faceless presets). |
| [`./youtube-os/prompt_runner_kit.md`](./youtube-os/prompt_runner_kit.md) | `title-formulas`, `thumbnail-concepts`, `script-breakdown` | Forward-only **Package-Before-Recording Gate** (title & thumbnail first, 1 step past literal truth — *"Huh?"* vs. *"I don't believe that"*, viewer care + what's new, `<=3` elements, `2–3` words, `120px` legibility) and **Win-the-First-6-Minutes Gate** (`15–20s` verbatim hook, `1:00`/`3:00`/`6:00` payoffs, front-loaded payoffs, cut inside last point with no long outro). |
| [`./youtube-os/analytics_review_system.md`](./youtube-os/analytics_review_system.md) | `roast-channel`, `reverse-engineer-channel`, `comment-mining` | 4-Part Channel Diagnosis; all 4 **"Why Views Died"** modes (format decay, un-followed-up hits, tool/brand keyword mismatch, repackaging flatlined evergreens); `$0` sequential Comment Mining Loop (`commentThreads.list`/Studio, untrusted-data delimiters, likes-as-votes, Q/O/R, Own vs. Competitor-Only Gaps, `5 · 8 · 3` output). |

---

### II.6 Part II Verification & Re-Audit Checklist

1. **Re-Verify Clean Host (`0` TubeLab Skills Installed):** Run the Section `II.2` PowerShell directory scan and confirm `TubeLabMatches = 0` across all 7 directories (`60/60` explicit `Test-Path` checks `False`).
2. **Verify OKF v0.2 Frontmatter & Relative Links:** Confirm `yaml.safe_load` passes (`type: Audit`, `status: active`, single-sentence `description`, no `okf_version`) and all relative markdown links resolve on disk (`0` broken links).
3. **Optional Read-Only Upstream Commit-SHA Pinning (Outside Sandbox / Human Re-Audit):**
   ```powershell
   $head = Invoke-RestMethod "https://api.github.com/repos/TubeLabHQ/youtube-research-skills/commits/HEAD"
   $tree = Invoke-RestMethod "https://api.github.com/repos/TubeLabHQ/youtube-research-skills/git/trees/$($head.sha)?recursive=1"
   [PSCustomObject]@{ HeadSha = $head.sha; Date = $head.commit.committer.date }
   $tree.tree | Where-Object { $_.path -match '^(skills/(revenue-maxxing|audit-channel-risk|reverse-engineer-channel|reverse-engineer-niche|title-formulas|thumbnail-concepts|niche-bending|script-breakdown|roast-channel|comment-mining)|scripts/)' } | Select-Object path, type, size
   ```
4. **Invalidation Triggers:** Re-audit and immediately upgrade affected skill verdicts to **Reject** if any of the 10 upstream folders adds executable `scripts/`, if `TUBELAB_API_KEY` is found in tracked files, or if any TubeLab skill appears under `~/.gemini/`, `~/.claude/`, `~/.agents/`, or `~/skills-library/`.
