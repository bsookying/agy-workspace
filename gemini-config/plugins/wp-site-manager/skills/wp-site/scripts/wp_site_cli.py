#!/usr/bin/env python3
"""
Beer Judge Mobile — WordPress + Elementor Pro + AIOSEO Read/Draft Client (`wp_site_cli.py`).
Pure Python 3 stdlib (zero pip dependencies), portable across macOS and Windows.

Safety Guarantee:
  - Read-only commands (`status`, `list`, `inspect`, `audit`) work immediately even before auth.
  - Write commands (`clone-draft`, `save-draft`, `upload-media`) default strictly to `status="draft"`.
  - Modifying or publishing a live (`status="publish"`) page/post is BLOCKED unless
    `confirm_live_publish=True` (`--confirm-live`) is explicitly supplied after user approval.
"""
from __future__ import annotations

import argparse
import base64
import html as html_lib
import json
import mimetypes
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

DEFAULT_SITE_URL = "https://beerjudgemobile.com"
SECRETS_PATH = Path.home() / ".gemini" / "config" / ".wp_site_secrets.json"
BROWSER_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def normalize_site_url(url: str) -> str:
    u = (url or DEFAULT_SITE_URL).strip().rstrip("/")
    # Canonicalize www.beerjudgemobile.com -> https://beerjudgemobile.com to avoid
    # 301 redirect stripping Basic Auth headers or tripping AWS ELB Wafrule: 5.
    u = re.sub(r"^https?://www\.beerjudgemobile\.com", "https://beerjudgemobile.com", u, flags=re.I)
    if not u.startswith("http"):
        u = "https://" + u
    return u


def load_secrets() -> Dict[str, str]:
    if not SECRETS_PATH.is_file():
        return {"site_url": DEFAULT_SITE_URL, "username": "", "app_password": ""}
    try:
        data = json.loads(SECRETS_PATH.read_text(encoding="utf-8"))
        return {
            "site_url": normalize_site_url(data.get("site_url", DEFAULT_SITE_URL)),
            "username": str(data.get("username", "")).strip(),
            "app_password": str(data.get("app_password", "")).strip(),
        }
    except Exception:
        return {"site_url": DEFAULT_SITE_URL, "username": "", "app_password": ""}


def save_secrets(username: str, app_password: str, site_url: str = DEFAULT_SITE_URL) -> Dict[str, Any]:
    SECRETS_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "site_url": normalize_site_url(site_url),
        "username": username.strip(),
        "app_password": app_password.strip(),
    }
    SECRETS_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    if os.name != "nt":
        os.chmod(SECRETS_PATH, 0o600)
    return auth_status()


def _auth_header(secrets: Optional[Dict[str, str]] = None) -> Optional[str]:
    sec = secrets or load_secrets()
    user = sec.get("username", "").strip()
    pwd = re.sub(r"\s+", "", sec.get("app_password", ""))
    if not user or not pwd:
        return None
    tok = base64.b64encode(f"{user}:{pwd}".encode("utf-8")).decode("ascii")
    return f"Basic {tok}"


def wp_request(
    endpoint: str,
    method: str = "GET",
    params: Optional[Dict[str, Any]] = None,
    json_body: Optional[Any] = None,
    raw_body: Optional[bytes] = None,
    extra_headers: Optional[Dict[str, str]] = None,
    use_auth: bool = True,
    timeout: int = 30,
) -> Any:
    sec = load_secrets()
    base = sec["site_url"]
    if endpoint.startswith("http://") or endpoint.startswith("https://"):
        url = endpoint
    else:
        ep = endpoint if endpoint.startswith("/") else f"/{endpoint}"
        if not ep.startswith("/wp-json"):
            ep = f"/wp-json{ep}"
        url = f"{base}{ep}"

    if params:
        clean_p = {k: v for k, v in params.items() if v is not None and v != ""}
        if clean_p:
            sep = "&" if "?" in url else "?"
            url = f"{url}{sep}{urllib.parse.urlencode(clean_p, doseq=True)}"

    headers: Dict[str, str] = {
        "User-Agent": BROWSER_UA,
        "Accept": "application/json",
    }
    if use_auth:
        ah = _auth_header(sec)
        if ah:
            headers["Authorization"] = ah

    data_bytes: Optional[bytes] = None
    if json_body is not None:
        data_bytes = json.dumps(json_body).encode("utf-8")
        headers["Content-Type"] = "application/json; charset=utf-8"
    elif raw_body is not None:
        data_bytes = raw_body

    if extra_headers:
        headers.update(extra_headers)

    req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method.upper())
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as exc:
        err_raw = exc.read().decode("utf-8", errors="replace")
        try:
            err_json = json.loads(err_raw)
            msg = err_json.get("message") or err_raw[:300]
            code = err_json.get("code") or f"http_{exc.code}"
        except Exception:
            msg = err_raw[:300] or str(exc)
            code = f"http_{exc.code}"
        hint = ""
        if exc.code in (401, 403):
            hint = (
                " (Hint: Check username/app_password in ~/.gemini/config/.wp_site_secrets.json, "
                "and verify Wordfence -> All Options -> Brute Force Protection -> "
                "'Disable WordPress Application Passwords' is UNCHECKED.)"
            )
        raise RuntimeError(f"WordPress API {exc.code} [{code}]: {msg}{hint}") from exc


def strip_tags(raw_html: str) -> str:
    txt = re.sub(r"<script[^>]*>.*?</script>", " ", raw_html or "", flags=re.I | re.S)
    txt = re.sub(r"<style[^>]*>.*?</style>", " ", txt, flags=re.I | re.S)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html_lib.unescape(txt)
    return re.sub(r"\s+", " ", txt).strip()


def extract_headings_and_links(rendered_html: str) -> Tuple[List[Dict[str, str]], List[str]]:
    headings: List[Dict[str, str]] = []
    for tag, inner in re.findall(r"<(h[1-4])[^>]*>(.*?)</\1>", rendered_html or "", flags=re.I | re.S):
        clean = strip_tags(inner)
        if clean:
            headings.append({"tag": tag.upper(), "text": clean})
    links = sorted(set(re.findall(r'href=["\']([^"\'#]+)["\']', rendered_html or "", flags=re.I)))
    return headings, links


def summarize_elementor_widgets(elements: Any, out: Optional[List[Dict[str, Any]]] = None) -> List[Dict[str, Any]]:
    if out is None:
        out = []
    if not isinstance(elements, list):
        return out
    for el in elements:
        if not isinstance(el, dict):
            continue
        el_type = el.get("elType", "")
        widget_type = el.get("widgetType", "")
        settings = el.get("settings") or {}
        if el_type == "widget" and isinstance(settings, dict):
            summary: Dict[str, Any] = {"id": el.get("id", ""), "widgetType": widget_type}
            for key in (
                "title",
                "editor",
                "text",
                "title_text",
                "description_text",
                "youtube_url",
                "hosted_url",
                "video_type",
                "html",
            ):
                if key in settings and settings[key]:
                    val = settings[key]
                    summary[key] = strip_tags(val) if isinstance(val, str) and "<" in val else val
            if isinstance(settings.get("link"), dict) and settings["link"].get("url"):
                summary["link_url"] = settings["link"]["url"]
            if isinstance(settings.get("image"), dict) and settings["image"].get("url"):
                summary["image_url"] = settings["image"]["url"]
            out.append(summary)
        summarize_elementor_widgets(el.get("elements"), out)
    return out


def replace_text_in_elementor_tree(node: Any, replacements: Dict[str, str]) -> Tuple[Any, int]:
    """Recursively apply exact string replacements across Elementor widget string settings."""
    count = 0
    if isinstance(node, dict):
        updated = {}
        for k, v in node.items():
            new_v, c = replace_text_in_elementor_tree(v, replacements)
            updated[k] = new_v
            count += c
        return updated, count
    if isinstance(node, list):
        updated_list = []
        for item in node:
            new_i, c = replace_text_in_elementor_tree(item, replacements)
            updated_list.append(new_i)
            count += c
        return updated_list, count
    if isinstance(node, str):
        s = node
        for old, new in replacements.items():
            if old and old in s:
                occurrences = s.count(old)
                s = s.replace(old, new)
                count += occurrences
        return s, count
    return node, 0


def auth_status() -> Dict[str, Any]:
    sec = load_secrets()
    has_creds = bool(sec["username"] and sec["app_password"])
    root = wp_request("/wp-json/", use_auth=False)
    namespaces = root.get("namespaces") or []

    res: Dict[str, Any] = {
        "site_url": sec["site_url"],
        "site_name": root.get("name", ""),
        "site_description": root.get("description", ""),
        "front_page_id": root.get("page_on_front"),
        "public_read_ok": True,
        "credentials_configured": has_creds,
        "secrets_file": str(SECRETS_PATH),
        "detected_mcp_endpoints": [
            ep
            for ep, ns in [
                ("/wp-json/elementor/mcp", "elementor"),
                ("/wp-json/mcp/mcp-adapter-default-server", "mcp"),
                ("/wp-json/mcp/angie", "angie/v1"),
            ]
            if ns in namespaces
        ],
        "authenticated": False,
        "mode": "read_only (add Application Password to unlock Draft creation)",
    }

    if has_creds:
        try:
            me = wp_request("/wp-json/wp/v2/users/me", params={"context": "edit"}, use_auth=True)
            res["authenticated"] = True
            res["user"] = {
                "id": me.get("id"),
                "username": me.get("username"),
                "name": me.get("name"),
                "roles": me.get("roles", []),
            }
            res["mode"] = "read_and_draft (live publish locked behind confirm_live_publish=True)"
        except Exception as exc:
            res["auth_error"] = str(exc)

    return res


def list_content(content_type: str = "pages", status: str = "any", per_page: int = 50) -> Dict[str, Any]:
    ctype = "pages" if content_type.lower().startswith("page") else "posts"
    has_creds = bool(_auth_header())
    params: Dict[str, Any] = {"per_page": min(max(per_page, 1), 100)}
    if has_creds:
        params["context"] = "edit"
        params["status"] = "publish,draft,pending,private,future" if status == "any" else status
    items = wp_request(f"/wp-json/wp/v2/{ctype}", params=params, use_auth=has_creds)
    out = []
    for it in items:
        title_obj = it.get("title") or {}
        meta = it.get("meta") or {}
        out.append(
            {
                "id": it.get("id"),
                "status": it.get("status"),
                "slug": it.get("slug"),
                "title": strip_tags(title_obj.get("raw") or title_obj.get("rendered") or ""),
                "link": it.get("link"),
                "modified": it.get("modified"),
                "elementor_builder": bool(meta.get("_elementor_edit_mode") == "builder"),
                "hide_title": (meta.get("_elementor_page_settings") or {}).get("hide_title", "")
                if isinstance(meta.get("_elementor_page_settings"), dict)
                else "",
            }
        )
    return {"content_type": ctype, "authenticated": has_creds, "count": len(out), "items": out}


def inspect_item(item_id: int, content_type: str = "pages") -> Dict[str, Any]:
    ctype = "pages" if content_type.lower().startswith("page") else "posts"
    has_creds = bool(_auth_header())
    params = {"context": "edit"} if has_creds else {"context": "view"}
    try:
        it = wp_request(f"/wp-json/wp/v2/{ctype}/{item_id}", params=params, use_auth=has_creds)
    except Exception:
        it = wp_request(f"/wp-json/wp/v2/{ctype}/{item_id}", params={"context": "view"}, use_auth=False)
        has_creds = False

    rendered = (it.get("content") or {}).get("rendered", "")
    headings, links = extract_headings_and_links(rendered)
    meta = it.get("meta") or {}

    result: Dict[str, Any] = {
        "id": it.get("id"),
        "content_type": ctype,
        "status": it.get("status"),
        "slug": it.get("slug"),
        "link": it.get("link"),
        "title": strip_tags((it.get("title") or {}).get("raw") or (it.get("title") or {}).get("rendered") or ""),
        "headings": headings,
        "links": links,
        "plain_text_excerpt": strip_tags(rendered)[:1500],
        "authenticated_edit_context": has_creds,
    }

    if "aioseo_head_json" in it and isinstance(it["aioseo_head_json"], dict):
        result["seo"] = {
            "title": it["aioseo_head_json"].get("title"),
            "description": it["aioseo_head_json"].get("description"),
            "og_title": it["aioseo_head_json"].get("og_title"),
            "og_description": it["aioseo_head_json"].get("og_description"),
        }

    if has_creds and isinstance(meta, dict):
        result["elementor_edit_mode"] = meta.get("_elementor_edit_mode", "")
        result["elementor_page_settings"] = meta.get("_elementor_page_settings", {})
        el_raw = meta.get("_elementor_data", "")
        if el_raw:
            try:
                el_tree = json.loads(el_raw)
                result["elementor_widgets"] = summarize_elementor_widgets(el_tree)
            except Exception as exc:
                result["elementor_parse_error"] = str(exc)

    return result


def audit_site() -> Dict[str, Any]:
    pages = list_content("pages")["items"]
    findings: List[Dict[str, Any]] = []
    audited: List[Dict[str, Any]] = []

    for p in pages:
        if p.get("status") != "publish":
            continue
        detail = inspect_item(int(p["id"]), "pages")
        text = detail.get("plain_text_excerpt", "")
        seo_desc = ((detail.get("seo") or {}).get("description") or "")
        combined = f"{detail['title']} {seo_desc} {text}"
        h1s = [h["text"] for h in detail.get("headings", []) if h["tag"] == "H1"]

        page_issues: List[str] = []
        if len(h1s) > 1:
            page_issues.append(f"Multiple H1 tags rendered ({len(h1s)}): {h1s}")
        if any(h.lower() in ("homev2", "home v2") for h in h1s):
            page_issues.append("Internal WordPress title 'Homev2' is visible as an <h1> (set Elementor hide_title='yes').")
        if re.search(r"\binstant\s+ai\b|\bai[- ]guided\b|\bsmart\s+ai\b", combined, re.I):
            page_issues.append("Contains legacy 'AI-guided / Instant AI' claim — update to match V1 product truth.")
        if re.search(r"\bbjcp\b|\bcicerone\b", combined, re.I) and "legal" not in (p.get("slug") or ""):
            page_issues.append("Mentions third-party certification trademark (BJCP/Cicerone) — verify compliance/disclaimer.")
        if "/index.php/" in (p.get("link") or ""):
            page_issues.append(f"Permalink contains '/index.php/': {p.get('link')}")
        if not re.search(r"brewfather|beersmith", combined, re.I) and int(p["id"]) == 858:
            page_issues.append("Homepage does not mention new V1 Brewfather 2-Way Sync or BeerSmith Import yet.")

        summary = {
            "id": p["id"],
            "title": detail["title"],
            "link": p["link"],
            "h1_tags": h1s,
            "seo_description": seo_desc,
            "issues": page_issues,
        }
        audited.append(summary)
        for iss in page_issues:
            findings.append({"page_id": p["id"], "title": detail["title"], "issue": iss})

    return {"pages_audited": len(audited), "total_issues": len(findings), "findings": findings, "pages": audited}


def clone_to_draft(
    source_id: int,
    content_type: str = "pages",
    new_title: str = "",
    hide_title: bool = True,
    text_replacements: Optional[Dict[str, str]] = None,
) -> Dict[str, Any]:
    if not _auth_header():
        raise RuntimeError("Authentication required to create drafts. Run `save-auth` with an Application Password first.")
    ctype = "pages" if content_type.lower().startswith("page") else "posts"
    src = wp_request(f"/wp-json/wp/v2/{ctype}/{source_id}", params={"context": "edit"}, use_auth=True)

    orig_title = (src.get("title") or {}).get("raw") or strip_tags((src.get("title") or {}).get("rendered", "Untitled"))
    draft_title = new_title.strip() or f"[DRAFT] {orig_title}"
    src_meta = src.get("meta") or {}
    new_meta: Dict[str, Any] = {}

    for k in ("_elementor_edit_mode", "_elementor_template_type", "_elementor_data", "_elementor_page_settings"):
        if k in src_meta and src_meta[k] not in (None, ""):
            new_meta[k] = src_meta[k]

    replaced_count = 0
    if text_replacements and new_meta.get("_elementor_data"):
        el_tree = json.loads(new_meta["_elementor_data"])
        el_tree, replaced_count = replace_text_in_elementor_tree(el_tree, text_replacements)
        new_meta["_elementor_data"] = json.dumps(el_tree, ensure_ascii=False)

    if hide_title:
        ps = new_meta.get("_elementor_page_settings")
        if not isinstance(ps, dict):
            ps = {}
        ps["hide_title"] = "yes"
        new_meta["_elementor_page_settings"] = ps

    raw_content = (src.get("content") or {}).get("raw", "")
    if text_replacements and raw_content:
        for old, new in text_replacements.items():
            raw_content = raw_content.replace(old, new)

    body: Dict[str, Any] = {
        "title": draft_title,
        "content": raw_content,
        "status": "draft",  # HARD DRAFT LOCK
        "template": src.get("template") or "",
    }
    if new_meta:
        body["meta"] = new_meta

    created = wp_request(f"/wp-json/wp/v2/{ctype}", method="POST", json_body=body, use_auth=True)
    sec = load_secrets()
    new_id = created.get("id")
    return {
        "ok": True,
        "source_id": source_id,
        "draft_id": new_id,
        "status": created.get("status"),
        "title": draft_title,
        "elementor_replacements_applied": replaced_count,
        "wp_preview_url": f"{sec['site_url']}/?page_id={new_id}&preview=true",
        "elementor_editor_url": f"{sec['site_url']}/wp-admin/post.php?post={new_id}&action=elementor",
    }


def save_draft(
    content_type: str = "pages",
    item_id: Optional[int] = None,
    title: Optional[str] = None,
    content: Optional[str] = None,
    excerpt: Optional[str] = None,
    slug: Optional[str] = None,
    hide_title: Optional[bool] = None,
    text_replacements: Optional[Dict[str, str]] = None,
    publish_live: bool = False,
    confirm_live_publish: bool = False,
) -> Dict[str, Any]:
    if not _auth_header():
        raise RuntimeError("Authentication required. Configure ~/.gemini/config/.wp_site_secrets.json first.")
    ctype = "pages" if content_type.lower().startswith("page") else "posts"

    if publish_live and not confirm_live_publish:
        raise RuntimeError(
            "SAFETY GATE BLOCKED: Refusing to publish live without explicit user approval (`confirm_live_publish=True`)."
        )

    existing: Optional[Dict[str, Any]] = None
    if item_id is not None:
        existing = wp_request(f"/wp-json/wp/v2/{ctype}/{item_id}", params={"context": "edit"}, use_auth=True)
        if existing.get("status") == "publish" and not confirm_live_publish:
            raise RuntimeError(
                f"SAFETY GATE BLOCKED: Item #{item_id} is currently LIVE (`status='publish'`). "
                f"Use `clone_to_draft` to stage a safe draft copy first, or pass `confirm_live_publish=True` after explicit approval."
            )

    target_status = "publish" if (publish_live and confirm_live_publish) else "draft"
    body: Dict[str, Any] = {"status": target_status}
    if title is not None:
        body["title"] = title
    if content is not None:
        body["content"] = content
    if excerpt is not None:
        body["excerpt"] = excerpt
    if slug is not None:
        body["slug"] = slug

    meta_updates: Dict[str, Any] = {}
    if existing:
        ex_meta = existing.get("meta") or {}
        if text_replacements and ex_meta.get("_elementor_data"):
            el_tree = json.loads(ex_meta["_elementor_data"])
            el_tree, _ = replace_text_in_elementor_tree(el_tree, text_replacements)
            meta_updates["_elementor_data"] = json.dumps(el_tree, ensure_ascii=False)
        if hide_title is not None:
            ps = ex_meta.get("_elementor_page_settings")
            if not isinstance(ps, dict):
                ps = {}
            ps["hide_title"] = "yes" if hide_title else "no"
            meta_updates["_elementor_page_settings"] = ps
    elif hide_title is not None:
        meta_updates["_elementor_page_settings"] = {"hide_title": "yes" if hide_title else "no"}

    if meta_updates:
        body["meta"] = meta_updates

    endpoint = f"/wp-json/wp/v2/{ctype}/{item_id}" if item_id else f"/wp-json/wp/v2/{ctype}"
    saved = wp_request(endpoint, method="POST", json_body=body, use_auth=True)
    sec = load_secrets()
    sid = saved.get("id")
    return {
        "ok": True,
        "id": sid,
        "status": saved.get("status"),
        "link": saved.get("link"),
        "preview_url": f"{sec['site_url']}/?p={sid}&preview=true",
        "wp_admin_edit_url": f"{sec['site_url']}/wp-admin/post.php?post={sid}&action=edit",
    }


def upload_media(file_path: str, title: str = "", alt_text: str = "") -> Dict[str, Any]:
    if not _auth_header():
        raise RuntimeError("Authentication required to upload media.")
    p = Path(os.path.expanduser(file_path)).resolve()
    if not p.is_file():
        raise FileNotFoundError(f"Media file not found: {p}")
    mime, _ = mimetypes.guess_type(str(p))
    mime = mime or "application/octet-stream"
    raw = p.read_bytes()
    headers = {
        "Content-Type": mime,
        "Content-Disposition": f'attachment; filename="{p.name}"',
    }
    uploaded = wp_request("/wp-json/wp/v2/media", method="POST", raw_body=raw, extra_headers=headers, use_auth=True, timeout=120)
    mid = uploaded.get("id")
    if mid and (title or alt_text):
        meta_patch: Dict[str, Any] = {}
        if title:
            meta_patch["title"] = title
        if alt_text:
            meta_patch["alt_text"] = alt_text
        uploaded = wp_request(f"/wp-json/wp/v2/media/{mid}", method="POST", json_body=meta_patch, use_auth=True)
    return {
        "ok": True,
        "media_id": mid,
        "source_url": uploaded.get("source_url"),
        "mime_type": uploaded.get("mime_type"),
    }


def call_remote_mcp(
    server: str = "wp",
    rpc_method: str = "tools/list",
    rpc_params: Optional[Dict[str, Any]] = None,
) -> Any:
    if not _auth_header():
        raise RuntimeError("Authentication required for WordPress / Elementor remote MCP endpoints.")
    route_map = {
        "wp": "/wp-json/mcp/mcp-adapter-default-server",
        "elementor": "/wp-json/elementor/mcp",
        "angie": "/wp-json/mcp/angie",
    }
    ep = route_map.get(server, server)
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": rpc_method,
        "params": rpc_params or {},
    }
    return wp_request(ep, method="POST", json_body=payload, use_auth=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Beer Judge Mobile WordPress Read/Draft CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Check public REST API + authenticated user status")

    p_save_auth = sub.add_parser("save-auth", help="Save WordPress Application Password locally (0600)")
    p_save_auth.add_argument("--username", required=True)
    p_save_auth.add_argument("--app-password", required=True)
    p_save_auth.add_argument("--site-url", default=DEFAULT_SITE_URL)

    p_list = sub.add_parser("list", help="List pages or posts")
    p_list.add_argument("--type", default="pages", choices=["pages", "posts"])
    p_list.add_argument("--status", default="any")

    p_insp = sub.add_parser("inspect", help="Inspect a page or post by ID")
    p_insp.add_argument("--id", type=int, required=True)
    p_insp.add_argument("--type", default="pages", choices=["pages", "posts"])

    sub.add_parser("audit", help="Audit all published pages for SEO, H1s, and BJM product-truth guardrails")

    p_clone = sub.add_parser("clone-draft", help="Clone any live page/post (incl. Elementor JSON) into a safe Draft")
    p_clone.add_argument("--id", type=int, required=True)
    p_clone.add_argument("--type", default="pages", choices=["pages", "posts"])
    p_clone.add_argument("--title", default="")
    p_clone.add_argument("--hide-title", action="store_true")

    args = parser.parse_args()
    if args.cmd == "status":
        res = auth_status()
    elif args.cmd == "save-auth":
        res = save_secrets(args.username, args.app_password, args.site_url)
    elif args.cmd == "list":
        res = list_content(args.type, args.status)
    elif args.cmd == "inspect":
        res = inspect_item(args.id, args.type)
    elif args.cmd == "audit":
        res = audit_site()
    elif args.cmd == "clone-draft":
        res = clone_to_draft(args.id, args.type, new_title=args.title, hide_title=args.hide_title)
    else:
        raise ValueError(f"Unknown command: {args.cmd}")

    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
