#!/usr/bin/env python3
"""
Portable Antigravity (AGY) Global Config & Master Knowledge Sync Utility
Repository: https://github.com/bsookying/agy-workspace

Synchronizes:
  1. ~/.gemini/config/GEMINI.md          <-> ~/agy-workspace/gemini-config/GEMINI.md
  2. ~/.gemini/config/skills/            <-> ~/agy-workspace/gemini-config/skills/
  3. ~/.gemini/config/mcp_config.json    <-> ~/agy-workspace/gemini-config/mcp_config.template.json
     (Automatically sanitizes local $HOME paths as {{HOME}} and extracts/injects
      Authorization secrets via local gitignored ~/.gemini/config/.mcp_secrets.json)
  4. ~/knowledge/                        <-> ~/agy-workspace/knowledge/
     (Master index.md, log.md, model_usage_log.md, and scripts/)

Usage:
  python3 ~/knowledge/scripts/sync_agy.py push [-m "Commit message"]
  python3 ~/knowledge/scripts/sync_agy.py pull
  python3 ~/knowledge/scripts/sync_agy.py status
"""

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
GEMINI_CONFIG_DIR = HOME / ".gemini" / "config"
MCP_SECRETS_FILE = GEMINI_CONFIG_DIR / ".mcp_secrets.json"
KNOWLEDGE_DIR = HOME / "knowledge"
SYNC_REPO_DIR = HOME / "agy-workspace"
GITHUB_REPO = "bsookying/agy-workspace"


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


def ensure_repo_initialized():
    """Ensure ~/agy-workspace exists and is connected to github.com/bsookying/agy-workspace."""
    if (SYNC_REPO_DIR / ".git").exists():
        # Ensure git credential helper uses gh without GH_TOKEN override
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
        return

    # Check if remote repo exists on GitHub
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


def sanitize_mcp_config_to_template(mcp_path: Path, template_path: Path):
    """Read ~/.gemini/config/mcp_config.json, store secrets in .mcp_secrets.json, and write portable template."""
    if not mcp_path.exists():
        return

    raw_data = json.loads(mcp_path.read_text(encoding="utf-8"))
    secrets = {}
    if MCP_SECRETS_FILE.exists():
        try:
            secrets = json.loads(MCP_SECRETS_FILE.read_text(encoding="utf-8"))
        except Exception:
            secrets = {}

    servers = raw_data.get("mcpServers", {})
    for srv_name, srv_cfg in servers.items():
        headers = srv_cfg.get("headers", {})
        if "Authorization" in headers:
            val = headers["Authorization"]
            if not val.startswith("{{"):
                placeholder_key = f"MCP_AUTH_{srv_name.upper().replace('-', '_')}"
                secrets[placeholder_key] = val
                headers["Authorization"] = f"{{{{{placeholder_key}}}}}"

    if secrets:
        MCP_SECRETS_FILE.write_text(json.dumps(secrets, indent=2) + "\n", encoding="utf-8")
        os.chmod(MCP_SECRETS_FILE, 0o600)

    serialized = json.dumps(raw_data, indent=2)
    serialized = serialized.replace(str(HOME), "{{HOME}}")
    template_path.parent.mkdir(parents=True, exist_ok=True)
    template_path.write_text(serialized + "\n", encoding="utf-8")


def hydrate_mcp_template_to_local(template_path: Path, mcp_path: Path):
    """Render mcp_config.template.json into ~/.gemini/config/mcp_config.json for the current machine."""
    if not template_path.exists():
        return

    text = template_path.read_text(encoding="utf-8")
    text = text.replace("{{HOME}}", str(HOME))

    secrets = {}
    if MCP_SECRETS_FILE.exists():
        try:
            secrets = json.loads(MCP_SECRETS_FILE.read_text(encoding="utf-8"))
        except Exception:
            secrets = {}

    for key, val in secrets.items():
        text = text.replace(f"{{{{{key}}}}}", val)

    mcp_path.parent.mkdir(parents=True, exist_ok=True)
    mcp_path.write_text(text, encoding="utf-8")


def write_repo_readme():
    """Maintain a clean README.md and root sync_agy.py entrypoint in ~/agy-workspace."""
    readme_path = SYNC_REPO_DIR / "README.md"
    content = """# Portable Antigravity (AGY) Global Workspace (`bsookying/agy-workspace`)

Private cross-machine synchronization repository for **Antigravity (AGY)** global rules, skills, calibrated quota/credit tracking, and the Master OKF v0.2 Workspace Catalog.

## What Is Synced
| Portable Repo Path | Local Machine Path | Purpose |
| :--- | :--- | :--- |
| `gemini-config/GEMINI.md` | `~/.gemini/config/GEMINI.md` | Global Agent Rules, OKF v0.2 standard, Smart Model Routing & Dual-Pool Quota rules |
| `gemini-config/skills/` | `~/.gemini/config/skills/` | Global custom skills (`okf`, `flutter`, `android-studio`, `mobile-uiux`) |
| `gemini-config/mcp_config.template.json` | `~/.gemini/config/mcp_config.json` | Sanitized MCP configuration (`{{HOME}}` & local `.mcp_secrets.json` placeholders) |
| `knowledge/index.md` | `~/knowledge/index.md` | Master Workspace Portfolio Catalog (active projects, branches, tech stacks) |
| `knowledge/log.md` | `~/knowledge/log.md` | Cross-project session handover & architectural changelog |
| `knowledge/model_usage_log.md` | `~/knowledge/model_usage_log.md` | Live 5-Hour & Weekly Quota Dashboard & Credit Ledger |
| `knowledge/scripts/` | `~/knowledge/scripts/` | `log_model_usage.py`, `quota_budget_config.json`, and `sync_agy.py` |

---

## Quick Start on a New System (Mac / Linux / WSL)

1. Authenticate GitHub CLI to `bsookying`:
   ```bash
   env -u GH_TOKEN gh auth login
   ```
2. Clone and bootstrap in 2 commands:
   ```bash
   env -u GH_TOKEN gh repo clone bsookying/agy-workspace ~/agy-workspace
   python3 ~/agy-workspace/sync_agy.py pull
   ```
3. *(Optional)* If you use authenticated MCP servers (like `mcp-lambdatest`), copy `~/.gemini/config/.mcp_secrets.json` to the new machine and re-run `python3 ~/knowledge/scripts/sync_agy.py pull`.

---

## Everyday Commands

- **Push local global settings & knowledge updates to GitHub** (automatically triggered on `/update` and `/wrapup`):
  ```bash
  python3 ~/knowledge/scripts/sync_agy.py push
  ```
- **Pull latest global settings & knowledge when switching systems**:
  ```bash
  python3 ~/knowledge/scripts/sync_agy.py pull
  ```
- **Check sync status**:
  ```bash
  python3 ~/knowledge/scripts/sync_agy.py status
  ```
"""
    readme_path.write_text(content, encoding="utf-8")

    gitignore_path = SYNC_REPO_DIR / ".gitignore"
    gitignore_path.write_text(
        ".DS_Store\n__pycache__/\n*.pyc\n.env*\n.mcp_secrets.json\n",
        encoding="utf-8",
    )


def copy_local_to_repo():
    """Copy ~/.gemini/config/* and ~/knowledge/* into ~/agy-workspace."""
    gemini_dst = SYNC_REPO_DIR / "gemini-config"
    gemini_dst.mkdir(parents=True, exist_ok=True)

    # 1. GEMINI.md
    src_gemini_md = GEMINI_CONFIG_DIR / "GEMINI.md"
    if src_gemini_md.exists():
        shutil.copy2(src_gemini_md, gemini_dst / "GEMINI.md")

    # 2. skills/
    src_skills = GEMINI_CONFIG_DIR / "skills"
    dst_skills = gemini_dst / "skills"
    if src_skills.exists():
        if dst_skills.exists():
            shutil.rmtree(dst_skills)
        shutil.copytree(
            src_skills,
            dst_skills,
            ignore=shutil.ignore_patterns(".DS_Store", "__pycache__"),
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
            ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc"),
        )

    # 5. Also keep a root copy of sync_agy.py for 1-command bootstrap on a new machine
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

    # 2. skills/
    src_skills = gemini_src / "skills"
    dst_skills = GEMINI_CONFIG_DIR / "skills"
    if src_skills.exists():
        for skill_dir in src_skills.iterdir():
            if skill_dir.is_dir():
                target = dst_skills / skill_dir.name
                if target.exists():
                    shutil.rmtree(target)
                shutil.copytree(skill_dir, target)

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


def cmd_push(message: str = None):
    ensure_repo_initialized()
    # Pull --rebase first if remote main exists
    run_cmd(["git", "pull", "--rebase", "origin", "main"], cwd=SYNC_REPO_DIR, check=False)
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


def cmd_pull():
    ensure_repo_initialized()
    run_cmd(["git", "pull", "--rebase", "origin", "main"], cwd=SYNC_REPO_DIR, check=False)
    copy_repo_to_local()
    head = run_cmd(["git", "rev-parse", "--short", "HEAD"], cwd=SYNC_REPO_DIR).stdout.strip()
    print(f"✓ Pulled https://github.com/{GITHUB_REPO} ({head}) and hydrated ~/.gemini/config/ & ~/knowledge/")


def cmd_status():
    ensure_repo_initialized()
    copy_local_to_repo()
    status = run_cmd(["git", "status", "-s"], cwd=SYNC_REPO_DIR).stdout.strip()
    branch = run_cmd(["git", " status", "-b", "--porcelain=v1"], cwd=SYNC_REPO_DIR, check=False).stdout.splitlines()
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
    parser.add_argument("action", choices=["push", "pull", "status"], nargs="?", default="status")
    parser.add_argument("-m", "--message", help="Custom git commit message for push", default=None)
    args = parser.parse_args()

    if args.action == "push":
        cmd_push(args.message)
    elif args.action == "pull":
        cmd_pull()
    else:
        cmd_status()


if __name__ == "__main__":
    main()
