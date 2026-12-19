#!/usr/bin/env python3
"""Pure-Python Stdio MCP Server (`mcp-yt-studio`) for YouTube Production & Safe Staging.

Supports both channels:
  - `learnai` (`@LearnAIwithHappy`, default): UC7kfCsqqwIcAUk21EXi4j1w
  - `beeriq` (`@beer-iq`): UCrTevOZsL_xuQrvEWRaHciw (strict zero-BJCP trademark ban)

Zero third-party imports at module load time; implements MCP JSON-RPC 2.0 over
stdin/stdout, with lazy Google API imports only when `confirm_live=True`.
"""

from __future__ import annotations

import datetime as dt
import glob
import json
import os
import re
import struct
import subprocess
import sys
import uuid
from pathlib import Path
from typing import Any

HOME = Path.home()
DEFAULT_QUEUE_PATH = HOME / "knowledge" / "learn-ai-with-happy" / "episode_queue.json"
DEFAULT_AISTUDIO_CLI = HOME / "knowledge" / "scripts" / "aistudio_cli.py"

STAGES = [
    "idea",
    "research",
    "script_locked",
    "visuals_locked",
    "rendered",
    "qa_passed",
    "staged_unlisted",
    "public",
]

SCOPES = [
    "https://www.googleapis.com/auth/youtube",
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.force-ssl",
]

PERSONAL_CHANNEL_BLOCKLIST = {"UC_gtuQokSMEbLftTsFqXPFw"}

CHANNEL_PROFILES: dict[str, dict[str, Any]] = {
    "learnai": {
        "key": "learnai",
        "handle": "@LearnAIwithHappy",
        "name": "Learn AI with Happy",
        "expected_channel_id": "UC7kfCsqqwIcAUk21EXi4j1w",
        "default_category": "28",
        "default_privacy": "unlisted",
        "forbidden_trademarks": [],
        "client_secret_glob": str(HOME / ".gemini" / "youtube_client_secret.json"),
        "token_path": str(HOME / ".gemini" / "youtube_token.json"),
    },
    "beeriq": {
        "key": "beeriq",
        "handle": "@beer-iq",
        "name": "Beer-IQ",
        "expected_channel_id": "UCrTevOZsL_xuQrvEWRaHciw",
        "default_category": "26",
        "default_privacy": "unlisted",
        "forbidden_trademarks": ["BJCP"],
        "client_secret_glob": str(HOME / "source" / "repos" / "Youtube_Manager" / "client_secret*.json"),
        "token_path": str(HOME / "source" / "repos" / "Youtube_Manager" / "token.json"),
    },
}

OPSEC_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("personal_github_handle", re.compile(r"\bbsookying\b", re.IGNORECASE)),
    ("personal_email", re.compile(r"bensookying@", re.IGNORECASE)),
    ("windows_user_path", re.compile(r"C:\\Users\\benso\b", re.IGNORECASE)),
    ("mac_user_path", re.compile(r"/Users/happylife\b", re.IGNORECASE)),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_-]{20,}\b")),
    ("github_pat", re.compile(r"\bghp_[0-9A-Za-z]{20,}\b")),
    ("openai_or_sk_key", re.compile(r"\bsk-[A-Za-z0-9]{16,}\b")),
    ("bearer_token", re.compile(r"\bBearer\s+[A-Za-z0-9._-]{16,}")),
]

PUBLIC_SERIES_NUMBER_RE = re.compile(r"\b(part\s*\d+|ep\s*0?\d+)\b", re.IGNORECASE)
YAML_RAW_RE = re.compile(r"\bYAML\b")
TILDE_HOME_RE = re.compile(r"~/")
EMDASH_AI_RE = re.compile(r"—\s*AI\b")
SPOKEN_V_VERSUS_RE = re.compile(r"\bv\s+(?:zero|one|two|three|four|five)\b", re.IGNORECASE)
ELEVEN_SSML_TAG_RE = re.compile(r"<\s*(?:break|phoneme|lexeme)\b", re.IGNORECASE)
ELEVEN_BAD_AUDIO_TAG_RE = re.compile(
    r"\[\s*(?:standing|grinning|pacing|music|smiling|nodding|pointing|walking)\s*\]",
    re.IGNORECASE,
)


def _resolve_channel(channel: str | None) -> dict[str, Any]:
    key = (channel or "learnai").strip().lower()
    aliases = {
        "learnai": "learnai",
        "@learnaiwithhappy": "learnai",
        "learnaiwithhappy": "learnai",
        "beeriq": "beeriq",
        "@beer-iq": "beeriq",
        "beer-iq": "beeriq",
    }
    norm = aliases.get(key)
    if not norm:
        raise ValueError(f"Unknown channel profile '{channel}'. Use 'learnai' or 'beeriq'.")
    return CHANNEL_PROFILES[norm]


def _queue_file(queue_path: str | None = None) -> Path:
    if queue_path:
        return Path(queue_path)
    env_override = os.environ.get("YT_STUDIO_QUEUE_PATH")
    if env_override:
        return Path(env_override)
    return DEFAULT_QUEUE_PATH


def _load_queue(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict):
        return list(raw.get("episodes", []))
    if isinstance(raw, list):
        return raw
    return []


def _save_queue(path: Path, items: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "episodes": items,
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _parse_png_dimensions(path: Path) -> tuple[int, int] | None:
    """Read PNG width/height directly from the 24-byte IHDR header using stdlib only."""
    try:
        with path.open("rb") as fh:
            header = fh.read(24)
        if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
            return None
        width, height = struct.unpack(">II", header[16:24])
        return width, height
    except OSError:
        return None


def tool_series_queue(
    action: str,
    item_id: str = "",
    channel: str = "learnai",
    series: str = "",
    title: str = "",
    stage: str = "idea",
    target_duration_min: float | None = None,
    hook_notes: str = "",
    repo_path: str = "",
    video_id: str = "",
    notes: str = "",
    queue_path: str = "",
) -> dict[str, Any]:
    """Manage the local multi-channel episode & series queue."""
    path = _queue_file(queue_path or None)
    items = _load_queue(path)
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")

    if action == "list":
        filtered = items
        if channel and channel != "all":
            prof = _resolve_channel(channel)
            filtered = [it for it in items if it.get("channel") == prof["key"]]
        return {"queue_path": str(path), "count": len(filtered), "episodes": filtered}

    if action == "add":
        prof = _resolve_channel(channel)
        if not title.strip():
            raise ValueError("'title' is required when action='add'.")
        if stage not in STAGES:
            raise ValueError(f"Invalid stage '{stage}'. Must be one of: {', '.join(STAGES)}")
        new_id = item_id.strip() or f"ep-{uuid.uuid4().hex[:8]}"
        entry: dict[str, Any] = {
            "id": new_id,
            "channel": prof["key"],
            "channel_handle": prof["handle"],
            "series": series,
            "title": title.strip(),
            "stage": stage,
            "target_duration_min": target_duration_min if target_duration_min is not None else 10.0,
            "hook_notes": hook_notes,
            "repo_path": repo_path,
            "video_id": video_id,
            "notes": notes,
            "updated_at": now,
        }
        items.append(entry)
        _save_queue(path, items)
        return {"status": "added", "queue_path": str(path), "episode": entry}

    if action == "update":
        if not item_id.strip():
            raise ValueError("'item_id' is required when action='update'.")
        target = next((it for it in items if it.get("id") == item_id), None)
        if not target:
            raise ValueError(f"Episode ID '{item_id}' not found in queue.")
        if stage and stage not in STAGES:
            raise ValueError(f"Invalid stage '{stage}'. Must be one of: {', '.join(STAGES)}")
        if series:
            target["series"] = series
        if title:
            target["title"] = title.strip()
        if stage:
            target["stage"] = stage
        if target_duration_min is not None:
            target["target_duration_min"] = target_duration_min
        if hook_notes:
            target["hook_notes"] = hook_notes
        if repo_path:
            target["repo_path"] = repo_path
        if video_id:
            target["video_id"] = video_id
        if notes:
            target["notes"] = notes
        target["updated_at"] = now
        _save_queue(path, items)
        return {"status": "updated", "queue_path": str(path), "episode": target}

    if action == "delete":
        if not item_id.strip():
            raise ValueError("'item_id' is required when action='delete'.")
        new_items = [it for it in items if it.get("id") != item_id]
        if len(new_items) == len(items):
            raise ValueError(f"Episode ID '{item_id}' not found in queue.")
        _save_queue(path, new_items)
        return {"status": "deleted", "queue_path": str(path), "deleted_id": item_id}

    raise ValueError(f"Unsupported queue action '{action}'.")


def _scan_opsec(text: str, field_name: str, errors: list[str]) -> None:
    if not text:
        return
    for label, rx in OPSEC_PATTERNS:
        if rx.search(text):
            errors.append(f"OPSEC leak detected in {field_name}: matched '{label}'.")


def tool_episode_preflight(
    channel: str = "learnai",
    title: str = "",
    description: str = "",
    tags: list[str] | None = None,
    script_text: str = "",
    eleven_v4_text: str = "",
    script_path: str = "",
    render_script_path: str = "",
    thumbnail_path: str = "",
    video_path: str = "",
    duration_seconds: float | None = None,
    is_short: bool = False,
) -> dict[str, Any]:
    """Run zero-quota pre-flight validation on packaging, OPSEC, TTS, motion, and assets."""
    prof = _resolve_channel(channel)
    errors: list[str] = []
    warnings: list[str] = []
    details: dict[str, Any] = {"expected_channel_id": prof["expected_channel_id"], "handle": prof["handle"]}

    # 1. Title checks
    clean_title = title.strip()
    if not clean_title:
        errors.append("Title is empty.")
    else:
        if len(clean_title) > 60:
            warnings.append(f"Title length is {len(clean_title)} chars (recommend <= 60 chars to avoid truncation).")
        if PUBLIC_SERIES_NUMBER_RE.search(clean_title):
            warnings.append(
                "Title contains series numbering (e.g. 'Part 1' / 'EP01'); keep numbering in playlists/descriptions only."
            )

    # 2. Description sanitization (`->` -> `→`, raw `<`/`>` check)
    sanitized_description = description.replace("->", "→")
    if sanitized_description != description:
        warnings.append("Auto-sanitized ASCII '->' arrows to Unicode '→' in description.")
    if "<" in sanitized_description or ">" in sanitized_description:
        errors.append("Description contains raw '<' or '>' characters, which YouTube Data API rejects (400 invalidDescription).")

    # 3. Load script_path if supplied
    combined_script = script_text
    if script_path:
        sp = Path(script_path)
        if not sp.is_file():
            errors.append(f"script_path does not exist: {sp}")
        else:
            combined_script = (combined_script + "\n" + sp.read_text(encoding="utf-8", errors="replace")).strip()

    # 4. Forbidden trademark guard (e.g. BJCP on @beer-iq)
    tag_list = tags or []
    tags_joined = ", ".join(tag_list)
    for tm in prof["forbidden_trademarks"]:
        tm_re = re.compile(rf"\b{re.escape(tm)}\b", re.IGNORECASE)
        for fname, val in (
            ("title", clean_title),
            ("description", sanitized_description),
            ("tags", tags_joined),
            ("script", combined_script),
            ("eleven_v4_text", eleven_v4_text),
        ):
            if val and tm_re.search(val):
                errors.append(f"Forbidden third-party trademark '{tm}' found in {fname} for {prof['handle']}.")

    # 5. OPSEC / PII leak scan
    for fname, val in (
        ("title", clean_title),
        ("description", sanitized_description),
        ("tags", tags_joined),
        ("script", combined_script),
        ("eleven_v4_text", eleven_v4_text),
    ):
        _scan_opsec(val, fname, errors)

    # 5b. ElevenLabs eleven_v4 tag validation
    if eleven_v4_text:
        if ELEVEN_SSML_TAG_RE.search(eleven_v4_text):
            errors.append(
                "eleven_v4_text contains unsupported SSML <break>/<phoneme>/<lexeme> tag; "
                "use [short pause], ellipses (...), or \"/IPA/\" slashes."
            )
        if ELEVEN_BAD_AUDIO_TAG_RE.search(eleven_v4_text):
            errors.append(
                "eleven_v4_text contains non-auditory stage tag(s) (e.g. [standing], [music]); "
                "use vocal delivery directions only."
            )

    # 6. YPP duration target check (>= 8:30 / 510s for long-form)
    if duration_seconds is not None:
        details["duration_seconds"] = duration_seconds
        if not is_short and duration_seconds < 510:
            warnings.append(
                f"Duration is {duration_seconds:.0f}s (< 510s / 8:30 YPP mid-roll sweet spot). Consider expanding demos or marking is_short=True."
            )

    # 7. TTS phonetic trap checks
    if combined_script:
        if YAML_RAW_RE.search(combined_script):
            warnings.append("Script contains 'YAML' — use phonetic 'Yammel' for TTS audio (keep 'YAML' on screen).")
        if TILDE_HOME_RE.search(combined_script):
            warnings.append("Script contains '~/' — replace with plain English (e.g. 'your home folder') for narration.")
        if EMDASH_AI_RE.search(combined_script):
            warnings.append("Script has an em-dash before 'AI' ('— AI'), which causes Chirp TTS stutters.")
        if SPOKEN_V_VERSUS_RE.search(combined_script):
            warnings.append("Script contains standalone 'v' before a number word (e.g. 'v zero'), which Chirp TTS reads as 'versus' — use 'version' or 'vee'.")

    # 8. Motion / zero-zoompan check on render_script_path
    if render_script_path:
        rp = Path(render_script_path)
        if not rp.is_file():
            errors.append(f"render_script_path does not exist: {rp}")
        else:
            code = rp.read_text(encoding="utf-8", errors="replace")
            if "zoompan" in code.lower():
                warnings.append(
                    f"Render script '{rp.name}' references FFmpeg 'zoompan' (causes staircase jitter; prefer Pillow AFFINE or Chromium CSS-SVG transforms)."
                )

    # 9. Thumbnail checks (< 2 MB, PNG/JPG, 16:9 recommended)
    if thumbnail_path:
        tp = Path(thumbnail_path)
        if not tp.is_file():
            errors.append(f"thumbnail_path not found: {tp}")
        else:
            ext = tp.suffix.lower()
            size_bytes = tp.stat().st_size
            thumb_info: dict[str, Any] = {"path": str(tp), "size_bytes": size_bytes, "size_mb": round(size_bytes / (1024 * 1024), 3)}
            if ext not in {".png", ".jpg", ".jpeg"}:
                errors.append(f"Thumbnail '{tp.name}' must be .png or .jpg (got '{ext}').")
            if size_bytes > 2 * 1024 * 1024:
                errors.append(f"Thumbnail '{tp.name}' exceeds YouTube 2 MB limit ({thumb_info['size_mb']} MB).")
            if ext == ".png":
                dims = _parse_png_dimensions(tp)
                if dims:
                    w, h = dims
                    thumb_info["width"] = w
                    thumb_info["height"] = h
                    if w < 1280 or h < 720:
                        warnings.append(f"Thumbnail resolution {w}x{h} is below recommended 1280x720.")
                    ratio = w / h if h else 0
                    if not is_short and abs(ratio - (16 / 9)) > 0.05:
                        warnings.append(f"Thumbnail aspect ratio {w}x{h} is not 16:9.")
            details["thumbnail"] = thumb_info

    # 10. Video file check
    if video_path:
        vp = Path(video_path)
        if not vp.is_file():
            errors.append(f"video_path not found: {vp}")
        else:
            vsize = vp.stat().st_size
            details["video"] = {"path": str(vp), "size_bytes": vsize, "size_mb": round(vsize / (1024 * 1024), 2)}
            if vsize <= 0:
                errors.append(f"Video file '{vp.name}' is 0 bytes.")

    return {
        "ok": len(errors) == 0,
        "channel": prof["key"],
        "errors": errors,
        "warnings": warnings,
        "sanitized_description": sanitized_description,
        "details": details,
    }


def tool_render_status(episode_dir: str) -> dict[str, Any]:
    """Inspect an episode directory for scene audio, master MP4s, thumbnails, and scripts."""
    root = Path(episode_dir)
    if not root.is_dir():
        raise FileNotFoundError(f"episode_dir does not exist: {root}")

    audio_files: list[dict[str, Any]] = []
    mp4_files: list[dict[str, Any]] = []
    thumb_files: list[dict[str, Any]] = []
    doc_files: list[str] = []

    for p in root.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        ext = p.suffix.lower()
        rel = str(p.relative_to(root))
        if ext in {".wav", ".mp3", ".m4a"}:
            audio_files.append({"path": rel, "size_kb": round(p.stat().st_size / 1024, 1)})
        elif ext == ".mp4":
            mp4_files.append({
                "path": rel,
                "size_mb": round(p.stat().st_size / (1024 * 1024), 2),
                "mtime": p.stat().st_mtime,
            })
        elif ext in {".png", ".jpg", ".jpeg"} and ("thumb" in p.stem.lower() or "cover" in p.stem.lower() or "thumb" in rel.lower()):
            entry: dict[str, Any] = {"path": rel, "size_mb": round(p.stat().st_size / (1024 * 1024), 3)}
            if ext == ".png":
                dims = _parse_png_dimensions(p)
                if dims:
                    entry["width"], entry["height"] = dims
            thumb_files.append(entry)
        elif ext in {".json", ".md", ".py"}:
            doc_files.append(rel)

    mp4_files.sort(key=lambda x: x["mtime"], reverse=True)
    for m in mp4_files:
        m.pop("mtime", None)

    return {
        "episode_dir": str(root),
        "audio_count": len(audio_files),
        "audio_files": sorted(audio_files, key=lambda x: x["path"])[:30],
        "mp4_count": len(mp4_files),
        "mp4_files": mp4_files[:15],
        "thumbnail_count": len(thumb_files),
        "thumbnails": sorted(thumb_files, key=lambda x: x["path"])[:15],
        "scripts_and_manifests": sorted(doc_files)[:30],
    }


def _find_aistudio_cli(explicit_path: str = "") -> Path:
    if explicit_path:
        p = Path(explicit_path)
        if p.is_file():
            return p
        raise FileNotFoundError(f"aistudio_cli.py not found at {p}")
    if DEFAULT_AISTUDIO_CLI.is_file():
        return DEFAULT_AISTUDIO_CLI
    raise FileNotFoundError(f"aistudio_cli.py not found at {DEFAULT_AISTUDIO_CLI}")


def tool_multimodal_qa(
    video_path: str,
    mode: str = "chapters",
    prompt: str = "",
    dry_run: bool = True,
    aistudio_cli_path: str = "",
) -> dict[str, Any]:
    """Validate multimodal QA prerequisites or run aistudio_cli.py on a rendered MP4."""
    vp = Path(video_path)
    if not vp.is_file():
        raise FileNotFoundError(f"video_path not found: {vp}")
    cli = _find_aistudio_cli(aistudio_cli_path)

    py_exe = sys.executable
    if mode == "chapters":
        cmd = [py_exe, str(cli), "chapters", "--file", str(vp)]
    elif mode == "ask":
        q = prompt.strip() or (
            "Review this video for visual clipping, unreadable text, awkward dead air, audio balance issues, and pacing."
        )
        cmd = [py_exe, str(cli), "ask", "--file", str(vp), "--prompt", q]
    else:
        raise ValueError("mode must be 'chapters' or 'ask'")

    if dry_run:
        return {
            "status": "dry_run",
            "video_path": str(vp),
            "size_mb": round(vp.stat().st_size / (1024 * 1024), 2),
            "command": cmd,
            "note": "Pass dry_run=False to invoke Gemini Files API multimodal analysis.",
        }

    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    if res.returncode != 0:
        raise RuntimeError(f"aistudio_cli failed ({res.returncode}): {res.stderr.strip() or res.stdout.strip()}")
    return {
        "status": "completed",
        "video_path": str(vp),
        "output": res.stdout.strip(),
    }


def _find_client_secret(prof: dict[str, Any]) -> Path:
    matches = sorted(glob.glob(prof["client_secret_glob"]))
    if not matches:
        raise FileNotFoundError(f"Missing client secret matching: {prof['client_secret_glob']}")
    return Path(matches[0])


def _get_youtube_service(prof: dict[str, Any]):
    """Lazy-import Google OAuth/API client only when confirm_live=True."""
    os.environ.setdefault("OAUTHLIB_RELAX_TOKEN_SCOPE", "1")
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    token_path = Path(prof["token_path"])
    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except RefreshError:
                creds = None
        if not creds or not creds.valid:
            secret_path = _find_client_secret(prof)
            flow = InstalledAppFlow.from_client_secrets_file(str(secret_path), SCOPES)
            creds = flow.run_local_server(port=0, prompt="consent")
        token_path.parent.mkdir(parents=True, exist_ok=True)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def _verify_target_channel(yt: Any, prof: dict[str, Any]) -> dict[str, str]:
    """Hard Brand Channel lock: abort before any write if OAuth token hits the wrong channel."""
    res = yt.channels().list(part="snippet", mine=True).execute()
    items = res.get("items") or []
    if not items:
        raise RuntimeError("Authenticated OAuth token returned zero YouTube channels.")
    ch = items[0]
    actual_id = ch.get("id", "")
    actual_title = ch.get("snippet", {}).get("title", "")
    if actual_id in PERSONAL_CHANNEL_BLOCKLIST or actual_id != prof["expected_channel_id"]:
        raise RuntimeError(
            f"CHANNEL LOCK ABORT: Expected {prof['handle']} ({prof['expected_channel_id']}), "
            f"but OAuth token points to '{actual_title}' ({actual_id}). Refusing live mutation."
        )
    return {"id": actual_id, "title": actual_title}


def tool_safe_upload(
    video_path: str,
    title: str,
    description: str = "",
    channel: str = "learnai",
    privacy: str = "unlisted",
    category: str = "",
    tags: list[str] | None = None,
    thumbnail_path: str = "",
    duration_seconds: float | None = None,
    is_short: bool = False,
    confirm_live: bool = False,
) -> dict[str, Any]:
    """Preflight and upload a video (`confirm_live=False` dry-run & `unlisted` by default)."""
    prof = _resolve_channel(channel)
    privacy_norm = (privacy or "unlisted").strip().lower()
    if privacy_norm not in {"private", "unlisted", "public"}:
        raise ValueError("privacy must be 'private', 'unlisted', or 'public'.")

    preflight = tool_episode_preflight(
        channel=prof["key"],
        title=title,
        description=description,
        tags=tags,
        thumbnail_path=thumbnail_path,
        video_path=video_path,
        duration_seconds=duration_seconds,
        is_short=is_short,
    )
    if not preflight["ok"]:
        return {
            "status": "blocked_by_preflight",
            "confirm_live": False,
            "preflight": preflight,
        }

    cat_id = category.strip() or prof["default_category"]
    body = {
        "snippet": {
            "title": title.strip(),
            "description": preflight["sanitized_description"],
            "categoryId": cat_id,
            **({"tags": tags} if tags else {}),
        },
        "status": {
            "privacyStatus": privacy_norm,
            "selfDeclaredMadeForKids": False,
        },
    }

    if not confirm_live:
        return {
            "status": "dry_run",
            "confirm_live": False,
            "target_channel": {"handle": prof["handle"], "expected_channel_id": prof["expected_channel_id"]},
            "payload": body,
            "thumbnail_path": thumbnail_path or None,
            "preflight": preflight,
            "note": "Dry-run passed. Show exact title, description, tags, and privacy to user and obtain explicit approval before passing confirm_live=True.",
        }

    from googleapiclient.http import MediaFileUpload

    yt = _get_youtube_service(prof)
    verified = _verify_target_channel(yt, prof)

    media = MediaFileUpload(str(Path(video_path)), chunksize=-1, resumable=True)
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        _, response = req.next_chunk()

    vid = response["id"]
    thumb_result = None
    if thumbnail_path:
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(Path(thumbnail_path)))).execute()
        thumb_result = "uploaded"

    return {
        "status": "uploaded",
        "channel": verified,
        "video_id": vid,
        "url": f"https://youtu.be/{vid}",
        "studio_url": f"https://studio.youtube.com/video/{vid}/edit",
        "privacy": response.get("status", {}).get("privacyStatus", privacy_norm),
        "thumbnail": thumb_result,
    }


def tool_safe_metadata(
    video_id: str,
    title: str,
    description: str = "",
    channel: str = "learnai",
    category: str = "",
    tags: list[str] | None = None,
    thumbnail_path: str = "",
    confirm_live: bool = False,
) -> dict[str, Any]:
    """Preflight and update video metadata / thumbnail (`confirm_live=False` dry-run by default)."""
    if not video_id.strip():
        raise ValueError("'video_id' is required.")
    prof = _resolve_channel(channel)
    preflight = tool_episode_preflight(
        channel=prof["key"],
        title=title,
        description=description,
        tags=tags,
        thumbnail_path=thumbnail_path,
    )
    if not preflight["ok"]:
        return {
            "status": "blocked_by_preflight",
            "confirm_live": False,
            "preflight": preflight,
        }

    cat_id = category.strip() or prof["default_category"]
    body = {
        "id": video_id.strip(),
        "snippet": {
            "title": title.strip(),
            "description": preflight["sanitized_description"],
            "categoryId": cat_id,
            **({"tags": tags} if tags else {}),
        },
    }

    if not confirm_live:
        return {
            "status": "dry_run",
            "confirm_live": False,
            "target_channel": {"handle": prof["handle"], "expected_channel_id": prof["expected_channel_id"]},
            "payload": body,
            "thumbnail_path": thumbnail_path or None,
            "preflight": preflight,
            "note": "Dry-run passed. Obtain explicit user approval before passing confirm_live=True.",
        }

    from googleapiclient.http import MediaFileUpload

    yt = _get_youtube_service(prof)
    verified = _verify_target_channel(yt, prof)
    updated = yt.videos().update(part="snippet", body=body).execute()
    thumb_result = None
    if thumbnail_path:
        yt.thumbnails().set(videoId=video_id.strip(), media_body=MediaFileUpload(str(Path(thumbnail_path)))).execute()
        thumb_result = "uploaded"

    return {
        "status": "updated",
        "channel": verified,
        "video_id": updated.get("id", video_id),
        "title": updated.get("snippet", {}).get("title", title),
        "thumbnail": thumb_result,
    }


TOOLS: list[dict[str, Any]] = [
    {
        "name": "yt_series_queue",
        "description": "Manage the local episode and series pipeline queue (list, add, update, delete) for @LearnAIwithHappy and @beer-iq.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["list", "add", "update", "delete"]},
                "item_id": {"type": "string"},
                "channel": {"type": "string", "default": "learnai", "description": "'learnai' (@LearnAIwithHappy), 'beeriq' (@beer-iq), or 'all' (for list)"},
                "series": {"type": "string"},
                "title": {"type": "string"},
                "stage": {"type": "string", "enum": STAGES, "default": "idea"},
                "target_duration_min": {"type": "number"},
                "hook_notes": {"type": "string"},
                "repo_path": {"type": "string"},
                "video_id": {"type": "string"},
                "notes": {"type": "string"},
                "queue_path": {"type": "string"},
            },
            "required": ["action"],
        },
    },
    {
        "name": "yt_episode_preflight",
        "description": "Zero-quota pre-flight validator checking title, description (<> and ->), brand trademarks (BJCP), OPSEC leaks, YPP 8:30 target, TTS traps, zero-zoompan rule, and PNG/MP4 asset limits.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "channel": {"type": "string", "default": "learnai"},
                "title": {"type": "string"},
                "description": {"type": "string"},
                "tags": {"type": "array", "items": {"type": "string"}},
                "script_text": {"type": "string"},
                "eleven_v4_text": {"type": "string"},
                "script_path": {"type": "string"},
                "render_script_path": {"type": "string"},
                "thumbnail_path": {"type": "string"},
                "video_path": {"type": "string"},
                "duration_seconds": {"type": "number"},
                "is_short": {"type": "boolean", "default": False},
            },
            "required": ["title"],
        },
    },
    {
        "name": "yt_render_status",
        "description": "Inspect an episode workspace directory for scene audio files, rendered MP4 masters, thumbnails, and manifest/script files.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "episode_dir": {"type": "string"},
            },
            "required": ["episode_dir"],
        },
    },
    {
        "name": "yt_multimodal_qa",
        "description": "Prepare or run Google AI Studio (aistudio_cli.py) multimodal watch-through QA and chapter generation on a rendered MP4. Defaults to dry_run=True.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "video_path": {"type": "string"},
                "mode": {"type": "string", "enum": ["chapters", "ask"], "default": "chapters"},
                "prompt": {"type": "string"},
                "dry_run": {"type": "boolean", "default": True},
                "aistudio_cli_path": {"type": "string"},
            },
            "required": ["video_path"],
        },
    },
    {
        "name": "yt_safe_upload",
        "description": "Preflight and stage a YouTube video upload with hard Brand Channel lock and unlisted-first default. Always runs dry-run unless confirm_live=True after explicit user approval.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "video_path": {"type": "string"},
                "title": {"type": "string"},
                "description": {"type": "string"},
                "channel": {"type": "string", "default": "learnai"},
                "privacy": {"type": "string", "enum": ["private", "unlisted", "public"], "default": "unlisted"},
                "category": {"type": "string"},
                "tags": {"type": "array", "items": {"type": "string"}},
                "thumbnail_path": {"type": "string"},
                "duration_seconds": {"type": "number"},
                "is_short": {"type": "boolean", "default": False},
                "confirm_live": {"type": "boolean", "default": False},
            },
            "required": ["video_path", "title"],
        },
    },
    {
        "name": "yt_safe_metadata",
        "description": "Preflight and update an existing YouTube video's title, description, tags, or thumbnail with hard Brand Channel lock. Defaults to dry-run unless confirm_live=True.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "video_id": {"type": "string"},
                "title": {"type": "string"},
                "description": {"type": "string"},
                "channel": {"type": "string", "default": "learnai"},
                "category": {"type": "string"},
                "tags": {"type": "array", "items": {"type": "string"}},
                "thumbnail_path": {"type": "string"},
                "confirm_live": {"type": "boolean", "default": False},
            },
            "required": ["video_id", "title"],
        },
    },
]


def _dispatch_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "yt_series_queue":
        return tool_series_queue(**args)
    if name == "yt_episode_preflight":
        return tool_episode_preflight(**args)
    if name == "yt_render_status":
        return tool_render_status(**args)
    if name == "yt_multimodal_qa":
        return tool_multimodal_qa(**args)
    if name == "yt_safe_upload":
        return tool_safe_upload(**args)
    if name == "yt_safe_metadata":
        return tool_safe_metadata(**args)
    raise ValueError(f"Unknown tool: {name}")


def _send(msg: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue

        method = req.get("method", "")
        msg_id = req.get("id")
        params = req.get("params") or {}

        # Notifications have no id and expect no response
        if msg_id is None:
            continue

        if method == "initialize":
            client_ver = params.get("protocolVersion") or "2024-11-05"
            _send(
                {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "protocolVersion": client_ver,
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "mcp-yt-studio", "version": "1.0.0"},
                    },
                }
            )
        elif method == "ping":
            _send({"jsonrpc": "2.0", "id": msg_id, "result": {}})
        elif method == "tools/list":
            _send({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments") or {}
            try:
                res = _dispatch_tool(tname, targs)
                _send(
                    {
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "result": {
                            "content": [{"type": "text", "text": json.dumps(res, indent=2, ensure_ascii=False)}],
                            "isError": False,
                        },
                    }
                )
            except Exception as exc:
                _send(
                    {
                        "jsonrpc": "2.0",
                        "id": msg_id,
                        "result": {
                            "content": [{"type": "text", "text": f"Error: {exc}"}],
                            "isError": True,
                        },
                    }
                )
        else:
            _send(
                {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "error": {"code": -32601, "message": f"Method not found: {method}"},
                }
            )


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "--auth":
        ch_key = sys.argv[2] if len(sys.argv) >= 3 else "learnai"
        prof = _resolve_channel(ch_key)
        tp = Path(prof["token_path"])
        if tp.exists():
            tp.unlink()
        yt = _get_youtube_service(prof)
        verified = _verify_target_channel(yt, prof)
        print(f"[OK] Authenticated {prof['handle']} -> {verified['title']} ({verified['id']})")
        raise SystemExit(0)
    main()
