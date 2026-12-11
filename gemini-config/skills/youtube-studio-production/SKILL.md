---
name: youtube-studio-production
description: >-
  Production guardrails and engineering patterns for @learnaiwithhappy YouTube
  episodes (produce_track1.py, visual_engine.py, Studio Viewer, and automated
  Playwright + Studio Chrome CDP screen capture). Activate when building
  storyboards, rendering multi-shot videos, or capturing live browser UI clips.
---

# YouTube Studio Production & Automated Capture Patterns

## 1. Script-First & Step-by-Step Visual Lock Gate
- Never capture browser clips or render multi-shot drafts on top of an unapproved script.
- Review narration **one section at a time** (Hook -> Step 1 -> Step 2 -> ... -> Wrap-Up), then review the matching shot list **one section at a time** before generating plates or running captures.
- For YouTube Partner Program (YPP) monetization, target **`>= 8:30`** (ideally `10–15 min` for hands-on builder tutorials) with real UI interactions, visual cuts every `5–8s`, and zero static bullet-card walls.

## 2. Zero-Shake Ken Burns Motion (No FFmpeg `zoompan`)
- **Never use FFmpeg `zoompan`** for slow Ken Burns zooms/pans on screenshots or plates—its integer `x/y` truncation causes visible staircase/shaky-camera jitter.
- **Always use sub-pixel floating-point Pillow `AFFINE`** (`Image.Transform.AFFINE`, `BILINEAR`, blended cosine ease) piped directly to `ffmpeg -f rawvideo -pix_fmt rgb24` (`scripts/visual_engine.py`).

## 3. Post-Capture Pixel-Exact Highlight Calibration & OPSEC Audit
- **Never guess `highlight: [x_norm, y_norm, w_norm, h_norm]` coordinates** before the real `1920x1080` screenshots exist on disk.
- Capture real PNGs first, visually inspect every captured PNG via `read_file` to (a) confirm zero PII/employer/API-key leaks and (b) measure exact pixel coordinates for any spotlight highlight boxes.

## 4. Excalidraw Visual Concept Graphics (Obsidian MCP)
- For hand-drawn concept illustrations, architecture diagrams, and whiteboard-style storyboards, generate `.excalidraw.md` two-sided notes directly into the user's Obsidian vault via the `obsidian` MCP server (or `ExcalidrawAutomate` scripts), let the user tweak visually in Obsidian, and export crisp `16:9` PNGs into `media/` for `visual_engine.py`.

## 5. Resilient Playwright + Real Studio Chrome CDP Capture
- Launch genuine Chrome (`chrome.exe`) with `--remote-debugging-port=9222` and an isolated studio profile (`~/.gemini/chrome_studio_profile`) so Google never bot-blocks sign-in and personal tabs stay isolated.
- **Always open a fresh foreground tab** (`page = context.new_page(); page.bring_to_front()`) instead of reusing `context.pages[0]` (which may be a background/detached tab).
- Enforce strict timeouts (`15000ms` default, `20000ms` navigation, `3000ms` `networkidle`), pass `animations="allow"` to `page.screenshot()`, and keep an instant CDP `Page.captureScreenshot` fallback for continuously animating SPAs (Gemini, AI Studio).
- Inject automatic CSS privacy-blur (`filter: blur(8px)`) before every screenshot and screencast clip to mask Google avatars, emails, chat-history sidebars, personal Gems, and API key values.
