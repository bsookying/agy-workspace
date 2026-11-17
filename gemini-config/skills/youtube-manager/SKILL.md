---
name: youtube-manager
description: >-
  Manage the user's Beer-IQ (@beer-iq) YouTube channel using the local OAuth 2.0
  Python CLI toolkit. Activate whenever the user asks about their YouTube channel,
  Beer-IQ content, uploading or scheduling videos, editing video titles/descriptions/tags/thumbnails,
  managing playlists, reading or replying to comments, or checking YouTube Analytics.
---

# YouTube Channel Manager Skill (`Beer-IQ`)

## Channel & Marketing Context

- **Channel Name:** Beer-IQ (`@beer-iq`)
- **Channel ID:** `UCrTevOZsL_xuQrvEWRaHciw`
- **Product & Marketing Repo:** `C:\Users\benso\source\repos\marketing` (**Beer Judge Mobile** across iOS & Android — `https://beerjudgemobile.com`)
  - Master YouTube guide & copy deck: `C:\Users\benso\source\repos\marketing\YOUTUBE_PLAYLIST_GUIDE.md`
  - Ready-to-upload assets: `youtube/episodes/` (7 `16:9` MP4s), `youtube/shorts/` (7 `9:16` Shorts MP4s), `youtube/thumbnails/` (7 `16:9` PNGs < 2MB)
- **Strict Zero-Trademark Guardrail (CRITICAL):**
  - **NEVER** reference third-party certification trademarks (such as `BJCP`) or imply official endorsement in any video title, description, tag, playlist, channel bio, or comment.
  - Always describe structured evaluations generically (`"50-Point Pro Scoresheet"`, `"Classic Style Guidelines"`, `"Panel Consensus"`).
- **Community Promise & Brand Voice:**
  - Reviewing fellow homebrewers' beer never hits a paywall or ad; new brewers get their first few starter batches on us (`https://beerjudgemobile.com`).
  - Relevant categories: `26` (*Howto & Style* — tutorials/walkthroughs), `22` (*People & Blogs*), `27` (*Education*) or `28` (*Science & Technology* — software demos).

---

## Toolkit Environment

- **Repository:** `C:\Users\benso\source\repos\Youtube_Manager`
- **Python Executable:** `C:\Users\benso\source\repos\Youtube_Manager\.venv\Scripts\python.exe`
- **CLI Script:** `C:\Users\benso\source\repos\Youtube_Manager\yt_manager.py`
- **Zero-Quota Pre-Flight & Batch Pipeline:** `C:\Users\benso\source\repos\Youtube_Manager\preflight_pipeline.py` (state tracked in `publish_ledger.json`, visual dashboard at `preview_dashboard.html`)
- **OAuth Credentials:** `token.json` and `client_secret*.json` live in the repository directory (never print or commit secret contents).

Always run commands using the project's `.venv` Python binary:

```powershell
$py = "C:\Users\benso\source\repos\Youtube_Manager\.venv\Scripts\python.exe"
$yt = "C:\Users\benso\source\repos\Youtube_Manager\yt_manager.py"
$pf = "C:\Users\benso\source\repos\Youtube_Manager\preflight_pipeline.py"
```

### Zero-Quota Local Verification First (Mandatory Before Batch Uploads)
```powershell
& $py $pf check                                         # 0 API units: MP4/PNG binary, char limits, < >, chapters, trademarks
& $py $pf preview                                       # 0 API units: regenerates preview_dashboard.html
& $py $pf publish --items ep02,ep03 --privacy private   # 0 API units: dry-run payload & quota check (omit --execute)
& $py $pf publish --items ep02,ep03 --privacy private --execute  # Live upload + ledger update
& $py $pf sync-thumbnails --execute                     # Push pending custom thumbnails after phone verification
```

---

## CLI Reference

### Channel & Categories
```powershell
& $py $yt channel
& $py $yt update-channel --description-file .\desc.txt --keywords 'homebrewing "craft beer" "beer competition" brewing'
& $py $yt categories --region US
```

### Videos, Metadata, Thumbnails & Uploads
```powershell
# List uploaded videos (includes public, unlisted, private, and scheduled)
& $py $yt videos --limit 25 --full

# Inspect single video metadata & stats
& $py $yt video <VIDEO_ID>

# Update metadata, privacy, or scheduled publish time (preserves omitted fields)
& $py $yt update-video <VIDEO_ID> --title "New Title" --description-file .\desc.txt --tags "homebrewing,craft beer,beer judge mobile" --category-id 26 --privacy private

# Schedule a private video to publish at a future UTC timestamp
& $py $yt update-video <VIDEO_ID> --publish-at "2026-11-15T17:00:00Z"

# Upload custom thumbnail (<= 2MB JPG/PNG; requires phone-verified channel)
& $py $yt thumbnail <VIDEO_ID> "C:\path\to\thumbnail.jpg"

# Resumable video upload (defaults to --privacy private)
$env:PYTHONUNBUFFERED = "1"
& $py $yt upload "C:\path\to\video.mp4" --title "Title" --description-file .\desc.txt --tags "homebrewing,beer" --category-id 26 --privacy private --thumbnail "C:\path\to\thumb.jpg"
```

### Playlists
```powershell
& $py $yt playlists --limit 25
& $py $yt create-playlist --title "Homebrew Competitions" --description "..." --privacy public
& $py $yt playlist-items <PLAYLIST_ID>
& $py $yt playlist-add <PLAYLIST_ID> <VIDEO_ID>
& $py $yt playlist-remove <PLAYLIST_ITEM_ID>
```

### Comments
```powershell
& $py $yt comments --limit 20
& $py $yt comments --video-id <VIDEO_ID> --limit 50
& $py $yt reply-comment <TOP_LEVEL_COMMENT_ID> "Cheers! Thanks for watching!"
```

### Analytics (YouTube Analytics API v2)
```powershell
& $py $yt analytics --days 28
& $py $yt analytics --days 28 --by-day
& $py $yt analytics --days 28 --top-videos --limit 10
& $py $yt analytics --start-date 2026-10-01 --end-date 2026-11-08
```

---

## Operational & Safety Rules

1. **Default to `private` on uploads:** Always upload videos as `--privacy private` (or scheduled via `--publish-at`) unless the user explicitly instructs you to publish immediately as `public` or `unlisted`.
2. **Use `--description-file` for multi-line text:** Avoid PowerShell escaping issues on multi-line descriptions with emojis/newlines by writing a temporary UTF-8 file first and passing `--description-file`.
3. **Confirm public-facing writes:** Confirm before switching a video to `public`, posting public comment replies, or deleting playlist items unless the user already approved the exact action.
4. **OAuth Token Refresh / Re-auth:** `yt_manager.py` refreshes `token.json` automatically. If Google returns `invalid_grant` (e.g., 7-day Testing-mode refresh token expiry), run:
   ```powershell
   $env:PYTHONUNBUFFERED = "1"
   & $py $yt auth --reauth
   ```
   as a background task (`WaitMsBeforeAsync: 3000`) so the user's browser opens for 1-click re-approval, and share the printed authorization URL if needed.
5. **Extending Capabilities:** If a YouTube API endpoint isn't exposed as a subcommand yet (e.g., captions, watermarks, batch operations), add a subcommand directly to `yt_manager.py` using `get_youtube_client()` or `get_analytics_client()`.
