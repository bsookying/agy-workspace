#!/usr/bin/env python3
"""
Pure-Python Stdio MCP Server (`mcp-fb-page`) for the `fb-community-manager` Antigravity Plugin.
Implements MCP JSON-RPC 2.0 over stdin/stdout with zero external dependencies.
"""
from __future__ import annotations

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

import fb_page_cli as fb  # noqa: E402

TOOLS = [
    {
        "name": "fb_auth_status",
        "description": "Check Facebook Page credentials (~/.gemini/config/.fb_page_secrets.json) and return Page profile & follower stats.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "fb_queue_manage",
        "description": "Manage the local Beer Judge Mobile Facebook Community Page content calendar & post queue (list, add, update, delete).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["list", "add", "update", "delete"]},
                "item_id": {"type": "string"},
                "category": {
                    "type": "string",
                    "enum": fb.QUEUE_CATEGORIES,
                },
                "title": {"type": "string"},
                "message": {"type": "string"},
                "media_path": {"type": "string"},
                "scheduled_at": {"type": "string", "description": "ISO 8601 timestamp with timezone offset"},
                "status": {"type": "string", "enum": ["draft", "approved", "scheduled", "published"]},
                "notes": {"type": "string"},
            },
            "required": ["action"],
        },
    },
    {
        "name": "fb_publish_post",
        "description": "Publish or schedule a text or link post to the Facebook Page. Defaults to dry_run unless confirm_live=True after explicit user approval.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "message": {"type": "string"},
                "link": {"type": "string"},
                "scheduled_at": {"type": "string", "description": "Optional ISO 8601 timestamp (10m to 30d ahead)"},
                "confirm_live": {"type": "boolean", "default": False},
            },
            "required": ["message"],
        },
    },
    {
        "name": "fb_publish_photo",
        "description": "Upload and publish/schedule a local 4:5 PNG/JPG card to the Facebook Page. Defaults to dry_run unless confirm_live=True.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "photo_path": {"type": "string"},
                "caption": {"type": "string"},
                "scheduled_at": {"type": "string"},
                "confirm_live": {"type": "boolean", "default": False},
            },
            "required": ["photo_path", "caption"],
        },
    },
    {
        "name": "fb_publish_video",
        "description": "Upload and publish/schedule a local MP4 video (e.g. 4:5 feed ad or Reel) to the Facebook Page. Defaults to dry_run unless confirm_live=True.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "video_path": {"type": "string"},
                "description": {"type": "string"},
                "title": {"type": "string"},
                "scheduled_at": {"type": "string"},
                "confirm_live": {"type": "boolean", "default": False},
            },
            "required": ["video_path", "description"],
        },
    },
    {
        "name": "fb_list_posts",
        "description": "Fetch recent published and scheduled Facebook Page posts with reaction, comment, and share counts.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "default": 10},
                "include_scheduled": {"type": "boolean", "default": True},
            },
        },
    },
    {
        "name": "fb_page_insights",
        "description": "Pull Page-level reach, engagement, video views, and new followers over day, week, or days_28.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "period": {"type": "string", "enum": ["day", "week", "days_28"], "default": "week"},
            },
        },
    },
    {
        "name": "fb_unanswered_comments",
        "description": "Scan recent Facebook Page posts and return comments that have not yet received a reply from the Page.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "post_limit": {"type": "integer", "default": 8},
            },
        },
    },
    {
        "name": "fb_reply_comment",
        "description": "Like and/or reply to a Facebook Page comment. Defaults to dry_run unless confirm_live=True after explicit user approval.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "comment_id": {"type": "string"},
                "reply_message": {"type": "string"},
                "like": {"type": "boolean", "default": True},
                "confirm_live": {"type": "boolean", "default": False},
            },
            "required": ["comment_id"],
        },
    },
]


def _dispatch_tool(name: str, args: dict) -> dict:
    import importlib

    importlib.reload(fb)
    if name == "fb_auth_status":
        return fb.auth_status()
    if name == "fb_queue_manage":
        return fb.queue_manage(
            action=args["action"],
            item_id=args.get("item_id", ""),
            category=args.get("category", "poll_question"),
            message=args.get("message", ""),
            media_path=args.get("media_path", ""),
            title=args.get("title", ""),
            scheduled_at=args.get("scheduled_at", ""),
            status=args.get("status", "draft"),
            notes=args.get("notes", ""),
        )
    if name == "fb_publish_post":
        return fb.publish_text_or_link(
            message=args["message"],
            link=args.get("link", ""),
            scheduled_at=args.get("scheduled_at", ""),
            confirm_live=bool(args.get("confirm_live", False)),
        )
    if name == "fb_publish_photo":
        return fb.publish_photo(
            photo_path=args["photo_path"],
            caption=args["caption"],
            scheduled_at=args.get("scheduled_at", ""),
            confirm_live=bool(args.get("confirm_live", False)),
        )
    if name == "fb_publish_video":
        return fb.publish_video(
            video_path=args["video_path"],
            description=args["description"],
            title=args.get("title", ""),
            scheduled_at=args.get("scheduled_at", ""),
            confirm_live=bool(args.get("confirm_live", False)),
        )
    if name == "fb_list_posts":
        return fb.list_posts(
            limit=int(args.get("limit", 10)),
            include_scheduled=bool(args.get("include_scheduled", True)),
        )
    if name == "fb_page_insights":
        return fb.page_insights(period=args.get("period", "week"))
    if name == "fb_unanswered_comments":
        return fb.fetch_unanswered_comments(post_limit=int(args.get("post_limit", 8)))
    if name == "fb_reply_comment":
        return fb.reply_or_like_comment(
            comment_id=args["comment_id"],
            reply_message=args.get("reply_message", ""),
            like=bool(args.get("like", True)),
            confirm_live=bool(args.get("confirm_live", False)),
        )
    raise ValueError(f"Unknown tool: {name}")


def _send(msg: dict) -> None:
    sys.stdout.write(json.dumps(msg) + "\n")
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
                        "serverInfo": {"name": "mcp-fb-page", "version": "1.0.0"},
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
    main()
