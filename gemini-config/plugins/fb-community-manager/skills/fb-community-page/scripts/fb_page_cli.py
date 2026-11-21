#!/usr/bin/env python3
"""
Beer Judge Mobile — Facebook Community Page Manager CLI & Core Engine
Zero external dependencies (Python 3 stdlib only).

Capabilities:
  1. Credential management & token exchange (~/.gemini/config/.fb_page_secrets.json, chmod 600)
  2. Local Weekly Content Queue (/Users/happylife/marketing/campaigns/community-page/post_queue.json)
  3. Meta Graph API v21.0 publishing & scheduling (text/link, 4:5 PNG/JPG photo, MP4 video)
  4. Recent posts + per-post engagement & Page insights
  5. Unanswered comment triage & founder-voice comment replies/likes
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

SECRETS_PATH = Path.home() / ".gemini" / "config" / ".fb_page_secrets.json"
DEFAULT_QUEUE_PATH = Path("/Users/happylife/marketing/campaigns/community-page/post_queue.json")
DEFAULT_GRAPH_VERSION = "v21.0"

QUEUE_CATEGORIES = [
    "poll_question",
    "troubleshooting_tip",
    "homebrew_share_prompt",
    "feature_drop",
    "group_adaptation",
]


def load_secrets() -> dict:
    data: dict = {}
    try:
        if SECRETS_PATH.exists():
            data = json.loads(SECRETS_PATH.read_text(encoding="utf-8"))
    except Exception:
        data = {}
    env_tok = os.environ.get("FB_PAGE_ACCESS_TOKEN", "").strip()
    env_pid = os.environ.get("FB_PAGE_ID", "").strip()
    if env_tok:
        data["page_access_token"] = env_tok
    if env_pid:
        data["page_id"] = env_pid
    data.setdefault("graph_version", DEFAULT_GRAPH_VERSION)
    return data


def save_secrets(data: dict) -> None:
    SECRETS_PATH.parent.mkdir(parents=True, exist_ok=True)
    SECRETS_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    try:
        os.chmod(SECRETS_PATH, 0o600)
    except OSError:
        pass


def _require_creds() -> tuple[str, str, str]:
    sec = load_secrets()
    pid = str(sec.get("page_id") or "").strip()
    tok = str(sec.get("page_access_token") or "").strip()
    ver = str(sec.get("graph_version") or DEFAULT_GRAPH_VERSION).strip()
    if not pid or not tok:
        raise RuntimeError(
            f"Missing Facebook Page credentials in {SECRETS_PATH}. "
            "See references/meta_graph_setup.md or run `fb_page_cli.py auth-save --page-id <ID> --token <TOKEN>`."
        )
    return pid, tok, ver


def _parse_schedule_epoch(scheduled_at: str | None) -> int | None:
    if not scheduled_at or not scheduled_at.strip():
        return None
    raw = scheduled_at.strip().replace("Z", "+00:00")
    parsed = dt.datetime.fromisoformat(raw)
    if parsed.tzinfo is None:
        parsed = parsed.astimezone()
    now = dt.datetime.now(dt.timezone.utc)
    delta_sec = (parsed.astimezone(dt.timezone.utc) - now).total_seconds()
    if delta_sec < 600:
        raise ValueError("Meta Graph API requires scheduled_at to be at least 10 minutes in the future.")
    if delta_sec > 30 * 86400:
        raise ValueError("Meta Graph API requires scheduled_at to be within 30 days from now.")
    return int(parsed.timestamp())


def graph_request(
    method: str,
    endpoint: str,
    params: dict | None = None,
    graph_version: str = DEFAULT_GRAPH_VERSION,
    host: str = "graph.facebook.com",
) -> dict:
    params = dict(params or {})
    url = f"https://{host}/{graph_version}/{endpoint.lstrip('/')}"
    if method.upper() == "GET":
        if params:
            url += "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, method="GET")
    else:
        body = urllib.parse.urlencode(params).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method=method.upper(),
        )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Meta Graph API HTTP {e.code}: {err_body}") from e


def graph_multipart_upload(
    endpoint: str,
    fields: dict[str, str],
    file_field: str,
    file_path: str,
    graph_version: str = DEFAULT_GRAPH_VERSION,
    host: str = "graph.facebook.com",
) -> dict:
    p = Path(file_path)
    if not p.exists():
        raise FileNotFoundError(f"Media file not found: {file_path}")

    boundary = f"----BJMGraphBoundary{uuid.uuid4().hex}"
    chunks: list[bytes] = []

    for k, v in fields.items():
        chunks.append(f"--{boundary}\r\n".encode("utf-8"))
        chunks.append(f'Content-Disposition: form-data; name="{k}"\r\n\r\n'.encode("utf-8"))
        chunks.append(f"{v}\r\n".encode("utf-8"))

    mime = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    chunks.append(f"--{boundary}\r\n".encode("utf-8"))
    chunks.append(
        f'Content-Disposition: form-data; name="{file_field}"; filename="{p.name}"\r\n'
        f"Content-Type: {mime}\r\n\r\n".encode("utf-8")
    )
    chunks.append(p.read_bytes())
    chunks.append(f"\r\n--{boundary}--\r\n".encode("utf-8"))

    body = b"".join(chunks)
    url = f"https://{host}/{graph_version}/{endpoint.lstrip('/')}"
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Content-Length": str(len(body)),
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Meta Graph Upload HTTP {e.code}: {err_body}") from e


# ---------------------------------------------------------------------------
# Auth & Token Exchange
# ---------------------------------------------------------------------------
REQUIRED_PAGE_SCOPES = [
    "pages_show_list",
    "pages_read_engagement",
    "pages_read_user_content",
    "pages_manage_posts",
    "pages_manage_engagement",
    "read_insights",
]


def auth_status() -> dict:
    sec = load_secrets()
    pid = str(sec.get("page_id") or "").strip()
    tok = str(sec.get("page_access_token") or "").strip()
    ver = str(sec.get("graph_version") or DEFAULT_GRAPH_VERSION).strip()
    if not pid or not tok:
        return {
            "configured": False,
            "secrets_path": str(SECRETS_PATH),
            "message": "No Facebook Page token configured yet. Follow references/meta_graph_setup.md.",
        }
    info = graph_request(
        "GET",
        f"{pid}",
        {"fields": "id,name,fan_count,followers_count,link", "access_token": tok},
        graph_version=ver,
    )
    scopes: list[str] = []
    expires = "UNKNOWN"
    try:
        dbg = graph_request(
            "GET",
            "debug_token",
            {"input_token": tok, "access_token": tok},
            graph_version=ver,
        ).get("data", {})
        scopes = list(dbg.get("scopes") or [])
        exp_ts = int(dbg.get("expires_at") or 0)
        expires = "NEVER" if exp_ts == 0 else dt.datetime.fromtimestamp(exp_ts, dt.timezone.utc).isoformat()
    except Exception:
        pass
    missing = [s for s in REQUIRED_PAGE_SCOPES if scopes and s not in scopes]
    return {
        "configured": True,
        "secrets_path": str(SECRETS_PATH),
        "token_masked": tok[:6] + "..." + tok[-4:] if len(tok) > 12 else "***",
        "expires": expires,
        "scopes": scopes,
        "missing_recommended_scopes": missing,
        "page": info,
    }


def exchange_for_permanent_page_token(
    app_id: str,
    app_secret: str,
    short_user_token: str,
    target_page_id: str = "",
) -> dict:
    app_tok = f"{app_id}|{app_secret}"
    dbg_in = graph_request(
        "GET",
        "debug_token",
        {"input_token": short_user_token, "access_token": app_tok},
    ).get("data", {})
    tok_type = dbg_in.get("type", "")

    long_resp = graph_request(
        "GET",
        "oauth/access_token",
        {
            "grant_type": "fb_exchange_token",
            "client_id": app_id,
            "client_secret": app_secret,
            "fb_exchange_token": short_user_token,
        },
    )
    long_tok = long_resp["access_token"]

    if tok_type == "PAGE":
        dbg_long = graph_request(
            "GET",
            "debug_token",
            {"input_token": long_tok, "access_token": app_tok},
        ).get("data", {})
        me_page = graph_request("GET", "me", {"fields": "id,name", "access_token": long_tok})
        exp_ts = int(dbg_long.get("expires_at") or 0)
        save_secrets(
            {
                "page_id": me_page["id"],
                "page_name": me_page.get("name", ""),
                "page_access_token": long_tok,
                "graph_version": DEFAULT_GRAPH_VERSION,
                "saved_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            }
        )
        return {
            "saved_to": str(SECRETS_PATH),
            "token_type": "PAGE",
            "expires": "NEVER" if exp_ts == 0 else dt.datetime.fromtimestamp(exp_ts, dt.timezone.utc).isoformat(),
            "page_id": me_page["id"],
            "page_name": me_page.get("name", ""),
            "scopes": dbg_long.get("scopes", []),
        }

    pages = graph_request(
        "GET",
        "me/accounts",
        {"fields": "id,name,access_token,tasks", "access_token": long_tok},
    ).get("data", [])
    if not pages:
        raise RuntimeError(
            f"No Facebook Pages returned by /me/accounts (token type={tok_type}, "
            f"scopes={dbg_in.get('scopes')}, granular_scopes={dbg_in.get('granular_scopes')})."
        )
    if target_page_id:
        chosen = next((p for p in pages if p["id"] == target_page_id), None)
        if not chosen:
            avail = [(p["id"], p.get("name", "")) for p in pages]
            raise RuntimeError(
                f"Target Page ID {target_page_id} not in authorized Pages {avail}. "
                "Make sure to check 'Beer Judge Mobile' in the Facebook Login popup!"
            )
    else:
        chosen = next(
            (p for p in pages if "beer judge" in (p.get("name") or "").lower()),
            pages[0],
        )
    dbg_page = graph_request(
        "GET",
        "debug_token",
        {"input_token": chosen["access_token"], "access_token": app_tok},
    ).get("data", {})
    exp_ts = int(dbg_page.get("expires_at") or 0)
    save_secrets(
        {
            "page_id": chosen["id"],
            "page_name": chosen.get("name", ""),
            "page_access_token": chosen["access_token"],
            "graph_version": DEFAULT_GRAPH_VERSION,
            "saved_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
    )
    return {
        "saved_to": str(SECRETS_PATH),
        "token_type": "PAGE_FROM_USER",
        "expires": "NEVER" if exp_ts == 0 else dt.datetime.fromtimestamp(exp_ts, dt.timezone.utc).isoformat(),
        "page_id": chosen["id"],
        "page_name": chosen.get("name", ""),
        "tasks": chosen.get("tasks", []),
        "scopes": dbg_page.get("scopes", []),
    }


# ---------------------------------------------------------------------------
# Local Weekly Content Calendar & Post Queue
# ---------------------------------------------------------------------------
def load_queue(queue_path: Path = DEFAULT_QUEUE_PATH) -> dict:
    if queue_path.exists():
        return json.loads(queue_path.read_text(encoding="utf-8"))
    return {
        "page_name": "Beer Judge Mobile",
        "cadence_mix": "70% Brewer Community Engagement / 30% Product Walkthroughs",
        "items": [],
    }


def save_queue(q: dict, queue_path: Path = DEFAULT_QUEUE_PATH) -> None:
    queue_path.parent.mkdir(parents=True, exist_ok=True)
    queue_path.write_text(json.dumps(q, indent=2, ensure_ascii=False), encoding="utf-8")


def queue_manage(
    action: str,
    item_id: str = "",
    category: str = "poll_question",
    message: str = "",
    media_path: str = "",
    title: str = "",
    scheduled_at: str = "",
    status: str = "draft",
    notes: str = "",
) -> dict:
    q = load_queue()
    items = q.setdefault("items", [])

    if action == "list":
        return {"queue_path": str(DEFAULT_QUEUE_PATH), "count": len(items), "items": items}

    if action == "add":
        if category not in QUEUE_CATEGORIES:
            raise ValueError(f"category must be one of {QUEUE_CATEGORIES}")
        mp_list = [media_path] if media_path else []
        new_item = {
            "id": f"post_{uuid.uuid4().hex[:8]}",
            "created_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "week": 1,
            "category": category,
            "status": status,
            "approved_by": "",
            "scheduled_at": scheduled_at,
            "title": title,
            "message": message,
            "media_path": media_path,
            "media_paths": mp_list,
            "first_comment": "",
            "first_comment_posted": False,
            "shared_groups": [],
            "notes": notes,
            "fb_post_id": "",
            "fb_permalink": "",
        }
        items.append(new_item)
        save_queue(q)
        return {"added": new_item, "queue_path": str(DEFAULT_QUEUE_PATH)}

    target = next((x for x in items if x["id"] == item_id), None)
    if not target:
        raise KeyError(f"Queue item not found: {item_id}")

    if action == "update":
        if category:
            target["category"] = category
        if message:
            target["message"] = message
        if media_path:
            target["media_path"] = media_path
            target["media_paths"] = [media_path]
        if title:
            target["title"] = title
        if scheduled_at:
            target["scheduled_at"] = scheduled_at
        if status:
            target["status"] = status
        if notes:
            target["notes"] = notes
        save_queue(q)
        return {"updated": target}

    if action == "delete":
        q["items"] = [x for x in items if x["id"] != item_id]
        save_queue(q)
        return {"deleted": item_id}

    raise ValueError(f"Unsupported queue action: {action}")


# ---------------------------------------------------------------------------
# Publishing & Scheduling (Text/Link, Photo, Video)
# ---------------------------------------------------------------------------
def publish_text_or_link(
    message: str,
    link: str = "",
    scheduled_at: str = "",
    confirm_live: bool = False,
) -> dict:
    sched_ts = _parse_schedule_epoch(scheduled_at)
    fold_preview = "\n".join(message.splitlines()[:3])
    if not confirm_live:
        return {
            "dry_run": True,
            "action": "schedule_feed_post" if sched_ts else "publish_feed_post",
            "scheduled_at": scheduled_at or "IMMEDIATE",
            "fold_3line_preview": fold_preview,
            "fold_chars": len(fold_preview),
            "message": message,
            "link": link,
            "note": "Pass confirm_live=True after explicit user approval to send to Meta Graph API.",
        }
    pid, tok, ver = _require_creds()
    payload: dict[str, str] = {"message": message, "access_token": tok}
    if link:
        payload["link"] = link
    if sched_ts:
        payload["published"] = "false"
        payload["scheduled_publish_time"] = str(sched_ts)
    return graph_request("POST", f"{pid}/feed", payload, graph_version=ver)


def publish_photo(
    photo_path: str,
    caption: str,
    scheduled_at: str = "",
    confirm_live: bool = False,
) -> dict:
    if not Path(photo_path).exists():
        raise FileNotFoundError(f"Photo not found: {photo_path}")
    sched_ts = _parse_schedule_epoch(scheduled_at)
    if not confirm_live:
        return {
            "dry_run": True,
            "action": "schedule_photo" if sched_ts else "publish_photo",
            "photo_path": photo_path,
            "scheduled_at": scheduled_at or "IMMEDIATE",
            "caption": caption,
            "note": "Pass confirm_live=True after explicit user approval to upload to Facebook Page.",
        }
    pid, tok, ver = _require_creds()
    fields: dict[str, str] = {"caption": caption, "access_token": tok}
    if sched_ts:
        fields["published"] = "false"
        fields["scheduled_publish_time"] = str(sched_ts)
    return graph_multipart_upload(f"{pid}/photos", fields, "source", photo_path, graph_version=ver)


def publish_video(
    video_path: str,
    description: str,
    title: str = "",
    scheduled_at: str = "",
    confirm_live: bool = False,
) -> dict:
    if not Path(video_path).exists():
        raise FileNotFoundError(f"Video not found: {video_path}")
    sched_ts = _parse_schedule_epoch(scheduled_at)
    if not confirm_live:
        return {
            "dry_run": True,
            "action": "schedule_video" if sched_ts else "publish_video",
            "video_path": video_path,
            "size_mb": round(Path(video_path).stat().st_size / (1024 * 1024), 2),
            "title": title,
            "scheduled_at": scheduled_at or "IMMEDIATE",
            "description": description,
            "note": "Pass confirm_live=True after explicit user approval to upload MP4 to Facebook Page.",
        }
    pid, tok, ver = _require_creds()
    fields: dict[str, str] = {"description": description, "access_token": tok}
    if title:
        fields["title"] = title
    if sched_ts:
        fields["published"] = "false"
        fields["scheduled_publish_time"] = str(sched_ts)
    return graph_multipart_upload(
        f"{pid}/videos",
        fields,
        "source",
        video_path,
        graph_version=ver,
        host="graph-video.facebook.com",
    )


# ---------------------------------------------------------------------------
# Analytics, Posts & Comment Triage
# ---------------------------------------------------------------------------
def list_posts(limit: int = 10, include_scheduled: bool = True) -> dict:
    pid, tok, ver = _require_creds()
    full_fields = "id,message,created_time,permalink_url,shares,comments.summary(true),reactions.summary(true)"
    basic_fields = "id,message,created_time,permalink_url,shares"
    pub = []
    note = ""
    try:
        pub = graph_request(
            "GET",
            f"{pid}/published_posts",
            {"fields": full_fields, "limit": str(limit), "access_token": tok},
            graph_version=ver,
        ).get("data", [])
    except Exception as e:
        try:
            pub = graph_request(
                "GET",
                f"{pid}/published_posts",
                {"fields": basic_fields, "limit": str(limit), "access_token": tok},
                graph_version=ver,
            ).get("data", [])
            note = f"Returned basic post fields ({e})"
        except Exception as e2:
            note = str(e2)
    sched = []
    if include_scheduled:
        try:
            sched = graph_request(
                "GET",
                f"{pid}/scheduled_posts",
                {"fields": "id,message,scheduled_publish_time,created_time", "access_token": tok},
                graph_version=ver,
            ).get("data", [])
        except Exception:
            sched = []
    out: dict = {"published_posts": pub, "scheduled_posts": sched}
    if note:
        out["note"] = note
    return out


def page_insights(period: str = "week") -> dict:
    pid, tok, ver = _require_creds()
    candidate_metrics = [
        "page_media_view",
        "page_post_engagements",
        "page_video_views",
        "page_daily_follows_unique",
        "page_views_total",
    ]
    data = []
    skipped = []
    for metric in candidate_metrics:
        try:
            resp = graph_request(
                "GET",
                f"{pid}/insights",
                {"metric": metric, "period": period, "access_token": tok},
                graph_version=ver,
            )
            data.extend(resp.get("data", []))
        except Exception as e:
            skipped.append({"metric": metric, "reason": str(e)})
    return {"period": period, "data": data, "skipped_metrics": skipped}


def fetch_unanswered_comments(post_limit: int = 8) -> dict:
    pid, tok, ver = _require_creds()
    posts = graph_request(
        "GET",
        f"{pid}/published_posts",
        {"fields": "id,message,created_time,permalink_url", "limit": str(post_limit), "access_token": tok},
        graph_version=ver,
    ).get("data", [])

    unanswered = []
    all_recent = []
    for post in posts:
        pid_post = post["id"]
        comments = graph_request(
            "GET",
            f"{pid_post}/comments",
            {
                "fields": "id,from,message,created_time,like_count,comments{id,from,message,created_time}",
                "limit": "25",
                "access_token": tok,
            },
            graph_version=ver,
        ).get("data", [])
        for c in comments:
            author_id = str((c.get("from") or {}).get("id") or "")
            if author_id == pid:
                continue
            replies = (c.get("comments") or {}).get("data", [])
            page_replied = any(str((r.get("from") or {}).get("id") or "") == pid for r in replies)
            entry = {
                "comment_id": c["id"],
                "post_id": pid_post,
                "post_snippet": (post.get("message") or "")[:90],
                "permalink_url": post.get("permalink_url", ""),
                "author_name": (c.get("from") or {}).get("name", "Community Member"),
                "message": c.get("message", ""),
                "created_time": c.get("created_time", ""),
                "page_replied": page_replied,
                "replies_count": len(replies),
            }
            all_recent.append(entry)
            if not page_replied:
                unanswered.append(entry)

    return {
        "unanswered_count": len(unanswered),
        "unanswered_comments": unanswered,
        "recent_comments_checked": len(all_recent),
    }


def reply_or_like_comment(
    comment_id: str,
    reply_message: str = "",
    like: bool = True,
    confirm_live: bool = False,
) -> dict:
    if not confirm_live:
        return {
            "dry_run": True,
            "comment_id": comment_id,
            "like": like,
            "reply_message": reply_message,
            "note": "Pass confirm_live=True after explicit user approval to post reply/like publicly.",
        }
    _, tok, ver = _require_creds()
    out: dict = {"comment_id": comment_id}
    if like:
        out["liked"] = graph_request("POST", f"{comment_id}/likes", {"access_token": tok}, graph_version=ver)
    if reply_message.strip():
        out["reply"] = graph_request(
            "POST",
            f"{comment_id}/comments",
            {"message": reply_message.strip(), "access_token": tok},
            graph_version=ver,
        )
    return out


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------
def main() -> None:
    ap = argparse.ArgumentParser(description="Beer Judge Mobile — Facebook Community Page CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("auth-check", help="Verify saved Page Access Token & fetch Page profile")

    p_save = sub.add_parser("auth-save", help="Save Page ID and Page Access Token locally (0600)")
    p_save.add_argument("--page-id", required=True)
    p_save.add_argument("--token", required=True)
    p_save.add_argument("--page-name", default="Beer Judge Mobile")

    p_ex = sub.add_parser("exchange-token", help="Exchange short user token for permanent Page Access Token")
    p_ex.add_argument("--app-id", required=True)
    p_ex.add_argument("--app-secret", required=True)
    p_ex.add_argument("--short-user-token", required=True)
    p_ex.add_argument("--page-id", default="")

    sub.add_parser("queue-list", help="List local community post queue")
    p_qa = sub.add_parser("queue-add", help="Add draft post to local community queue")
    p_qa.add_argument("--category", default="poll_question", choices=QUEUE_CATEGORIES)
    p_qa.add_argument("--message", required=True)
    p_qa.add_argument("--title", default="")
    p_qa.add_argument("--media-path", default="")
    p_qa.add_argument("--scheduled-at", default="")
    p_qa.add_argument("--notes", default="")

    p_txt = sub.add_parser("publish-text", help="Publish or schedule a text/link post")
    p_txt.add_argument("--message", required=True)
    p_txt.add_argument("--link", default="")
    p_txt.add_argument("--scheduled-at", default="")
    p_txt.add_argument("--confirm-live", action="store_true")

    p_ph = sub.add_parser("publish-photo", help="Publish or schedule a 4:5 PNG/JPG photo post")
    p_ph.add_argument("--photo", required=True)
    p_ph.add_argument("--caption", required=True)
    p_ph.add_argument("--scheduled-at", default="")
    p_ph.add_argument("--confirm-live", action="store_true")

    p_vid = sub.add_parser("publish-video", help="Publish or schedule an MP4 video post")
    p_vid.add_argument("--video", required=True)
    p_vid.add_argument("--description", required=True)
    p_vid.add_argument("--title", default="")
    p_vid.add_argument("--scheduled-at", default="")
    p_vid.add_argument("--confirm-live", action="store_true")

    p_pl = sub.add_parser("posts-list", help="List recent published & scheduled Page posts")
    p_pl.add_argument("--limit", type=int, default=10)

    p_ins = sub.add_parser("insights", help="Fetch Page insights")
    p_ins.add_argument("--period", default="week", choices=["day", "week", "days_28"])

    p_ct = sub.add_parser("comments-triage", help="List unanswered Page comments")
    p_ct.add_argument("--post-limit", type=int, default=8)

    p_rep = sub.add_parser("comment-reply", help="Reply to / like a Page comment")
    p_rep.add_argument("--comment-id", required=True)
    p_rep.add_argument("--message", default="")
    p_rep.add_argument("--no-like", action="store_true")
    p_rep.add_argument("--confirm-live", action="store_true")

    args = ap.parse_args()

    if args.cmd == "auth-check":
        res = auth_status()
    elif args.cmd == "auth-save":
        save_secrets(
            {
                "page_id": args.page_id,
                "page_name": args.page_name,
                "page_access_token": args.token,
                "graph_version": DEFAULT_GRAPH_VERSION,
                "saved_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            }
        )
        res = {"saved_to": str(SECRETS_PATH), "page_id": args.page_id}
    elif args.cmd == "exchange-token":
        res = exchange_for_permanent_page_token(
            args.app_id, args.app_secret, args.short_user_token, args.page_id
        )
    elif args.cmd == "queue-list":
        res = queue_manage("list")
    elif args.cmd == "queue-add":
        res = queue_manage(
            "add",
            category=args.category,
            message=args.message,
            title=args.title,
            media_path=args.media_path,
            scheduled_at=args.scheduled_at,
            notes=args.notes,
        )
    elif args.cmd == "publish-text":
        res = publish_text_or_link(args.message, args.link, args.scheduled_at, args.confirm_live)
    elif args.cmd == "publish-photo":
        res = publish_photo(args.photo, args.caption, args.scheduled_at, args.confirm_live)
    elif args.cmd == "publish-video":
        res = publish_video(args.video, args.description, args.title, args.scheduled_at, args.confirm_live)
    elif args.cmd == "posts-list":
        res = list_posts(args.limit)
    elif args.cmd == "insights":
        res = page_insights(args.period)
    elif args.cmd == "comments-triage":
        res = fetch_unanswered_comments(args.post_limit)
    elif args.cmd == "comment-reply":
        res = reply_or_like_comment(args.comment_id, args.message, not args.no_like, args.confirm_live)
    else:
        raise ValueError(f"Unknown command: {args.cmd}")

    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
