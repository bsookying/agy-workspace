#!/usr/bin/env python3
"""
Pure-Python Stdio MCP Server (`mcp-wordpress`) for the `wp-site-manager` Antigravity Plugin.
Implements MCP JSON-RPC 2.0 over stdin/stdout with zero external dependencies.
"""
from __future__ import annotations

import importlib
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

import wp_site_cli as wp  # noqa: E402

TOOLS = [
    {
        "name": "wp_auth_status",
        "description": "Check beerjudgemobile.com public REST API health, detected Elementor/WP MCP endpoints, and authenticated Application Password status (~/.gemini/config/.wp_site_secrets.json).",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "wp_list_content",
        "description": "List WordPress pages or posts (returns published items in read-only mode, plus drafts/pending/private once authenticated).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "content_type": {"type": "string", "enum": ["pages", "posts"], "default": "pages"},
                "status": {"type": "string", "default": "any"},
                "per_page": {"type": "integer", "default": 50},
            },
        },
    },
    {
        "name": "wp_inspect_item",
        "description": "Inspect a WordPress page or post by ID: headings (H1-H4), links, AIOSEO tags, plain text, and (when authenticated) parsed Elementor widgets & page settings.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "item_id": {"type": "integer"},
                "content_type": {"type": "string", "enum": ["pages", "posts"], "default": "pages"},
            },
            "required": ["item_id"],
        },
    },
    {
        "name": "wp_audit_site",
        "description": "Audit all published pages on beerjudgemobile.com for duplicate H1 tags, AIOSEO meta, permalink issues, and BJM marketing-copy guardrails.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "wp_clone_to_draft",
        "description": "Safely clone any existing WordPress/Elementor page or post into a new status='draft' copy (preserving _elementor_data & _elementor_page_settings) without touching the live page.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "source_id": {"type": "integer"},
                "content_type": {"type": "string", "enum": ["pages", "posts"], "default": "pages"},
                "new_title": {"type": "string"},
                "hide_title": {"type": "boolean", "default": True},
                "text_replacements": {
                    "type": "object",
                    "description": "Optional exact {old_text: new_text} map applied across Elementor widgets on the draft copy.",
                },
            },
            "required": ["source_id"],
        },
    },
    {
        "name": "wp_save_draft",
        "description": "Create a new Draft page/post or update an existing Draft. Blocked from modifying or publishing live items unless confirm_live_publish=True after explicit user approval.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "content_type": {"type": "string", "enum": ["pages", "posts"], "default": "pages"},
                "item_id": {"type": "integer"},
                "title": {"type": "string"},
                "content": {"type": "string"},
                "excerpt": {"type": "string"},
                "slug": {"type": "string"},
                "hide_title": {"type": "boolean"},
                "text_replacements": {"type": "object"},
                "publish_live": {"type": "boolean", "default": False},
                "confirm_live_publish": {"type": "boolean", "default": False},
            },
        },
    },
    {
        "name": "wp_upload_media",
        "description": "Upload a local image or video (.png, .jpg, .webp, .mp4) to the WordPress Media Library without altering live pages.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string"},
                "title": {"type": "string"},
                "alt_text": {"type": "string"},
            },
            "required": ["file_path"],
        },
    },
    {
        "name": "wp_mcp_bridge",
        "description": "Bridge JSON-RPC calls to beerjudgemobile.com's built-in Elementor MCP (/wp-json/elementor/mcp) or WordPress MCP Adapter (/wp-json/mcp/mcp-adapter-default-server).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "server": {"type": "string", "enum": ["wp", "elementor", "angie"], "default": "wp"},
                "rpc_method": {"type": "string", "default": "tools/list"},
                "rpc_params": {"type": "object"},
            },
        },
    },
]


def _dispatch_tool(name: str, args: dict) -> dict:
    importlib.reload(wp)
    if name == "wp_auth_status":
        return wp.auth_status()
    if name == "wp_list_content":
        return wp.list_content(
            content_type=args.get("content_type", "pages"),
            status=args.get("status", "any"),
            per_page=int(args.get("per_page", 50)),
        )
    if name == "wp_inspect_item":
        return wp.inspect_item(
            item_id=int(args["item_id"]),
            content_type=args.get("content_type", "pages"),
        )
    if name == "wp_audit_site":
        return wp.audit_site()
    if name == "wp_clone_to_draft":
        return wp.clone_to_draft(
            source_id=int(args["source_id"]),
            content_type=args.get("content_type", "pages"),
            new_title=args.get("new_title", ""),
            hide_title=bool(args.get("hide_title", True)),
            text_replacements=args.get("text_replacements"),
        )
    if name == "wp_save_draft":
        return wp.save_draft(
            content_type=args.get("content_type", "pages"),
            item_id=int(args["item_id"]) if args.get("item_id") is not None else None,
            title=args.get("title"),
            content=args.get("content"),
            excerpt=args.get("excerpt"),
            slug=args.get("slug"),
            hide_title=args.get("hide_title"),
            text_replacements=args.get("text_replacements"),
            publish_live=bool(args.get("publish_live", False)),
            confirm_live_publish=bool(args.get("confirm_live_publish", False)),
        )
    if name == "wp_upload_media":
        return wp.upload_media(
            file_path=args["file_path"],
            title=args.get("title", ""),
            alt_text=args.get("alt_text", ""),
        )
    if name == "wp_mcp_bridge":
        return wp.call_remote_mcp(
            server=args.get("server", "wp"),
            rpc_method=args.get("rpc_method", "tools/list"),
            rpc_params=args.get("rpc_params"),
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
                        "serverInfo": {"name": "mcp-wordpress", "version": "1.0.0"},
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
