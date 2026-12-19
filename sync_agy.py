#!/usr/bin/env python3
"""
Portable Antigravity (AGY) Global Config, Plugins & Master Knowledge Sync Utility
Repository: https://github.com/bsookying/agy-workspace

Synchronizes across macOS, Linux/WSL, and Windows:
  1. ~/.gemini/config/GEMINI.md          <-> ~/agy-workspace/gemini-config/GEMINI.md
  2. ~/.gemini/config/skills/            <-> ~/agy-workspace/gemini-config/skills/
  3. ~/.gemini/config/mcp_config.json    <-> ~/agy-workspace/gemini-config/mcp_config.template.json
     (Automatically sanitizes local $HOME paths as {{HOME}}, extracts/injects
      Authorization & API-key secrets via local gitignored ~/.gemini/config/.mcp_secrets.json,
      and auto-disables servers locally when host-specific secrets or binaries are absent.)
  4. ~/knowledge/                        <-> ~/agy-workspace/knowledge/
     (Master index.md, log.md, model_usage_log.md, playbooks/, and scripts/)
  5. Optional plugin bootstrap (`plugins` action): installs RevenueCat AI Toolkit
     (`revenuecat` + `revenuecat-play-billing`) and deduplicates the Stitch MCP manifest.

Usage:
  python ~/knowledge/scripts/sync_agy.py push [-m "Commit message"]
  python ~/knowledge/scripts/sync_agy.py pull [--with-plugins]
  python ~/knowledge/scripts/sync_agy.py plugins
  python ~/knowledge/scripts/sync_agy.py status
"""

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HOME = Path.home()
GEMINI_CONFIG_DIR = HOME / ".gemini" / "config"
PLUGINS_DIR = GEMINI_CONFIG_DIR / "plugins"
MCP_SECRETS_FILE = GEMINI_CONFIG_DIR / ".mcp_secrets.json"
KNOWLEDGE_DIR = HOME / "knowledge"
SYNC_REPO_DIR = HOME / "agy-workspace"
GITHUB_REPO = "bsookying/agy-workspace"
CUSTOM_PLUGINS = ("yt-production-studio",)

SECRET_KEY_RE = re.compile(r"(key|token|secret|auth|password)", re.IGNORECASE)


def run_cmd(cmd, cwd=None, check=True, capture=True):
    """Run a command with GH_TOKEN stripped so `gh` uses the bsookying keyring account."""
    env = os.environ.copy()
    env.pop("GH_TOKEN", None)
    env.pop("GITHUB_TOKEN", None)
    return subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        env=env,
        check=check,
        capture_output=capture,
        text=True,
    )


def configure_git_credentials():
    """Configure cross-platform GitHub CLI git credential helper and fallback git identity."""
    if os.name == "nt":
        # Remove any Unix-only `!env -u ...` helper if cloned from POSIX config and configure Windows helper
        run_cmd(
            ["git", "config", "--unset-all", "credential.https://github.com.helper"],
            cwd=SYNC_REPO_DIR,
            check=False,
        )
        run_cmd(["gh", "auth", "setup-git"], cwd=SYNC_REPO_DIR, check=False)
    else:
        run_cmd(
            [
                "git",
                "config",
                "credential.https://github.com.helper",
                "!env -u GH_TOKEN -u GITHUB_TOKEN gh auth git-credential",
            ],
            cwd=SYNC_REPO_DIR,
            check=False,
        )

    # Ensure repo-local git author exists on fresh machines where global user.name/email aren't set yet
    name_res = run_cmd(["git", "config", "user.name"], cwd=SYNC_REPO_DIR, check=False)
    if not name_res.stdout.strip():
        run_cmd(["git", "config", "user.name", "bsookying"], cwd=SYNC_REPO_DIR, check=False)
    email_res = run_cmd(["git", "config", "user.email"], cwd=SYNC_REPO_DIR, check=False)
    if not email_res.stdout.strip():
        run_cmd(["git", "config", "user.email", "bensookying@gmail.com"], cwd=SYNC_REPO_DIR, check=False)


def ensure_repo_initialized():
    """Ensure ~/agy-workspace exists and is connected to github.com/bsookying/agy-workspace."""
    if (SYNC_REPO_DIR / ".git").exists():
        configure_git_credentials()
        return

    res = run_cmd(["gh", "repo", "view", GITHUB_REPO, "--json", "name"], check=False)
    if res.returncode == 0:
        print(f"Cloning existing private repository {GITHUB_REPO} -> {SYNC_REPO_DIR} ...")
        run_cmd(["gh", "repo", "clone", GITHUB_REPO, str(SYNC_REPO_DIR)])
    else:
        print(f"Creating private repository {GITHUB_REPO} on GitHub ...")
        SYNC_REPO_DIR.mkdir(parents=True, exist_ok=True)
        run_cmd(["git", "init", "-b", "main"], cwd=SYNC_REPO_DIR)
        run_cmd(
            [
                "gh",
                "repo",
                "create",
                GITHUB_REPO,
                "--private",
                "--source",
                str(SYNC_REPO_DIR),
                "--remote",
                "origin",
                "--description",
                "Portable Antigravity (AGY) Global Rules, Skills, Quota Monitor & Master Knowledge Catalog",
            ],
            cwd=SYNC_REPO_DIR,
        )

    configure_git_credentials()


def _normalize_identifier(text: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "_", text.upper()).strip("_")


def _has_unresolved_placeholder(srv_cfg: dict) -> bool:
    for section in ("headers", "env"):
        mapping = srv_cfg.get(section) or {}
        for val in mapping.values():
            if isinstance(val, str) and "{{MCP_" in val:
                return True
    return False


def _missing_local_command_binary(srv_cfg: dict) -> bool:
    cmd = srv_cfg.get("command")
    if not cmd or not isinstance(cmd, str):
        return False
    if "/" in cmd or "\\" in cmd:
        resolved = cmd.replace("{{HOME}}", HOME.as_posix())
        return not Path(resolved).exists()
    return False


def sanitize_mcp_config_to_template(mcp_path: Path, template_path: Path):
    """Read ~/.gemini/config/mcp_config.json, store secrets in .mcp_secrets.json, and write portable template."""
    if not mcp_path.exists():
        return

    raw_data = json.loads(mcp_path.read_text(encoding="utf-8"))
    prev_template = {}
    if template_path.exists():
        try:
            prev_template = json.loads(template_path.read_text(encoding="utf-8")).get("mcpServers", {})
        except Exception:
            prev_template = {}

    secrets = {}
    if MCP_SECRETS_FILE.exists():
        try:
            secrets = json.loads(MCP_SECRETS_FILE.read_text(encoding="utf-8"))
        except Exception:
            secrets = {}

    servers = raw_data.get("mcpServers", {})
    for srv_name, srv_cfg in servers.items():
        srv_norm = _normalize_identifier(srv_name)

        # 1. Sanitize sensitive HTTP headers (Authorization, X-Goog-Api-Key, etc.)
        headers = srv_cfg.get("headers") or {}
        for hdr_name, val in list(headers.items()):
            if not isinstance(val, str):
                continue
            if hdr_name.lower() == "authorization" or SECRET_KEY_RE.search(hdr_name):
                if not val.startswith("{{"):
                    if hdr_name.lower() == "authorization":
                        placeholder_key = f"MCP_AUTH_{srv_norm}"
                    else:
                        hdr_norm = _normalize_identifier(hdr_name)
                        placeholder_key = f"MCP_HEADER_{srv_norm}_{hdr_norm}"
                    secrets[placeholder_key] = val
                    headers[hdr_name] = f"{{{{{placeholder_key}}}}}"

        # 2. Sanitize sensitive env vars (API keys / tokens, excluding file paths)
        env_map = srv_cfg.get("env") or {}
        for env_key, val in list(env_map.items()):
            if not isinstance(val, str):
                continue
            if SECRET_KEY_RE.search(env_key) and not val.startswith("{{"):
                placeholder_key = f"MCP_ENV_{srv_norm}_{_normalize_identifier(env_key)}"
                secrets[placeholder_key] = val
                env_map[env_key] = f"{{{{{placeholder_key}}}}}"

        # 3. Preserve portable enabled state if server was only auto-disabled locally due to missing host secret/binary
        if srv_cfg.get("disabled") is True:
            if _has_unresolved_placeholder(srv_cfg) or _missing_local_command_binary(srv_cfg):
                prev_srv = prev_template.get(srv_name, {})
                if prev_srv.get("disabled", False) is False:
                    srv_cfg["disabled"] = False

    if secrets:
        MCP_SECRETS_FILE.write_text(json.dumps(secrets, indent=2) + "\n", encoding="utf-8")
        try:
            os.chmod(MCP_SECRETS_FILE, 0o600)
        except Exception:
            pass

    serialized = json.dumps(raw_data, indent=2)
    # Replace both Windows JSON-escaped backslashes, POSIX forward-slash $HOME, and native $HOME
    home_posix = HOME.as_posix()
    home_json_escaped = json.dumps(str(HOME))[1:-1]
    serialized = serialized.replace(home_json_escaped + "\\\\", "{{HOME}}/")
    serialized = serialized.replace(home_json_escaped, "{{HOME}}")
    serialized = serialized.replace(home_posix, "{{HOME}}")
    serialized = serialized.replace(str(HOME), "{{HOME}}")

    template_path.parent.mkdir(parents=True, exist_ok=True)
    template_path.write_text(serialized + "\n", encoding="utf-8")


def _normalize_server_for_posix(srv_name: str, srv_cfg: dict, home_posix: str, py3_bin: str) -> None:
    """Translate Windows-specific Python/venv paths to POSIX equivalents on macOS/Linux."""
    cmd = srv_cfg.get("command")
    if not isinstance(cmd, str):
        return
    if srv_name == "mcp-yt-studio":
        if cmd.lower().endswith("python.exe") or "\\" in cmd:
            srv_cfg["command"] = py3_bin
        args = srv_cfg.get("args")
        if isinstance(args, list):
            srv_cfg["args"] = [a.replace("\\", "/") if isinstance(a, str) else a for a in args]
    elif srv_name == "youtube-studio-mcp":
        norm_cmd = cmd.replace("\\", "/")
        if norm_cmd.endswith(".exe") or "/Scripts/" in norm_cmd:
            srv_cfg["command"] = f"{home_posix}/.gemini/mcp-venvs/youtube-studio/bin/youtube-studio-mcp"


def hydrate_mcp_template_to_local(template_path: Path, mcp_path: Path):
    """Render mcp_config.template.json into ~/.gemini/config/mcp_config.json for the current machine."""
    if not template_path.exists():
        return

    text = template_path.read_text(encoding="utf-8")
    text = text.replace("{{HOME}}", HOME.as_posix())

    secrets = {}
    if MCP_SECRETS_FILE.exists():
        try:
            secrets = json.loads(MCP_SECRETS_FILE.read_text(encoding="utf-8"))
        except Exception:
            secrets = {}

    for key, val in secrets.items():
        text = text.replace(f"{{{{{key}}}}}", json.dumps(val)[1:-1])

    data = json.loads(text)
    py3_bin = shutil.which("python3") or "python3"
    home_posix = HOME.as_posix()
    for srv_name, srv_cfg in data.get("mcpServers", {}).items():
        if os.name != "nt":
            _normalize_server_for_posix(srv_name, srv_cfg, home_posix, py3_bin)
        if _has_unresolved_placeholder(srv_cfg) or _missing_local_command_binary(srv_cfg):
            srv_cfg["disabled"] = True

    mcp_path.parent.mkdir(parents=True, exist_ok=True)
    mcp_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def deduplicate_stitch_plugin():
    """Ensure Stitch plugin only exposes its skill/command and does not duplicate the authenticated stitch MCP server."""
    stitch_dir = PLUGINS_DIR / "Stitch"
    if not stitch_dir.exists():
        return
    dup_mcp = stitch_dir / "mcp_config.json"
    if dup_mcp.exists():
        dup_mcp.unlink()
        print("✓ Removed duplicate Stitch plugin mcp_config.json")
    ext_json = stitch_dir / "gemini-extension.json"
    if ext_json.exists():
        try:
            ext_data = json.loads(ext_json.read_text(encoding="utf-8"))
            if "mcpServers" in ext_data:
                ext_data.pop("mcpServers", None)
                ext_json.write_text(json.dumps(ext_data, indent=2) + "\n", encoding="utf-8")
                print("✓ Cleaned duplicate mcpServers block from Stitch/gemini-extension.json")
        except Exception:
            pass
    stale_cache = HOME / ".gemini" / "antigravity-cli" / "mcp" / "Stitch_stitch"
    if stale_cache.exists():
        shutil.rmtree(stale_cache, ignore_errors=True)


def cmd_plugins():
    """Bootstrap recommended Antigravity plugins (RevenueCat AI Toolkit) and deduplicate Stitch."""
    deduplicate_stitch_plugin()
    agy_bin = shutil.which("agy")
    if not agy_bin:
        print("! `agy` CLI not found on PATH; skipping plugin install.")
        return

    needed = []
    for pkg in ("revenuecat", "revenuecat-play-billing"):
        if not (PLUGINS_DIR / pkg / "plugin.json").exists():
            needed.append(pkg)

    if not needed:
        print("✓ RevenueCat AI Toolkit plugins (`revenuecat`, `revenuecat-play-billing`) are already installed.")
        return

    with tempfile.TemporaryDirectory(prefix="agy-rc-toolkit-") as tmp:
        print("Cloning RevenueCat/ai-toolkit to install missing plugins ...")
        run_cmd(["git", "clone", "--depth", "1", "https://github.com/RevenueCat/ai-toolkit.git", tmp])
        for pkg in needed:
            pkg_path = Path(tmp) / pkg
            if pkg_path.exists():
                res = run_cmd([agy_bin, "plugin", "install", str(pkg_path)], check=False)
                print(res.stdout or res.stderr)


def write_repo_readme():
    """Maintain a clean cross-platform README.md and root sync_agy.py entrypoint in ~/agy-workspace."""
    readme_path = SYNC_REPO_DIR / "README.md"
    content = """# Portable Antigravity (AGY) Global Workspace (`bsookying/agy-workspace`)

Private cross-machine synchronization repository (**macOS**, **Windows**, & **Linux/WSL**) for **Antigravity (AGY)** global rules, custom skills, MCP servers, plugins, calibrated quota/credit tracking, and the Master OKF v0.2 Workspace Catalog.

## What Is Synced
| Portable Repo Path | Local Machine Path | Purpose |
| :--- | :--- | :--- |
| `gemini-config/GEMINI.md` | `~/.gemini/config/GEMINI.md` | Global Agent Rules, OKF v0.2 standard, Smart Model Routing & Dual-Pool Quota rules |
| `gemini-config/skills/` | `~/.gemini/config/skills/` | Global custom skills (`okf`, `flutter`, `android-studio`, `mobile-uiux`, `youtube-manager`) |
| `gemini-config/mcp_config.template.json` | `~/.gemini/config/mcp_config.json` | Sanitized cross-platform MCP stack (`{{HOME}}` & `.mcp_secrets.json` placeholders) |
| `knowledge/index.md` | `~/knowledge/index.md` | Master Workspace Portfolio Catalog (active projects, branches, tech stacks) |
| `knowledge/playbooks/` | `~/knowledge/playbooks/` | Cross-platform setup & operations playbooks (including AGY Plugins & MCP Setup) |
| `knowledge/log.md` | `~/knowledge/log.md` | Cross-project session handover & architectural changelog |
| `knowledge/model_usage_log.md` | `~/knowledge/model_usage_log.md` | Live 5-Hour & Weekly Quota Dashboard & Credit Ledger |
| `knowledge/scripts/` | `~/knowledge/scripts/` | `log_model_usage.py`, `quota_budget_config.json`, and `sync_agy.py` |

---

## Configured MCP Servers & Plugins

| Integration | Type | Endpoint / Command | Purpose |
| :--- | :--- | :--- | :--- |
| **`dart-flutter`** | MCP (`stdio`) | `dart mcp-server` | Live Dart Analyzer, `dart fix`/`format`, `pub.dev`, hot reload, widget tree & runtime errors |
| **`supabase`** | MCP (`http`) | `https://mcp.supabase.com/mcp` | OAuth 2.1 live Postgres schema, RLS policies, SQL queries & Edge Functions |
| **`revenuecat`** | MCP (`http`) + Plugins | `https://mcp.revenuecat.ai/mcp` | OAuth entitlements, offerings, paywalls, metrics + `revenuecat` (26 skills) & `revenuecat-play-billing` (20 skills) |
| **`chrome-devtools`** | MCP (`stdio`) | `npx -y chrome-devtools-mcp@latest` | Live browser DOM/CSS inspection, console logs & local HTML/web verification |
| **`stitch`** | MCP (`http`) + Skill | `https://stitch.googleapis.com/mcp` | AI UI/UX screen generation & design systems (deduplicated; key in `.mcp_secrets.json`) |
| **`mcp-lambdatest`** | MCP (`http`) | `https://mcp.lambdatest.com/mcp` | Cloud QA orchestration (auto-enabled when `MCP_AUTH_MCP_LAMBDATEST` is in `.mcp_secrets.json`) |
| **`mcp-adb`** | MCP (`stdio`) | `{{HOME}}/.gemini/mcp-venvs/adb/...` | Android emulator ADB bridge (auto-enabled on hosts with local ADB MCP venv) |

Full setup, OAuth onboarding, and troubleshooting details live in [`knowledge/playbooks/agy_plugins_and_mcp_setup.md`](knowledge/playbooks/agy_plugins_and_mcp_setup.md).

---

## Quick Start on a New System

### macOS / Linux / WSL
```bash
env -u GH_TOKEN gh auth login
env -u GH_TOKEN gh repo clone bsookying/agy-workspace ~/agy-workspace
python3 ~/agy-workspace/sync_agy.py pull --with-plugins
```

### Windows (PowerShell)
```powershell
gh auth login
gh auth setup-git
gh repo clone bsookying/agy-workspace "$HOME\\agy-workspace"
python "$HOME\\agy-workspace\\sync_agy.py" pull --with-plugins
```

*(Optional)* Copy `~/.gemini/config/.mcp_secrets.json` (`MCP_HEADER_STITCH_X_GOOG_API_KEY`, `MCP_AUTH_MCP_LAMBDATEST`, etc.) to the new machine and re-run `sync_agy.py pull` to auto-enable secret-backed servers.

---

## Everyday Commands

- **Push local global settings & knowledge updates to GitHub** (automatically triggered on `/update` and `/wrapup`):
  ```bash
  python ~/knowledge/scripts/sync_agy.py push
  ```
- **Pull latest global settings & knowledge when switching systems**:
  ```bash
  python ~/knowledge/scripts/sync_agy.py pull
  ```
- **Install/verify recommended plugins (`RevenueCat/ai-toolkit`) & Stitch deduplication**:
  ```bash
  python ~/knowledge/scripts/sync_agy.py plugins
  ```
- **Check sync status**:
  ```bash
  python ~/knowledge/scripts/sync_agy.py status
  ```
*(Use `python3` on macOS/Linux or `python` on Windows.)*
"""
    readme_path.write_text(content, encoding="utf-8")

    gitignore_path = SYNC_REPO_DIR / ".gitignore"
    gitignore_path.write_text(
        ".DS_Store\nThumbs.db\n__pycache__/\n*.pyc\n.env*\n.mcp_secrets.json\n",
        encoding="utf-8",
    )


def copy_local_to_repo():
    """Copy ~/.gemini/config/* and ~/knowledge/* into ~/agy-workspace."""
    deduplicate_stitch_plugin()
    gemini_dst = SYNC_REPO_DIR / "gemini-config"
    gemini_dst.mkdir(parents=True, exist_ok=True)

    # 1. GEMINI.md
    src_gemini_md = GEMINI_CONFIG_DIR / "GEMINI.md"
    if src_gemini_md.exists():
        shutil.copy2(src_gemini_md, gemini_dst / "GEMINI.md")

    # 2. skills/ (non-destructive merge so host-created skills join shared bundle)
    src_skills = GEMINI_CONFIG_DIR / "skills"
    dst_skills = gemini_dst / "skills"
    if src_skills.exists():
        dst_skills.mkdir(parents=True, exist_ok=True)
        for skill_dir in src_skills.iterdir():
            if skill_dir.is_dir():
                target = dst_skills / skill_dir.name
                if target.exists():
                    shutil.rmtree(target)
                shutil.copytree(
                    skill_dir,
                    target,
                    ignore=shutil.ignore_patterns(".DS_Store", "Thumbs.db", "__pycache__"),
                )

    # 2b. custom-plugins/ (e.g. yt-production-studio)
    custom_dst = gemini_dst / "custom-plugins"
    custom_dst.mkdir(parents=True, exist_ok=True)
    for plugin_name in CUSTOM_PLUGINS:
        src_plug = PLUGINS_DIR / plugin_name
        if src_plug.is_dir():
            dst_plug = custom_dst / plugin_name
            if dst_plug.exists():
                shutil.rmtree(dst_plug)
            shutil.copytree(
                src_plug,
                dst_plug,
                ignore=shutil.ignore_patterns(".DS_Store", "Thumbs.db", "__pycache__", "*.pyc", "*secret*", "*token*"),
            )

    # 3. mcp_config.json -> sanitized mcp_config.template.json
    sanitize_mcp_config_to_template(
        GEMINI_CONFIG_DIR / "mcp_config.json",
        gemini_dst / "mcp_config.template.json",
    )

    # 4. ~/knowledge/ -> ~/agy-workspace/knowledge/
    dst_knowledge = SYNC_REPO_DIR / "knowledge"
    if KNOWLEDGE_DIR.exists():
        if dst_knowledge.exists():
            shutil.rmtree(dst_knowledge)
        shutil.copytree(
            KNOWLEDGE_DIR,
            dst_knowledge,
            ignore=shutil.ignore_patterns(".DS_Store", "Thumbs.db", "__pycache__", "*.pyc"),
        )

    # 5. Keep root copy of sync_agy.py for 1-command bootstrap on a new machine
    self_path = KNOWLEDGE_DIR / "scripts" / "sync_agy.py"
    if self_path.exists():
        shutil.copy2(self_path, SYNC_REPO_DIR / "sync_agy.py")

    write_repo_readme()


def copy_repo_to_local():
    """Copy ~/agy-workspace contents into ~/.gemini/config/ and ~/knowledge/."""
    gemini_src = SYNC_REPO_DIR / "gemini-config"
    GEMINI_CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    KNOWLEDGE_DIR.mkdir(parents=True, exist_ok=True)

    # 1. GEMINI.md
    if (gemini_src / "GEMINI.md").exists():
        shutil.copy2(gemini_src / "GEMINI.md", GEMINI_CONFIG_DIR / "GEMINI.md")

    # 2. skills/ (non-destructive merge so existing local skills are preserved)
    src_skills = gemini_src / "skills"
    dst_skills = GEMINI_CONFIG_DIR / "skills"
    if src_skills.exists():
        dst_skills.mkdir(parents=True, exist_ok=True)
        for skill_dir in src_skills.iterdir():
            if skill_dir.is_dir():
                target = dst_skills / skill_dir.name
                if target.exists():
                    shutil.rmtree(target)
                shutil.copytree(skill_dir, target)

    # 2b. custom-plugins/ -> ~/.gemini/config/plugins/
    custom_src = gemini_src / "custom-plugins"
    if custom_src.is_dir():
        PLUGINS_DIR.mkdir(parents=True, exist_ok=True)
        for plugin_name in CUSTOM_PLUGINS:
            src_plug = custom_src / plugin_name
            if src_plug.is_dir():
                dst_plug = PLUGINS_DIR / plugin_name
                if dst_plug.exists():
                    shutil.rmtree(dst_plug)
                shutil.copytree(
                    src_plug,
                    dst_plug,
                    ignore=shutil.ignore_patterns(".DS_Store", "Thumbs.db", "__pycache__", "*.pyc", "*secret*", "*token*"),
                )

    # 3. mcp_config.template.json -> hydrated ~/.gemini/config/mcp_config.json
    hydrate_mcp_template_to_local(
        gemini_src / "mcp_config.template.json",
        GEMINI_CONFIG_DIR / "mcp_config.json",
    )

    # 4. knowledge/ -> ~/knowledge/
    src_knowledge = SYNC_REPO_DIR / "knowledge"
    if src_knowledge.exists():
        for item in src_knowledge.iterdir():
            target = KNOWLEDGE_DIR / item.name
            if item.is_dir():
                if target.exists():
                    shutil.rmtree(target)
                shutil.copytree(item, target)
            else:
                shutil.copy2(item, target)

    deduplicate_stitch_plugin()


def pull_remote_main(allow_missing_remote_branch: bool = False):
    """Pull origin/main with --rebase and abort immediately on git/network/conflict errors."""
    res = run_cmd(["git", "pull", "--rebase", "origin", "main"], cwd=SYNC_REPO_DIR, check=False)
    if res.returncode == 0:
        return
    err_text = (res.stderr or res.stdout or "").strip()
    if allow_missing_remote_branch and "couldn't find remote ref main" in err_text.lower():
        return
    print(
        f"✗ `git pull --rebase origin main` failed in {SYNC_REPO_DIR} (exit {res.returncode}):\n{err_text}",
        file=sys.stderr,
    )
    sys.exit(res.returncode or 1)


def cmd_push(message: str = None):
    ensure_repo_initialized()
    pull_remote_main(allow_missing_remote_branch=True)
    copy_local_to_repo()

    run_cmd(["git", "add", "-A"], cwd=SYNC_REPO_DIR)
    status = run_cmd(["git", "status", "--porcelain"], cwd=SYNC_REPO_DIR)
    if not status.stdout.strip():
        print("✓ Portable AGY workspace is already up-to-date with github.com/bsookying/agy-workspace.")
        return

    now_str = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    commit_msg = message or f"Sync portable AGY config, skills, quota log & knowledge ({now_str})"
    run_cmd(["git", "commit", "-m", commit_msg], cwd=SYNC_REPO_DIR)
    run_cmd(["git", "push", "-u", "origin", "main"], cwd=SYNC_REPO_DIR)
    head = run_cmd(["git", "rev-parse", "--short", "HEAD"], cwd=SYNC_REPO_DIR).stdout.strip()
    print(f"✓ Successfully synced and pushed to https://github.com/{GITHUB_REPO} ({head})")


def cmd_pull(skip_plugins: bool = False):
    ensure_repo_initialized()
    pull_remote_main(allow_missing_remote_branch=False)
    copy_repo_to_local()
    if not skip_plugins:
        cmd_plugins()
    head = run_cmd(["git", "rev-parse", "--short", "HEAD"], cwd=SYNC_REPO_DIR).stdout.strip()
    print(f"✓ Pulled https://github.com/{GITHUB_REPO} ({head}) and hydrated ~/.gemini/config/, plugins & ~/knowledge/")


def cmd_status():
    ensure_repo_initialized()
    copy_local_to_repo()
    status = run_cmd(["git", "status", "-s"], cwd=SYNC_REPO_DIR).stdout.strip()
    branch = run_cmd(["git", "status", "-b", "--porcelain=v1"], cwd=SYNC_REPO_DIR, check=False).stdout.splitlines()
    header = branch[0] if branch else "## main"
    print(f"Repo: https://github.com/{GITHUB_REPO} ({SYNC_REPO_DIR})")
    print(f"Branch: {header}")
    if status:
        print("Pending local changes:")
        print(status)
    else:
        print("Status: Clean & in sync with local ~/.gemini/config/ and ~/knowledge/")


def main():
    parser = argparse.ArgumentParser(description="Sync portable AGY global settings & knowledge with GitHub.")
    parser.add_argument("action", choices=["push", "pull", "plugins", "status"], nargs="?", default="status")
    parser.add_argument("-m", "--message", help="Custom git commit message for push", default=None)
    parser.add_argument(
        "--with-plugins",
        action="store_true",
        help="(Default behavior on pull) Ensure recommended plugins and Stitch deduplication are applied",
    )
    parser.add_argument(
        "--skip-plugins",
        action="store_true",
        help="Skip automatic plugin verification/install during pull",
    )
    args = parser.parse_args()

    if args.action == "push":
        cmd_push(args.message)
    elif args.action == "pull":
        cmd_pull(skip_plugins=args.skip_plugins)
    elif args.action == "plugins":
        cmd_plugins()
    else:
        cmd_status()


if __name__ == "__main__":
    main()
