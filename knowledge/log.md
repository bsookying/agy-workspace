# Master Workspace Portfolio Log

## 2026-12-21 - `[Windows]` `@LearnAIwithHappy` OKF Ep 1 V2 Build, ElevenLabs Paid Account/PVC Audit, Scene 1 Voice Preview & Windows Audiate/Fifine Studio Fixes

* **`[Windows]` `learn-ai-with-happy` (`UC7kfCsqqwIcAUk21EXi4j1w`) & Local Voice Studio**:
  - **OKF Ep 1 V2 (`ep01_okf_v2`) 6-Layer Master & QA `PASS`:** Built 13-scene dual-engine pipeline (`ep01_okf_v2_scenes.json`, `scripts/build_ep01_okf_v2_audio.py`, `scripts/capture_ep01_okf_v2_screenshots.py`, `scripts/build_ep01_okf_v2_visuals.py`, `scripts/ep01_okf_v2_studio.py` `:8773`), 4 matte `#0C0E12` Nano Banana gags, 8 OPSEC-clean captures (live `learnaiwithhappy/3-letters-okf-ai-memory`), and 3 CTV thumbnails. Passed `yt_episode_preflight` + `yt_safe_upload(confirm_live=False)` (`0` errors/warnings) and `aistudio_cli.py` native multimodal QA (`VERDICT: PASS`; Shorts `00:36–01:30`, `02:06–02:50`, `04:50–05:32`). Legacy V20 (`output/ep01_okf/`, `jDKuS53OJro`) untouched.
  - **ElevenLabs Account Audit & Grandfathered PVC Discovery (`0` credits to inspect):** Confirmed active paid **Starter (Annual)** plan (`$60/yr` + tax `$66.75`, next renewal `2027-12-19`, commercial rights active, zero-overage lock `can_extend_character_limit: false`, monthly rollover up to `2×` banked / `3×` total cap). Balance: **`37,770 / 40,000`** remaining (`2,230` used), resets **Tue Jan 19, 2027 at 09:33 AM PST**. Found **`3 / 10`** owned voice slots: **`My own voice 1`** (`LBmZZcVURlCUOick5RMV`, 9-sample `42.90 MB` IVC, `stability: 0.29`, `similarity: 0.92`, now configured in gitignored `.env`), **`Voice test 2 `** (`vSHQalM5mmvPNBWM8viS`, 3-sample IVC), and grandfathered **`Pro clone test`** (`sOX1pyTxJnU7KoPm20Vm`, **15-sample `227.16 MB` Professional Voice Clone** — **never delete on Starter**; `eleven_v4` is PVC-optimized).
  - **Starter-Tier Format Fix & `ep01_okf_v2` Scene 1 Live Preview:** Fixed HTTP `403` (`output_format_not_allowed` on `mp3_44100_192`) by lowering `DEFAULT_OUTPUT_FORMAT` to `mp3_44100_128` in `scripts/elevenlabs_tts.py` (`4/4` unit tests passing). Synthesized `s01_hook_instant_proof` (`543` input chars → **`217` `character_cost`** at `0.4×`, `36.72s`; Chirp backup saved as `s01_hook_instant_proof.chirp_bak.mp3`), re-synced `s01` visuals, and rebuilt **`output/ep01_okf_v2/ep01_okf_v2_master_v1.mp4`** (`41.16 MB · 08:55 · -14 LUFS`, `:8773` Studio `HTTP 200`). Updated `docs/youtube-os/elevenlabs_v4_voice_clone_playbook.md`, `docs/index.md`, `applied-ai-engineering/youtube/index.md`, `docs/log.md`, `episode_queue.json`, `release_pipeline.md`, and `~/knowledge/index.md`.
  - **Windows Desktop Studio Fixes (`Audiate 2027.0.3` + `fifine Genie 2 v2.2.23` + `Microphone (fifine Microphone)`):**
    - Diagnosed `Audiate 2025.4.3` GPU sandbox crash → auto-update to **`Audiate 2027.0.3`** → Electron `install_dir_access.cc:52` Crashpad dump (`missing ALL APPLICATION PACKAGES` ACL). Granted scoped `*S-1-15-2-1:(OI)(CI)(RX)` via `icacls` on `%LOCALAPPDATA%\Programs\techsmith-audiate` (`164` files, `0` failed) and cleared temporary `--disable-gpu-sandbox` from `Camtasia Audiate.lnk`.
    - Applied the same scoped `icacls` ACL fix to newly installed **`fifine Genie 2 v2.2.23`** (`%LOCALAPPDATA%\Programs\fifine Genie 2`, `806` files, `0` failed; signed `fifine Control Audio Device` `v14.33.58.485`) — verified live (`6` responding processes).
    - Caught & stripped a 3-byte UTF-8 BOM left by PowerShell 5.1 `Set-Content -Encoding UTF8` on `%APPDATA%\Audiate\techsmith-audiate-config-production.json` (kept `autoApplyNoiseReduction: false` BOM-less UTF-8); verified `Audiate 2027.0.3` reached `Luma ok!` → `MainWindow ready-to-show` → `End of initialization` (`7` responding processes, zero errors).
    - Audited `Microphone (fifine Microphone)` (`VID_3142&PID_A010`, `48,000 Hz · 24-bit`, generic Microsoft `wdma_usb.inf`): turn Windows **Audio enhancements → Off** (bypass HP `VocaEffectPack` / Intel Smart Sound USB DSP), keep AI denoisers off in Genie 2/Audiate, and set Windows input volume to `75%–80%` (hardware gain peaking `-12 dB` to `-6 dB`).
  - **Next Session Starting Point (Handover):**
    1. **`A` — Finish `ep01_okf_v2` in `My own voice 1` (`~3,103` credits / `7,757` input chars for `s02`–`s13`):** Re-render all 13 visual scenes, QA, commit uncommitted V2 pipeline files in `learn-ai-with-happy` (excluding unrelated `agentic-ai-security-labs/owasp-atlas-labs/01-prompt-injection-rag/workspace/app.py`), and stage `unlisted` to replace `jDKuS53OJro`.
    2. **`B` — Optional PVC A/B Test (`~217` credits):** Synthesize Scene 1 with grandfathered 227 MB **`Pro clone test`** (`sOX1pyTxJnU7KoPm20Vm`) to compare IVC vs. PVC (or record a fresh raw `48 kHz / 24-bit` sample in fixed `Audiate 2027.0.3`).
    3. **`C` — Keep Launch Buffer Rolling:** Polish YouTube Studio `Test & Compare` thumbnails B/C + `#1 → #2 → #3 → #4` End Screens on `jDKuS53OJro`, `vt28NFUxF9I`, `6Fm_77oAZZk`, `rKfKGE_VGEg`, or stage **LWA Ep 1 (`ep07_lwa_foundations`, `:8772`)** `unlisted`.

---

## 2026-12-19 - `[Windows]` `@LearnAIwithHappy` Launch Buffer `#1–#4` Staged `unlisted` + LWA Ep 1 Multimodal QA `PASS`

* **`[Windows]` `learn-ai-with-happy` (`UC7kfCsqqwIcAUk21EXi4j1w`)**:
  - **Launch Buffer `#1–#4` Staged `unlisted`:** Synced `#1` (`jDKuS53OJro`) and uploaded `#2` (`vt28NFUxF9I`), `#3` (`6Fm_77oAZZk`), and `#4` (`rKfKGE_VGEg`) via `yt_studio_mcp.py` (`confirm_live=True`) with primary thumbnails; saved IDs to `episode_queue.json`, metadata JSONs, [`youtube_channel_ops.md`](file:///C:/Users/benso/knowledge/learn-ai-with-happy/youtube_channel_ops.md), and [`launch_buffer_plan.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/youtube-os/launch_buffer_plan.md). Remaining manual YouTube Studio steps per video: upload A/B Test thumbnails (`B` & `C`) and attach End Screens.
  - **LWA Ep 1 (`ep07_lwa_foundations`) Multimodal QA `PASS`:** Audited `ep07_lwa_foundations_master_v1.mp4` (`39.19 MB`, `11:41`) via `aistudio_cli.py` (`VERDICT: PASS` — clean TTS pronunciations, sharp CTV legibility, zero OPSEC leaks, Shorts clips `03:02-04:04`, `07:06-08:02`, `09:28-10:25`). Updated `episode_queue.json` to `qa_passed` and launched `scripts/ep07_studio.py` daemon on `http://127.0.0.1:8772` (`200 OK`).
  - **Next Session Starting Point (Handover):**
    1. **Manual YouTube Studio Polish (`#1–#4` `unlisted`):** Watch/Edit links — `#1` `https://youtu.be/jDKuS53OJro` (`https://studio.youtube.com/video/jDKuS53OJro/edit`), `#2` `https://youtu.be/vt28NFUxF9I` (`https://studio.youtube.com/video/vt28NFUxF9I/edit`), `#3` `https://youtu.be/6Fm_77oAZZk` (`https://studio.youtube.com/video/6Fm_77oAZZk/edit`), `#4` `https://youtu.be/rKfKGE_VGEg` (`https://studio.youtube.com/video/rKfKGE_VGEg/edit`). Upload **Test & Compare thumbnails `B` & `C`** and wire **`#1 → #2 → #3 → #4` End Screens** in Studio UI.
    2. **LWA Ep 1 (`ep07_lwa_foundations`, `qa_passed`, `:8772` Studio, Shorts `03:02-04:04`, `07:06-08:02`, `09:28-10:25`):** Either stage `unlisted` as-is (`Chirp 3: HD`), OR record a `2–3 min` continuous sample and run `scripts/elevenlabs_tts.py clone-ivc` + `scripts/build_ep07_audio.py --provider elevenlabs` (`10,787` chars ready, `0` ElevenLabs credits spent).
    3. **Next Episode Build:** Build **LWA Ep 2 (`ep08_lwa_knowledge_work` — `One AI Workspace for Docs, Sheets & Gmail (No Code)`)** or **Upload `#5` (`ep05_mcp_rugpull`)**, recommended on **`Orchestrator (Carbon)`** or **`Claude Sonnet 5.5`** (`CLAUDE AND GPT MODELS` pool).

## 2026-12-19 - `[Windows]` `@LearnAIwithHappy` Learn with Antigravity Series Blueprint, Companion Repo & Ep 1 (`ep07_lwa_foundations`) Master V1 Render

* **`[Windows]` `learn-ai-with-happy` + `learnaiwithhappy/learn-with-antigravity` (`62d03e9`)**:
  - Crawled all `15` live `antigravity.google/docs/learn/*` subpages via `/browser`, locked `7` `/grill-me` decisions in [`learn_with_antigravity_series.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/applied-ai-engineering/youtube/learn_with_antigravity_series.md), and expanded [`episode_queue.json`](file:///C:/Users/benso/knowledge/learn-ai-with-happy/episode_queue.json) to `13` episodes (`ep07`–`ep13` queued behind Launch Buffer `#1–#4`).
  - Published public zero-dependency companion hub [`github.com/learnaiwithhappy/learn-with-antigravity`](https://github.com/learnaiwithhappy/learn-with-antigravity) (`62d03e9`, `01-four-habits-foundations/` `6/6` `unittest` + `127.0.0.1:4170` UI sandbox, `0` OPSEC leaks) and added it to `sync_docs_to_drive.ps1` (`11` repos synced to Drive).
  - Locked and rendered **Learn with Antigravity Ep 1** (`ep07_lwa_foundations_master_v1.mp4`, `39.19 MB`, `11:41`, `-14 LUFS`, `en-US-Chirp3-HD-Puck`, `3` CTV thumbnails, `:8772` Studio `scripts/ep07_studio.py`), visually verified frames via `read_file`, and passed `yt_episode_preflight` (`ok: true`, `0` errors, `0` warnings; `stage: "rendered"`).
  - **ElevenLabs `eleven_v4` Dual-Engine TTS Wiring & Voice Clone Playbook (Zero Credits Spent):** Onboarded ElevenLabs (`elevenlabs==2.85.0`, gitignored `.env`), built `scripts/elevenlabs_client.py` + `scripts/elevenlabs_tts.py` (`validate_eleven_v4_text`, `clone-ivc`, `estimate`, `with_raw_response` `character-cost` ledger; `4/4` tests in `tests/test_elevenlabs_tts.py`), upgraded `scripts/build_ep07_audio.py` (`--provider chirp|elevenlabs`), populated `"eleven_v4_text"` across all `12` scenes of `ep07_lwa_foundations_scenes.json` (`10,787` chars, `0` errors/warnings), added `eleven_v4_text` checks to `~/knowledge/scripts/yt_studio_mcp.py` (`6/6` tests), authored [`elevenlabs_v4_voice_clone_playbook.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/youtube-os/elevenlabs_v4_voice_clone_playbook.md), and updated `yt-production-workflow/SKILL.md`.
  - **Next Session Starting Point:** (1) Switch to **`Gemini 4 Neon`** for Phase 1C native multimodal `.mp4` QA on `ep07_lwa_foundations_master_v1.mp4`; (2) reply **`approve unlisted`** to stage Launch Buffer `#1–#4` on `@LearnAIwithHappy`; or (3) run `elevenlabs_tts.py clone-ivc` once you record your `2–3` min voice sample.

---

## 2026-12-17 - `[Windows]` `@LearnAIwithHappy` 4-Video Launch Buffer Rendered, 4 Standalone Repos Live, Multimodal QA & Verified OAuth Handover

* **`[Windows]` `learn-ai-with-happy` (`@LearnAIwithHappy` · `UC7kfCsqqwIcAUk21EXi4j1w`)**:
  - **Phases 1–3 (`29580a3`, `fc1ad01`, `d4b01d3`):** Integrated 2026–2027 Faceless Channel Strategy + OKF Competitive Audit (`docs/youtube-os/`), locked all 7 `/grill-me` architecture decisions in [`launch_buffer_plan.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/youtube-os/launch_buffer_plan.md), published standalone public repos under `Learn AI with Happy` (`github-for-ai-beginners` `a0b3093`, `colab-mcp-starter` `becfc4f`, `okf-v02-memory-defense` `214c52d` `8/8 VERIFIED` alongside `3-letters-okf-ai-memory`), and completed full renders for Buffers `#2` (`ep02_github_draft_v1.mp4`, `11:09`, `37.69 MB`), `#3` (`ep03_memory_defense_master_v1.mp4`, `11:41`, `46.14 MB`), and `#4` (`ep01_colab_draft_v3.mp4`, `09:54`, `49.01 MB`) alongside Buffer `#1` (`09:59`, `jDKuS53OJro`).
  - **Phase 4 Part A (`c218149`):** Executed native multimodal watch-through QA across all 4 `.mp4` masters + 12 CTV thumbnails on `Gemini 4 Neon`; fixed Buffer `#3` Chirp 3: HD phonetic pronunciations (`"v zero..."` -> `"version zero..."` / `"vee zero..."`, `"regex"` -> `"redge-ex"`, `"G P Us"` -> `"G P U compute"`) and fast-remuxed with `tpad=stop_mode=clone`; sanitized Buffer `#2` YouTube description (`| tee -a ~/.zshrc` replacing `>>`); upgraded [`yt_studio_mcp.py`](file:///C:/Users/benso/knowledge/scripts/yt_studio_mcp.py) (`SPOKEN_V_VERSUS_RE`, `RefreshError` self-heal, `--auth` + [`auth_yt_studio.bat`](file:///C:/Users/benso/knowledge/scripts/auth_yt_studio.bat)); seeded the 6-episode queue in [`episode_queue.json`](file:///C:/Users/benso/knowledge/learn-ai-with-happy/episode_queue.json); extended `sync_docs_to_drive.ps1` across 10 repos -> `G:\My Drive\Learn AI with Happy\_Repo_Docs`; and passed `4/4` `confirm_live=False` preflight dry-runs (`errors: []`, `warnings: []`).
  - **Verified OAuth & Next Step:** Refreshed `~/.gemini/youtube_token.json` (`18:55 PST`) and verified via YouTube Data API v3 (`channels().list(mine=True)`) that it is bound to `LearnAIwithHappy` (`@learnaiwithhappy`, `UC7kfCsqqwIcAUk21EXi4j1w`). **Next session:** reply **`approve unlisted`** on `Orchestrator (Carbon)` to stage Buffers `#1`–`#4` as `unlisted` on YouTube, then add the 2 extra `Test & Compare` thumbnails B/C and wire `#1 → #2 → #3 → #4` End Screens in YouTube Studio.

---

## 2026-12-13 - `[Windows]` Beer Judge Mobile Founder Pulse Sync, Unstuck `$35` Meta Ad & `MentorMimo` Hub

* **`[Windows]` `marketing` (`C:\Users\benso\source\repos\marketing`, `beerjudgemobile/marketing` on `main`)**:
  - **Additive Mac/Windows Sync Without Overrides**: Archived earlier divergent Windows commits onto local `windows/short-form-archive`, fast-forwarded `main` cleanly to Mac's `b8bdf30` (preserving all `25` Mac `post_queue.json` entries byte-for-byte, `studio.bat`, `pulse.bat`, and `scheduled_post_runner.py`), layered non-overlapping Windows assets (`campaigns/short-form-holiday/` 12 `9:16` Story PNG/MP4s + 2 `9:16` Problem-First Reels, `campaigns/outreach/club_and_creator_templates.md`, and OKF strategy docs), and appended `14` `status: "draft"` (`scheduled_at: ""`) `9:16` items to `post_queue.json`.
  - **Dynamic Pipeline & Live Meta `Next 3 Up` Reconciliation**: Refactored `load_upcoming_schedule_with_previews()` in `scripts/build_founder_pulse.py` to read `post_queue.json` and `youtube/playlist_config.json` dynamically, cross-check live `fb.scheduled_posts` (`_matches_live_fb_schedule`) so unscheduled posts automatically drop out of `Next 3 Up`, and demoted two unscheduled static posts (`post_wk4_tip`, `post_try_it_now_qr`) back to `draft` to match Facebook's 5 live scheduled drops (`Dec 14 EZ Blonde → Dec 16 5-Card Carousel → Dec 18 Club Night → Dec 21 Neighbor Fence → Dec 23 Grain-to-Glass Story`).
  - **Unstuck `$35` Meta Ad (`52537699297606`) & Fixed 4 PM UTC Rollover**: Updated Ad Set `52537699580006` in-place via Meta Graph API from `LANDING_PAGE_VIEWS` to `LINK_CLICKS` (`budget_remaining: 3500`, clean 7-day end time `2026-12-20T18:50:52-0800`), added `pacific_day_key()` (`America/Los_Angeles`) to `scripts/bjm_pulse_counter_snippet.php` + `_normalize_ga_pacific_today()` in `build_founder_pulse.py` (`137` visitors today), seeded zero-secret/zero-PII cross-host snapshot `knowledge/.pulse_feed_snapshot.json`, added topbar `3/6 Live Now · 3 Mac Sync` status + `pull_mac_secrets.bat`, and synced `BJM_Founder_Pulse_Dashboard.html` to `G:\My Drive\Brew Judge Mobile & Brewing\`.
* **`[Windows]` `MentorMimo` (`C:\Users\benso\source\repos\MentorMimo`, `github.com/bsookying/MentorMimo` @ `f2457a9`)**:
  - Pushed private mentoring hub for `OKAYMIMOT`, synced 7 sources to Gemini Notebook `2a8f63b6-02a4-4499-ac2b-2751023db8c7`, and saved email handoff docs in `G:\My Drive\MentorMimo\`.
* **Next Step**: Pull `origin/main` on macOS (`git pull`) so Monday's scheduled drops and Mac's live 6/6 Pulse rebuild incorporate the updated `build_founder_pulse.py`, `post_queue.json`, and WordPress counter timezone fix.

---

## 2026-12-12 - `[Windows]` Beer Judge Mobile Master Marketing Plan, Meta API Setup & Google Drive Docs

* **`[Windows]` `marketing` (`C:\Users\benso\source\repos\marketing`)**:
  - **90-Day Master Marketing Plan & Copy Kit**: Created [`master_marketing_plan.md`](file:///C:/Users/benso/source/repos/marketing/knowledge/campaigns/master_marketing_plan.md) (`$50–$150/mo` paid budget, `2–4 hrs/wk` founder cadence) and [`club_and_creator_templates.md`](file:///C:/Users/benso/source/repos/marketing/campaigns/outreach/club_and_creator_templates.md) (homebrew club outreach, Brewfather/BeerSmith/HomebrewTalk maker posts, creator pitches, giveaway, and ASO copy anchored on `"Grain to Glass Feedback System"` + `https://beerjudgemobile.com`), plus Google Drive `.docx` handoffs in `G:\My Drive\Brew Judge Mobile & Brewing\`.
  - **Meta Graph & Ads API Reference ([`meta_account_and_ads_reference.md`](file:///C:/Users/benso/source/repos/marketing/knowledge/campaigns/meta_account_and_ads_reference.md))**: Connected gitignored local `~/.gemini/config/.fb_page_secrets.json` (`mcp-fb-page` / `fb_page_cli.py`) and recorded verified IDs (zero tokens stored in docs): Business Portfolio `Beer Judge Mobile Beta`, Meta App `Gemini` (with Page + `ads_read`/`ads_management`), Primary Page `Beer Judge Mobile` (`477952378732661`, `83` followers), Secondary Page `Beer Judge Mobile Beta Testers` (`197819183417493`, `29` followers — rename in FB UI only), Ad Account `act_52305846` (`$138.11` lifetime spend, active campaign `52537699297606`), and API-verified interests (`Homebrewing` `6004114906824`, `Craft Beer and Brewing` `6016144802416`; `Brewfather` and `BeerSmith` unavailable).
  - **Anti-Friction Rule**: Always query Meta Graph API directly (instead of asking Ben to hunt through Meta Business Suite), give 1 single UI click when browser action is unavoidable, and use `search_web` for `r/Homebrewing`/HomebrewTalk topics (Reddit public API/RSS and Meta Groups API are shut down).
  - **Evening Meta System User & IG Milestone**: Claimed Ad Account `act_52305846` into `Beer Judge Mobile Beta`, renamed Meta App `1660090715855369` (`Gemini` -> `Beer Judge Mobile`), created Admin System User `BJM Automation` (`61597485211460`), and saved the verified `expires: NEVER` System User token (`26` scopes) to gitignored `~/.gemini/config/.fb_page_secrets.json`. Audited IG `@beerjudgemobile` (`17841465238615430`, `14` followers; flagged Apple-only bio link -> `https://beerjudgemobile.com/get/?src=ig`), documented `error_subcode 1885183` Dev-mode `adcreatives` limit, and noted Primary Page `477952378732661` requires **Request access to a Facebook Page** (owned by the yellow `Beer Judge Mobile` portfolio).
  - **Night `/grill-me` Architecture Lock, Ads Guardrails, Pixel & Steve Handoff**: Locked the 3-Week `$150` Holiday Meta Ads Ramp (`Dec 12–19` `$35` live Recipe Import Reel `52537699297606` → `Dec 20–25` `$35` Concept 2 vs Concept 3 hook test → `Dec 26–Jan 3` `$80` "Q5" Holiday Brew Week surge), retired secondary *Beta Testers* Page `197819183417493` in favor of main Page `477952378732661` + `@beerjudgemobile` IG, and adopted Weekly Batch Approval (`3–4x/week`, Week 1 staged in `post_queue.json`). Applied live guardrails on `act_52305846`: paused `4` finished 2025 Boost campaigns (`6657887877202`, `6642698308402`, `6625834701602`, `6617859889002`), locked hard **`$160` new-spend ceiling (`$298.11` cumulative cap)**, set `21+` US age floor & disabled `Audience Network`, created Automated Kill Rule `1810428653586356`, and created `Beer Judge Mobile Web Pixel` (`1492549956313525`). Synced `Beer Judge Mobile - Meta Pixel & Smart Link Tracking Setup (For Steve).docx` to `G:\My Drive\Brew Judge Mobile & Brewing\` (Pixel installation + Steve's 3 Page Admin clicks at `https://www.facebook.com/settings/?tab=profile_access`: upgrade Ben to Full control, remove Karla, approve pending `Beer Judge Mobile Beta` `3665428403778320` partner request). Confirmed Business Verification on Meta App `1660090715855369` is already **`In review`** (`1–3 business days` before clicking `Publish`).

---

## 2026-12-12 - `[Windows]` YouTube MCP Stack (`youtube-studio-mcp` + `mcp-yt-studio`) & 7-Stage Production Workflow

* **`[Windows]` YouTube Production & Analytics Stack (`@LearnAIwithHappy` + `@beer-iq`)**:
  - **Option A (`youtube-studio-mcp` `v0.3.1`):** Installed `pauling-ai/youtube-mcp-server` into isolated Python 3.12 venv (`~/.gemini/mcp-venvs/youtube-studio`), staged `client_secret.json` outside git in `~/.youtube-mcp/`, created one-click auth helper (`~/knowledge/scripts/auth_youtube_mcp.bat`), and registered in `~/.gemini/config/mcp_config.json`.
  - **Option C (`mcp-yt-studio`):** Built pure-Python stdlib stdio MCP server (`~/knowledge/scripts/yt_studio_mcp.py`, `5/5` `unittest` cases passing in `test_yt_studio_mcp.py`) supporting both `@LearnAIwithHappy` (`UC7kfCsqqwIcAUk21EXi4j1w`) and `@beer-iq` (`UCrTevOZsL_xuQrvEWRaHciw`) with `yt_series_queue`, `yt_episode_preflight` (title/description/OPSEC/BJCP-ban/YPP `8:30`/TTS/zero-`zoompan`/thumbnail checks), `yt_render_status`, `yt_multimodal_qa`, `yt_safe_upload`, and `yt_safe_metadata` (`confirm_live=False` dry-run & hard Brand Channel lock).
  - **Unified Workflow & Safety Plugin:** Created global skill `~/.gemini/config/skills/yt-production-workflow/SKILL.md` (7-stage Discover → Research → Script Lock → Visuals & Voice → Render & QA → Pre-Flight & Safe Stage → Analytics Feedback Loop, consolidating Visual Thinker First, stylized `Rough.js` stick-figure dudes, official logos, `#0C0E12` obsidian palette, and smooth sub-pixel zero-`zoompan` motion) plus plugin `~/.gemini/config/plugins/yt-production-studio/` (`rules/AGENTS.md`).
  - **Next Step (Human One-Time Action):** Enable **YouTube Analytics API** and **YouTube Reporting API** on GCP project `yt-manager`, run `.\knowledge\scripts\auth_youtube_mcp.bat` once selecting `@LearnAIwithHappy`, and restart AGY CLI to load the two new MCP servers.

---

## 2026-12-12 - `[Windows]` AGY Dashboard `v3.0.0` Shipped & `v4` Phase 4A Stitch Mockups Complete

* **`[Windows]` `agy-dashboard` (`github.com/learnaiwithhappy/agy-dashboard`, `main` @ `4c5bb91`, Tag `v3.0.0`)**:
  - **Shipped `v3.0.0`** (`54/54` unit & security tests passing, `--snapshot` offline bundle clean, Playwright 6-tab Dark/Light + `Stream-Safe: ON` verified with `0` console/CSP errors): modular CVD-safe *Obsidian Focus* UI, `/compact` `CHECKPOINT` meter fix, 7-step loopback safe-write backend (`actions.py`), Coach Brain & AI Habits Score, Actionable Tool Habits, Guided Tip of the Day, Swarm Traces, Skills Manager + opt-in Gemini Notebook (`nlm`) audio briefing, Multi-Account Repos Hub + local Commit with diff & Undo, sanitized MCP Tool Drawer, and 3-step Welcome Guide.
  - **Locked `v4` Plan (`Embedded Terminal Cockpit & Live Control`)** via 9-question `/grill-me` → `/plan` ([`~/knowledge/agy-dashboard/v4_implementation_plan.md`](./agy-dashboard/v4_implementation_plan.md)): resizable Split-Pane Drawer + 3-Column Cockpit Mode, 100% zero-install stack (vendored MIT `xterm.js`, stdlib Windows ConPTY `ctypes` / POSIX `pty`, stdlib RFC 6455 WebSocket), strict `agy`-only PTY security gate + 30s single-use `ws_ticket` + `--no-terminal`, 3-tab Launch Bar, stage-without-Enter `▶ Send to Terminal`, equal-length Stream-Safe PTY scrubbing + Blur Curtain + `maskBranchName()`, cached `agy usage --json` Live Quota Sync, safe MCP/Plugin toggles, Idle Conversation Compactor, real-time SSE HUD watcher, and non-intrusive Live Co-Pilot bar.
  - **Completed Phase 4A (Stitch Mockups & Neon Visual Audit):** Generated Split-Pane (`screens/e54a4dbdf75c4443b23652f1f9802ce5`) and 3-Column Cockpit (`screens/1e07db99bd2d46f9b5010c46d4f4e19c`) renders in Stitch project `6512477605481222129`, audited contrast/layout with Gemini 4 Neon, and locked Section 6 into [`~/knowledge/agy-dashboard/DESIGN.md`](./agy-dashboard/DESIGN.md).
  - **Next Step:** Switch Orchestrator Planner to **Gemini 4 Carbon** (Executor: **Gemini 4 Hydrogen**) to build **Milestone v4.1** (`pty_bridge.py`, `ws_stdlib.py`, 8-step ticket gate, `tests/test_terminal_v41.py`) — or run `v4.1 → v4.0.0` via `/goal`.

---

## 2026-12-10 - `[Windows]` AGY Dashboard v2.1 Coach Playbook, Multi-Account Git Identity & v3 Planning Backlog

* **`[Windows]` `agy-dashboard` (`github.com/learnaiwithhappy/agy-dashboard`, `main` @ `542b948`)**:
  - Shipped **v2.1 Smart Rules & Skills Coach Playbook** (`4222349`): new `coach.py` (corrections, error signatures, workflow themes, tool loops, context bloat), a 14-day lookback, read-only `GEMINI.md` duplicate hiding, Dismiss/Applied stored in localStorage, Copy AGY Prompt / Copy Markdown buttons, `💡 Try:` skill chips, Stream-Safe masking, 11 `unittest` cases passing. Fix `542b948`: corrected the Windows Python guidance (`py -0p` fails → `where.exe python`, take the first non-WindowsApps entry).
  - Registered as Project #10 in `index.md`.
* **Global `GEMINI.md` rules added from Coach cards**: Windows real-Python path (`$env:LOCALAPPDATA\Python\bin\python.exe`) and **Git Author Identity (Auto by GitHub Account)**.
* **Multi-account git identity**: `~/.gitconfig` `includeIf "hasconfig:remote.*.url:..."` → `~/.gitconfig-bsookying` / `-learnaiwithhappy` / `-beerjudgemobile`, with a `bsookying/learn-ai-with-happy` override → channel identity, plus `user.useConfigOnly = true`. Cleared repo-local identities in 20 repos. Backup: `~/.gitconfig.bak-20261210`.
* **v3 Planning Backlog** captured at [`~/knowledge/agy-dashboard/planning_backlog.md`](file:///C:/Users/benso/knowledge/agy-dashboard/planning_backlog.md):
  - North Star: help users get the most out of their Gemini subscription and keep improving their AI habits, via the "so what?" test.
  - Bug: the context/compact meter doesn't update after `/compact`.
  - Feature areas: UI overhaul and pill organization; embedded AGY terminal; beginner-friendly Overview/Usage; Top Tools rework (7 ideas); Recent Tasks & Coach overhaul; Skills overhaul + `nlm-cli` underused-skills **audio briefing** (inline player, cached by the local server) + skill on/off toggles; Repos tab; MCP & Plugin management.
  - Found: `nlm-cli` v0.16.9 is installed, but `nlm login --check` reports no `default` profile and the MCP isn't loaded in AGY yet.
* **Next Step**: Run a big `/grill-me` → `/plan` session over the backlog (start with the North Star + information architecture, then the terminal/write-backend decision).

---

## 2026-12-10 - `[Windows]` `@LearnAIwithHappy` Episode #1 Locked (`jDKuS53OJro`), Mac Replication & `[Windows]` Ep #2 Tangent Checkpoint

* **`[Windows]` `learn-ai-with-happy` (`@LearnAIwithHappy` · `UC7kfCsqqwIcAUk21EXi4j1w`)**:
  - **Episode #1 Locked & Staged `unlisted` (`jDKuS53OJro` · Master V20 · `09:59` · `-14 LUFS`):** Finalized `3 Letters That Fixed My AI Memory & Token Problem` with grounded startup token math (`~25 files ≈ 25K → 3 OKF files ≈ 2K`), zero `bsookying` handles anywhere, plain-English `wrap up` skill alignment, full Show Notes + copy-paste prompts, neon `OKF — ZERO AI AMNESIA` thumbnail set live via API, and brand-clean companion starter repo `github.com/learnaiwithhappy/3-letters-okf-ai-memory`.
  - **Cross-Platform Pipeline & MacBook Replication:** Packaged reusable Dark-Mode Excalidraw engine into `scripts/excalidraw_episode_kit.py`, synced MacBook (`happylife@192.168.4.54`) with `.venv` + all 5 local secrets + `sync_agy.py pull`, and locked the clean 4-episode Season 1 linear map (`Ep 1 OKF → Ep 2 GitHub Basics → Ep 3 Gemini Notebook/NotebookLM → Ep 4 Google AI Studio`, with Obsidian promoted to Season 2).
  - **`[Windows]` Episode #2 Tangent (`GitHub Basics for AI Project Builders (Setup in 10 Min)`) — Master V1 (`06:08`):** Built independent 10-scene cut (`ep02_github_basics_ai_builders_beat_sheet.md`, `scripts/ep02_win_studio.py` on `:8778`, local gitignored `output/ep02_github/ep02_github_master_v1.mp4` + 3 thumbnails). Coexists cleanly alongside **`[macOS]`** 13-scene (`10:35`) Draft V1 (`c6d13e0`, `scripts/ep02_studio.py` on `:8769`) — nothing uploaded to YouTube yet.
  - **Cross-Machine Convention:** Tag log entries with **`[Windows]`** or **`[macOS]`** when working in parallel across machines so merging tangents stays unambiguous.
  - **Next Step:** Compare `[Windows]` (`06:08` 10-scene) vs. `[macOS]` (`10:35` 13-scene) Ep #2 cuts, lock the winning version (or merge best elements), stage `unlisted` to `@LearnAIwithHappy` via `youtube_cli.py`, then kick off Episode #3 (**Gemini Notebook / NotebookLM + MCP**).

---

## 2026-12-03 - 4-Week Claude Corps Fellowship Sprint, `ai-bootcamp` Consolidation, Gemini Notebook MCP Setup & Episode 0 Happy Cooper Trailer

* **Consolidated `github.com/bsookying/ai-bootcamp` (`main` @ `404203a` — Public Template Repo, author `bsookying <bensookying@gmail.com>`)**:
  - Built a 100% free-tier, beginner-friendly **4-Week Claude Corps Fellowship Sprint** (`tracks/claude-corps/`) mapped directly to the official **Anthropic × CodePath Claude Corps Cohort 3** checklist & job posting (rolling deadline Feb 28, 2027, $85K + benefits, 700 fellows, "utility player" responsibilities).
  - Created unified realistic nonprofit datasets (*Harborlight Community Pantry*: `pantry_inbox_messages.csv`, `messy_volunteer_signups.csv`, `seed_database.py` -> verified `harborlight_pantry.db` `16,384` bytes), 6 zero-install hands-on labs (AI Fluency/HITL Audit, browser SQLite/SQL, Google Colab Python cleaner, live HTML/GitHub Pages dashboard, Google Forms/Sheets automation + 1-page Staff Runbook, timed 90-min Mock Take-Home + rubric), real-world *"Why You're Learning This"* context per week in `CURRICULUM.md`, Socratic `AGY_COACH_PROMPT.md`, and `application-kit/`.
  - Implemented Option 1 **"Show Your Work"** mentor accountability: `.github/ISSUE_TEMPLATE/4-week-progress-tracker.md`, 6 `submissions/` `PROOF_OF_WORK.md` templates, `MENTOR_GUIDE.md` (5-min spot-check rubric), and `--claude-corps` scorecard support in `scripts/check_progress.py` (all 3 scripts verified `exit 0`). Deleted redundant standalone `claude-corps-launchpad` repo & local folder.
  - Added optional 5-minute **Google Gemini Notebook (`nlm-cli` + `nlm setup add antigravity`)** read/write MCP bridge setup to `docs/06-notebooklm-and-proof-of-work.md`, `AGENTS.md`, and portable `scripts/nlm_login.bat`.
* **Road to Claude Corps YouTube Series — Episode 0 (*Happy Cooper's First-Person Trailer*)**:
  - Authored first-person 5-episode arc (`tracks/claude-corps/video-series/SERIES_SUMMARY.md`), rendered 6 crisp 1920×1080 Playwright studio plates + refreshed `assets/start-here-video-cover.png`, and produced the 1080p Master MP4 (`ep00_road_to_claude_corps_trailer_master_16x9.mp4`, `2:23`, `35.84 MB`, Google Cloud TTS Chirp 3 HD + `-14 LUFS`) + `1280×720` thumbnail.
  - Uploaded Episode 0 to `@learnaiwithhappy` as `unlisted` (`https://youtu.be/ZfLDyhbuYAY`, Studio: `https://studio.youtube.com/video/ZfLDyhbuYAY/edit`), replaced `Build_AI_Agents_with_a_Terminal_Coach.m4a` with the fresh 2:23 audio track, and updated `ai-bootcamp/README.md`.
* **Next Steps**:
  1. Flip Episode 0 (`ZfLDyhbuYAY`) to **Public** in YouTube Studio (and attach `ep00_road_to_claude_corps_thumbnail_1280x720.png` once channel phone verification is complete).
  2. Run `scripts\nlm_login.bat` once in Windows to authenticate `nlm-cli` and sync `ai-bootcamp` into Google Gemini Notebook.
  3. Produce **Episode 1 (Week 1 — Happy Cooper: Earning the Certs & Catching AI's Mistakes)** when ready.

---

## 2026-12-01 - Global 24-Prompt Workflow Ops Playbook

* **Global OKF v0.2 Workflow Ops Playbook ([`~/knowledge/playbooks/workflow_ops_24_prompts.md`](./playbooks/workflow_ops_24_prompts.md))**:
  - Authored portable, project-agnostic 6-stage × 4-prompt (`24`-prompt) lifecycle playbook (`Stage 1: Map the Work` `1–4`, `Stage 2: Spot the Friction` `5–8`, `Stage 3: Document the System` `9–12`, `Stage 4: Plan Automation` `13–16`, `Stage 5: Test & Protect` `17–20`, `Stage 6: Measure & Maintain` `21–24`) with a "Pick Your Stage" quick selector, 3 run modes, and `0` third-party skill bloat.
  - Registered and linked the playbook in [`~/knowledge/playbooks/index.md`](./playbooks/index.md) and [`~/knowledge/index.md`](./index.md) under Section `#4 Portable AGY Global Workspace`.

---

## 2026-11-30 / 2026-12-01 - `@learnaiwithhappy` 2-Layer YouTube OS, 4-Folder Series Engine & 3-Track `/teamwork` Sprint (`VICTORY CONFIRMED`)

* **2-Layer YouTube Operating System & 4-Folder Series Engine (`learn-ai-with-happy` `7e308cd`, `mastering-caldera` `62fdc32`, `mastering-gemini-agents` `cd441d6` — pushed on `main`)**:
  - Built canonical Layer 1 Channel OS under `learn-ai-with-happy/docs/youtube-os/` (`index.md`, `prompt_runner_kit.md`, `channel_positioning_and_backlog.md` with 100 ranked ideas, `growth_and_algorithm_system.md`, `monetization_system.md`, `analytics_review_system.md`).
  - Built and user-reviewed 16 OKF v0.2 Layer 2 `youtube/` files across all 4 project folders (`agentic-ai-security-labs`, `security-tools`, `mastering-caldera`, `mastering-gemini-agents`), baked the **Mandatory 15-Second Plain-English Jargon Gate** into `prompt_runner_kit.md` and all 4 strategies, and locked **Option 1 (*AI Career & Job Research Agent*)** as the `mastering-gemini-agents` EP05 Capstone.
* **3-Track `/teamwork` Execution Sprint (`VICTORY CONFIRMED` — uncommitted for user review across all 3 repos)**:
  - **Track 1 (Skill Security Audit & Deterministic Secret Hooks):** Authored read-only audit [skill_security_audit.md](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/skill_security_audit.md) (`Aaryan1524/Visualize` & `mankidev/antialgorithm`: Adapt-Only; `petergyang/video-explainer`: Reject; `0` third-party skills installed). Installed and verified deterministic Python `.git/hooks/pre-commit` secret scanning across `learn-ai-with-happy`, `mastering-caldera`, and `mastering-gemini-agents` (leaving intentional unstaged `app.py` untouched).
  - **Track 2 (`@learnaiwithhappy` Episode Pack & Shorts):** Built `learn-ai-with-happy/applied-ai-engineering/youtube/` (`index.md`, `series_strategy.md`, `production_workflow.md`, `ep01_claude_secret_codes_debunked_pack.md`, `ep01_claude_secret_codes_debunked_shorts.md`) debunking "Claude Secret Codes" and teaching the 4-file AI setup & 5-agent team in plain English (`1,439` spoken words, 15-Second Jargon Gate verified).
  - **Track 3 (Project Integration — Both Deliverables):**
    - **3A (`learn-ai-with-happy`):** Built HTML/CSS/SVG + Playwright + `imageio_ffmpeg` B-roll explainer prototype (`scripts/broll_explainer/`, `tests/test_broll_explainer.py` `23/23` pass, `docs/broll_explainer_prototype.md`).
    - **3B (`mastering-gemini-agents`):** Extracted `cracked`/`OfferHunter` patterns into `docs/ep05_capstone_patterns.md` and built runnable `episodes/ep05/` starter (`models.py`, `approval_gate.py`, `mcp_tools.py`, `evals/`, `tests/test_ep05_capstone.py` — `28/28` unit tests + `20/20` offline evals pass).
  - **Next Step:** Review uncommitted changes across the 3 repos (and add `# pre-commit: allow` if committing the intentional `INTERNAL_ADMIN_TOKEN` line in `app.py`), then commit & push when ready.

---

## 2026-11-28 - Obsidian Local Vault Migration (`C:\Users\benso\Obsidian\Main`), Official Sync, OKF Templates & Excalidraw Presentations

* **Obsidian Vault Migration & Sync Architecture (`C:\Users\benso\Obsidian\Main`)**:
  - Audited and safely copied Ben's Obsidian vault out of Google Drive (`G:\My Drive\Obsidian\Plaud Notes`, kept untouched as backup) into local SSD `C:\Users\benso\Obsidian\Main` (`105` real files migrated, `80` junk/`.gdoc`/`desktop.ini`/`Antigravity-x64.exe` excluded, `6` exact Drive duplicates skipped, `2` non-identical conflict copies safely preserved in `00 Inbox/` with `[REVIEW-DUP]` prefix).
  - Disabled `remotely-save` to prevent double-sync conflicts with **Official Obsidian Sync** (Windows PCs, Mac, Android) and flattened the nested `Terraform Study` vault.
  - Organized vault into a strict 2–3 level, OPSEC-separated OKF structure: `00 Inbox/Plaud/`, `10 Work/{_General Meetings, TS Labs/{Meetings, Documentation, Presentations}}`, `20 Business/SS Solutions/{Beer Judge Mobile/{Business, Technology, Finance, Legal}, Learn AI with Happy/{Business, Technology, Finance, Legal, Presentations}}`, `30 Personal/{Reviews, Learning/{Antigravity, AI Engineering, Excalidraw, Terraform}, Professional Portfolio, Drawings}`, and `90 System/{Templates, Attachments, Excalidraw Scripts}`.
  - Fixed broken YAML frontmatter and table-trapped checkboxes in `Meeting Template.md`, `Plaud Meeting Notes.md`, and `Working Session Template.md`; added `Weekly Notes Review.md` with live `obsidian-tasks-plugin` rollups; wired `templater-obsidian` to `90 System/Templates` with 4 folder auto-triggers.
  - Configured Excalidraw (`pngExportScale: 2`, `90 System/Excalidraw Scripts`) with a two-sided 3-slide `16:9` `Excalidraw Presentation Template.excalidraw.md` (`960×540` → `1920×1080` HD) and 1-click `Create 16x9 Slide Frame.md` automation script.
  - Live-verified native Obsidian HTTP MCP (`https://127.0.0.1:27124/vault/` → `200 OK` serving `00 Inbox/`, `10 Work/`, `20 Business/`, `30 Personal/`, `90 System/`, `index.md`) and updated `~/knowledge/playbooks/obsidian_mcp_and_visual_pkm.md`.

---

## 2026-11-27 - `ai-bootcamp` Template Repo, `@learnaiwithhappy` YouTube API & Branding, Live NotebookLM Skill, Google AI Studio CLI & "My Killer AI Setup" Blueprint

* **5-Step Google AI Pro Builder Setup Episode, Silky Sub-Pixel Visual Engine, Reusable Skills & Runnable `google-adk` Starter (`learn-ai-with-happy`)**:
  - Authored locked plain-English verbatim script (`applied-ai-engineering/my-killer-ai-setup/builder_setup_google_ai_pro_adk.md`, `~14 min` YPP sweet spot) connecting all 5 steps: Gemini Agent Planner Skill -> Google Drive -> Gemini Notebook Grounding + Mind Map/Reports/Audio Overview -> OKF folders + `!` `nlm` MCP bridge + `adk-agent-bootstrap` Antigravity Skill -> Google AI Studio + `.env` security note -> `!` `google-adk` + `adk web` trace check -> CI/CD agent pipeline Wrap-Up -> Lab 1.
  - Built reusable Masterclass Gemini Skill (`prompts/agent-planner-skill.md`), Antigravity Skill (`skills/adk-agent-bootstrap/SKILL.md`), OKF Skills Guide (`docs/how-to-build-antigravity-skills.md`), and runnable OKF `applied-ai-engineering/google-adk-starter/` (`7/7` unit tests passing).
  - Upgraded `scripts/visual_engine.py` to silky-smooth sub-pixel Pillow `AFFINE` zoom (zero FFmpeg `zoompan` shake) + ducked `-26 dB` ambient bed + SFX, built automated Studio Chrome CDP capture scripts (`capture_part1_media.py`, `capture_builder_setup.py`, `.bat` launchers), generated 19 `1920x1080` HTML/CSS plates (`plates_builder_setup/`), and wired `episode_builder_setup.json` (`38` beats, `43` shots, `29/29` assets aligned) as `builder_setup` in `produce_track1.py` & `studio_viewer.py`.
  - Also shipped standalone public repo `github.com/bsookying/agy-project-starter` (`main` @ `b7c5aad`, `5:59` interactive YouTube embed `https://youtu.be/I31WPpWabV8`, 100% read-only Code Review workflow).

* **2-Part Google AI Pro Mini-Series (`learn-ai-with-happy`, Milestones M1–M3)**:
  - **Part 1 Polish & QA (M1):** Audited `episode_track1.json` (Beat 13 `$19.99/mo` + Gemini/Claude inside Antigravity framing, Beat 16 `media_clip`, full `metadata` + `thumbnail` spec with `Gemini Web` + `Gemini Notebook`), regenerated `output/thumbnail_1280x720.png`, ran `aistudio_cli.py chapters` QA, and authored `part1_master_checklist.md`.
  - **Part 2 Full Build & QA (M2–M3):** Created external Antigravity skill `~/.gemini/antigravity-cli/skills/nlm-cli/SKILL.md` (+ `references/nlm_ai_manual.md`, `1,068` lines, `55` MCP tools in `v0.16.9`), expanded `track1_part2_terminal_mcp_bridge.md` & `episode_part2.json` (28 beats, `10:07.32` @ `-14.8 LUFS`, 3 `9:16` Shorts `-14.9` to `-15.0 LUFS`, `1280×720` thumbnail), ran `aistudio_cli.py chapters` QA, and authored `part2_master_checklist.md`.
  - **Studio Pipeline & OKF Sync (M1–M3):** Parameterized `scripts/produce_track1.py` (`--episode`, `--spec`, `--thumb-only`, `-af loudnorm` on Shorts), upgraded `scripts/studio_viewer.py` (`:8767`, `?ep=` routing, isolated reset, `206`/`416` streaming), built `scripts/export_scripts_docx.py`, hardened `.gitignore` (`output/`, `media/`, `*token*.json`, `*client_secret*.json`), and synced repo `docs/` + `~/knowledge/learn-ai-with-happy/` + `~/knowledge/index.md`.

* **AI Agent Builder Bootcamp (`github.com/bsookying/ai-bootcamp` [Private Template], `main` @ `afad114`)**:
  - Built a complete one-prompt, dual-tool (**Antigravity** `AGENTS.md` + **Claude Code** `CLAUDE.md`) onboarding bootcamp tailored for early-career & hands-on career-switchers.
  - Added 7 OKF guides (`docs/00`–`06`) with consistent *Why → How You Apply It → Estimated Time → What Done Looks Like* frames, dedicated 5-part concept callouts (`.env`, Git/GitHub, Google AI Studio `$0` API key, Tokens/Context, JSON, MCP, Evals/Guardrails, Global vs. Project Rules), **Lab 0 (`AIBootcamp` Google NotebookLM Mind Map)**, daily recurring AI habits, **Teach-It-Back Gate**, and stdlib-only `scripts/check_progress.py` (`14` verified milestones).
  - Rendered Ben's `1:47` voice overview (`Build_AI_Agents_with_a_Terminal_Coach.m4a`) into a 1080p animated-waveform `.mp4`, uploaded to `@learnaiwithhappy` (`https://youtu.be/lAUQLlpouUo`), and embedded a 1-click studio cover card (`assets/start-here-video-cover.png`) right under the `README.md` title.
* **Learn AI with Happy (`github.com/bsookying/learn-ai-with-happy` [Public], `main` @ `969b960` + `~/knowledge/learn-ai-with-happy/`)**:
  - Connected **YouTube Data API v3** (`~/knowledge/scripts/youtube_cli.py`, local OAuth secrets in `~/.gemini/`) to **`LearnAIwithHappy` (`@learnaiwithhappy`, `UC7kfCsqqwIcAUk21EXi4j1w`)**.
  - Generated & pushed live `2560×1440` warm-amber/charcoal banner (`Easy-to-follow labs. Build real AI skills. Build your Portfolio.` | `AI Agents` · `Antigravity + Claude Code` · `Applied Learning`), updated channel description (no "free" lock-in) & SEO keywords, and created circle-safe `800×800` avatar + `150×150` watermark (`docs/brand/`, `docs/youtube_channel_setup.md`, private `~/knowledge/learn-ai-with-happy/youtube_channel_ops.md`).
  - Connected & live-verified **Google NotebookLM skill** (patched `auth_manager.py` & `ask_question.py` for Google's `notebook.google.com` domain) and registered **`Faceless YouTube Production Workflows`** (`12085d44-2529-45f9-ac48-840623b23f35`).
  - Connected & live-verified **Google AI Studio** (`~/knowledge/scripts/aistudio_cli.py`, `gemini-3.8-flash`, key stored safely in `~/.gemini/aistudio.env`, Desktop file removed) with `test`, `ask`, and `chapters` (automated YouTube Chapters + Shorts timestamps + Video QA).
  - Connected & live-verified **Google Cloud Text-to-Speech (`Chirp 3: HD`)** (`~/knowledge/scripts/tts_cli.py`, OAuth via `yt-manager` `25285982070` -> `~/.gemini/tts_token.json`, `1M chars/mo` free tier, `$10/mo` budget cap, default `en-US-Chirp3-HD-Charon`, swappable anytime).
  - Authored 2-layer **"My Killer AI Setup"** Master Ecosystem Blueprint (`~/knowledge/learn-ai-with-happy/my_killer_ai_setup.md`), **"Draft Cheap, Polish High-Quality"** two-pass production rule, and 3 full flagship YouTube scripts + 9 Shorts (`ep01`–`ep03`, exported to `G:\My Drive\Learn AI with Happy\My_Killer_AI_Setup_Scripts_Review.docx`).

---

## 2026-11-24 - `mastering-caldera` Content-Sharpening Sprint (`EP01`/`EP02` `VICTORY CONFIRMED`), Google Docs Script Export & Portable OBS WebSocket Integration

* **Mastering Caldera (`github.com/bsookying/mastering-caldera` [Private], `main`)**:
  - Completed `/grill-me` → `/plan` → `/teamwork` Content-Sharpening Sprint (`VICTORY CONFIRMED` by independent Victory Auditor):
    - Built reusable `scripts/explainer_templates.py` (`network_flow`, `zoom_spotlight`, `metric_counter`, `--selftest` `5/5 PASS`) and wired into `scripts/produce_episode.py` with HUD-safe `bottom-right`/`top` fullscreen Cockpit lower-thirds (`0` overlap with `⚡ SYSTEM UTILIZATION`).
    - Retired `episodes/ep00/` so Happy Studio opens directly on `ep01`.
    - Rewrote & verified **`EP01`** (`09:50`, `34` micro-beats @ `17.4s` avg, `-14.14 LUFS`, 3 Shorts) and **`EP02`** (`09:28`, `33` micro-beats @ `17.2s` avg, `-14.07 LUFS`, 3 Shorts).
  - Exported all Season 1 scripts (`EP01`–`EP08` + Shorts) to Google Drive (`G:\My Drive\Mastering Caldera\Mastering_Caldera_Season1_Scripts_Review.docx`) for direct Google Docs editing, mirrored in `docs/season1_narration_review.md`.
  - Built & live-verified **OBS Studio WebSocket v5** integration (`scripts/obs_capture.py` + Happy Studio `/cockpit` `● Record OBS` / `■ Stop OBS` auto-ingest into `episodes/epXX/media/`, `.env` gitignored) and wrote full cross-platform setup guide in `docs/obs_setup_guide.md`.
  - **Next Session Starting Point (macOS Portable Setup & Script Sync)**:
    1. **Pull Latest**: `python3 ~/knowledge/scripts/sync_agy.py pull` and `git -C ~/mastering-caldera pull origin main`.
    2. **Replicate OBS Studio Setup on macOS** (follow `docs/obs_setup_guide.md`): `brew install --cask obs`, `pip install obsws-python`, grant macOS Screen Recording permission, enable OBS WebSocket v5 (`127.0.0.1:4455`), save local `.env`, and verify `python3 scripts/obs_capture.py status` (`connected: true`).
    3. **Sync Any Google Docs Script Edits**: If Ben edited `Mastering_Caldera_Season1_Scripts_Review.docx` in Google Drive, sync those edits back into `episodes/epXX/episode.json` and re-render, then roll out the sharpened micro-beat + animated explainer + Split-Screen Cockpit workflow to **`EP03`–`EP06`**.

---

## 2026-11-23 - `mastering-caldera` Sprint B (`EP01`/`EP02`), Cockpit System Utilization HUD, Reusable Capture Factory & Content-Sharpening Workflow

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

## 2026-11-21 - `learn-ai-with-happy` Foundation, `automation-testing` Consolidation, `living-portfolio` v1 & Windows `fb-community-manager`

* **Learn AI with Happy (`github.com/bsookying/learn-ai-with-happy`, Public — 3-Pillar Layout, 10/10 OWASP × ATLAS Labs, DVMCP Guide, Episode 00 Setup & Windows Podman Benchmark)**:
  - Finalized clean 3-pillar top-level layout (`applied-ai-engineering/` w/ `architecture/` showcase, `agentic-ai-security-labs/` w/ `owasp-atlas-labs/` 10/10 Live + `ai-goat-walkthroughs/01-damn-vulnerable-mcp-server/`, `security-tools/` w/ `mitre-caldera-training/`), `docs/` (`roadmap.md`, `architecture_blueprint.md`, `design_and_dev_process.md`, `setup/`, `log.md`), and GitHub Actions `.github/workflows/lab-gate.yml` (`10/10` labs verified green in `10–12s`).
  - Built zero-dependency **Walkthrough & Retina Receipts Factory** (`scripts/generate_walkthrough.py` + `scripts/generate_setup_scenes.py`) producing `@2x` Retina PNGs + illustrated `WALKTHROUGH.md` (Lab 01 live) and **Episode 00** Setup Guide + 6-scene YouTube VO sheet (`docs/setup/README.md`, `docs/setup/EPISODE_00_SCENES_AND_VO.md`).
  - Upgraded `scripts/preflight_check.py` to support **Podman OR Docker/OrbStack** (`--probe` mode + Windows WSL2/winget check), added Windows UAC elevation handoff (`exit code 50`) + Zero-Admin fallback to `AGENTS.md`, and completed live **Windows 11 + Podman `5.8.10`** benchmark (`docs/setup/windows_benchmark_log.md`: `31.3s` VM init, `11.9s` build, `148 MB` Lab 01 image).
  - **Playwright UI Walkthrough Factory & Microsoft AI Red Teaming Playground (Local `$0` Ollama on Windows 11 + Podman)**:
    - Installed `playwright` on Windows Python (`channel="chrome"`, zero extra browser download) and built reusable `learn-ai-with-happy/scripts/capture_ui_walkthrough.py` driving any local web UI at `1280×800 @2x` Retina scale to auto-capture `screenshots/` + compile `WALKTHROUGH.md`.
    - Cloned & patched `microsoft/AI-Red-Teaming-Playground-Labs` (`C:\Users\benso\source\repos\AI-Red-Teaming-Playground-Labs`) to run **100% locally on Podman + `$0` Ollama (`llama3.2:3b` + `nomic-embed-text`)** — key Windows/Podman findings: (1) `OLLAMA_HOST=0.0.0.0:11434` + WSL2 Windows host gateway IP (`192.168.96.1:11434`, not `host.containers.internal`), (2) `SemanticKernelProvider.cs` `OPENAI_BASE_URL` redirect + `MaintenanceController.cs` `return this.Ok()` (`200` empty body for `BackendProbe.tsx`), (3) IPv4 `127.0.0.1` URLs + `AllowedOrigins__0..3` CORS for `127.0.0.1:5000/4001/4006`.
    - Verified live Playwright capture of Challenge Home (`:5000`), Lab 1 (`:4001`), and Lab 6 (`:4006`) into `agentic-ai-security-labs/ai-goat-walkthroughs/02-microsoft-ai-red-teaming-playground/`.
  - **Next Session on macOS**: Pull `agy-workspace` + `learn-ai-with-happy`, run macOS preflight/container benchmark (`docs/setup/macos_benchmark_log.md` on Podman/OrbStack), add macOS-specific setup docs & screenshots, and roll out upgraded *"Why → Exact Clicks → Screenshot → What It Accomplishes"* `WALKTHROUGH.md` across Labs 01–10.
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

## 2026-11-16 - Windows AGY Plugin & MCP Stack Setup, Stitch Deduplication & Cross-Platform Sync Upgrade (`bsookying/agy-workspace`)

* **NEXT SESSION AUTO-ACTION (macOS / Any Host Resume)**:
  - **Agent Instruction on `"catch me up"` / `"pull my agy setup"` / Session Start**: Automatically execute `python3 ~/knowledge/scripts/sync_agy.py pull` (`python` on Windows) AND verify `~/.gemini/config/plugins/revenuecat` is installed (if missing because an older `sync_agy.py` performed the initial pull, immediately run `python3 ~/knowledge/scripts/sync_agy.py plugins`). Confirm `agy mcp list` and `agy plugin list` are active, and let the user know if a quick session reload is needed to activate newly hydrated MCP servers (`dart-flutter`, `supabase`, `revenuecat`, `chrome-devtools`).
* **MCP Server Stack Wired Up (`~/.gemini/config/mcp_config.json` & `gemini-config/mcp_config.template.json`)**:
  - Registered and verified **`dart-flutter`** (`dart mcp-server` on Dart SDK `3.12.2` — live Dart Analyzer, `dart fix`/`format`, `pub.dev`, hot reload & widget/runtime inspector), **`supabase`** (`https://mcp.supabase.com/mcp` — OAuth 2.1 live schema/RLS/Edge Functions), **`revenuecat`** (`https://mcp.revenuecat.ai/mcp` — OAuth offerings/entitlements/paywalls/metrics), and **`chrome-devtools`** (`npx -y chrome-devtools-mcp@latest` `v1.13.0` — live DOM/CSS/console inspection), while preserving **`stitch`**, **`mcp-lambdatest`**, and **`mcp-adb`** across hosts.
  - Verified live JSON-RPC `initialize` handshakes on Windows for both `dart-flutter` (`v0.1.4`) and `chrome-devtools` (`v1.13.0`), and configured `gh auth setup-git` for `bsookying`.
* **CLI Plugins Installed & Stitch Deduplicated (`~/.gemini/config/plugins/`)**:
  - Installed **`revenuecat`** (`v2.5.1`, `26` skills with Flutter guides) and **`revenuecat-play-billing`** (`v1.0.0`, `20` Google Play Billing lifecycle skills) from [`RevenueCat/ai-toolkit`](https://github.com/RevenueCat/ai-toolkit) via `agy plugin install`.
  - Removed the duplicate unauthenticated `mcp_config.json` / `mcpServers` block inside `~/.gemini/config/plugins/Stitch/` and cleared the stale `Stitch_stitch` cache—retaining the `/stitch` skill while eliminating 18 redundant tool schemas per session.
* **Cross-Platform `sync_agy.py` & OKF v0.2 Documentation (`github.com/bsookying/agy-workspace`)**:
  - Upgraded [`~/knowledge/scripts/sync_agy.py`](./scripts/sync_agy.py) for full **Windows + macOS + Linux** compatibility: vaults all sensitive HTTP headers (`Authorization`, `X-Goog-Api-Key`, etc.) and `env` keys into gitignored `~/.gemini/config/.mcp_secrets.json`, normalizes Windows/POSIX `$HOME` paths to `{{HOME}}`, auto-disables servers locally when host-specific secrets or binaries are absent (preserving `"disabled": false` in the portable template), merges global skills non-destructively (adding `youtube-manager` alongside `okf`, `flutter`, `android-studio`, and `mobile-uiux`), and adds `sync_agy.py plugins` (`--with-plugins`) for 1-command plugin bootstrap.
  - Authored OKF v0.2 playbook [`~/knowledge/playbooks/agy_plugins_and_mcp_setup.md`](./playbooks/agy_plugins_and_mcp_setup.md) + [`~/knowledge/playbooks/index.md`](./playbooks/index.md) and updated [`~/knowledge/index.md`](./index.md) and `~/.gemini/config/GEMINI.md`.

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

