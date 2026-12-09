"""Pure-Python tool functions for the Google ADK starter agent.

These functions intentionally have zero `google-adk` runtime dependencies so
they can be unit-tested deterministically at $0 before installing `google-adk`
or calling the Gemini API.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


def check_agent_readiness(
    project_name: str,
    has_env_gitignored: bool,
    has_okf_docs: bool,
) -> dict[str, Any]:
    """Check whether a local AI agent project meets baseline engineering readiness.

    Validates that the project has a clean name, keeps `.env` ignored by Git,
    and includes Open Knowledge Format (OKF) documentation in `docs/`.

    Args:
        project_name: Non-empty name of the agent project being audited.
        has_env_gitignored: True if `.env` is listed in `.gitignore` and untracked.
        has_okf_docs: True if `docs/index.md` and `docs/architecture.md` exist.

    Returns:
        A dictionary with `"status": "success"` plus readiness score and
        actionable recommendations, or `"status": "error"` with a clear
        `"message"` if any input is invalid.
    """
    if not isinstance(project_name, str) or not project_name.strip():
        return {
            "status": "error",
            "message": "project_name must be a non-empty string.",
        }

    if not isinstance(has_env_gitignored, bool):
        return {
            "status": "error",
            "message": "has_env_gitignored must be a boolean (True or False).",
        }

    if not isinstance(has_okf_docs, bool):
        return {
            "status": "error",
            "message": "has_okf_docs must be a boolean (True or False).",
        }

    cleaned_name = project_name.strip()
    missing_checks: list[str] = []

    if not has_env_gitignored:
        missing_checks.append(
            "Add `.env` and `my_agent/.env` to `.gitignore` before adding your API key."
        )
    if not has_okf_docs:
        missing_checks.append(
            "Create `docs/index.md` and `docs/architecture.md` using OKF v0.2."
        )

    passed_count = 2 - len(missing_checks)
    is_ready = len(missing_checks) == 0

    recommendation = (
        "All baseline checks passed. You are ready to run `adk web` and inspect live traces."
        if is_ready
        else "Complete the missing checks before pushing to GitHub or running live traces."
    )

    return {
        "status": "success",
        "project_name": cleaned_name,
        "ready": is_ready,
        "score": f"{passed_count}/2",
        "missing_checks": missing_checks,
        "recommendation": recommendation,
    }


def get_current_utc_time(city: str) -> dict[str, Any]:
    """Return the current UTC timestamp tagged with the requested city.

    Useful for verifying live function calling and inspecting tool inputs and
    outputs inside the Google ADK Web UI (`adk web`) Trace Panel.

    Args:
        city: Non-empty city name requested by the user (for example, "Tokyo").

    Returns:
        A dictionary with `"status": "success"`, the normalized `"city"`, and
        an ISO-8601 `"utc_time_iso"` timestamp, or `"status": "error"` with a
        clear `"message"` if `city` is empty or invalid.
    """
    if not isinstance(city, str) or not city.strip():
        return {
            "status": "error",
            "message": "city must be a non-empty string.",
        }

    cleaned_city = city.strip()
    utc_now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    return {
        "status": "success",
        "city": cleaned_city,
        "utc_time_iso": utc_now,
        "note": "Returned in UTC (Coordinated Universal Time).",
    }
