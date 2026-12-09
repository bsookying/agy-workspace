"""Deterministic $0 unit tests for `my_agent/tools.py`.

Compatible with both `pytest` and Python's built-in `unittest` runner:
    .venv\\Scripts\\pytest tests/test_tools.py -v
    python -m unittest tests/test_tools.py -v
"""

from __future__ import annotations

import importlib.util
import sys
import unittest
from datetime import datetime
from pathlib import Path

# Ensure the project root is importable regardless of the caller's CWD.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

try:
    from my_agent.tools import check_agent_readiness, get_current_utc_time
except ModuleNotFoundError as exc:
    # `my_agent/__init__.py` imports `agent.py` (which imports `google.adk`).
    # Allow $0 unit tests of `my_agent/tools.py` to run even before `google-adk` is installed.
    if exc.name not in ("google", "google.adk"):
        raise
    _tools_path = PROJECT_ROOT / "my_agent" / "tools.py"
    _spec = importlib.util.spec_from_file_location("my_agent_tools", _tools_path)
    assert _spec is not None and _spec.loader is not None
    _tools_mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_tools_mod)
    check_agent_readiness = _tools_mod.check_agent_readiness
    get_current_utc_time = _tools_mod.get_current_utc_time


class TestCheckAgentReadiness(unittest.TestCase):
    """Happy path, edge case, and error contract tests for `check_agent_readiness`."""

    def test_happy_path_all_checks_passing(self) -> None:
        result = check_agent_readiness(
            project_name="google-adk-starter",
            has_env_gitignored=True,
            has_okf_docs=True,
        )
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["project_name"], "google-adk-starter")
        self.assertTrue(result["ready"])
        self.assertEqual(result["score"], "2/2")
        self.assertEqual(result["missing_checks"], [])
        self.assertIn("adk web", result["recommendation"])

    def test_happy_path_partial_readiness_lists_missing_checks(self) -> None:
        result = check_agent_readiness(
            project_name="  my-lab-agent  ",
            has_env_gitignored=False,
            has_okf_docs=True,
        )
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["project_name"], "my-lab-agent")
        self.assertFalse(result["ready"])
        self.assertEqual(result["score"], "1/2")
        self.assertEqual(len(result["missing_checks"]), 1)
        self.assertIn(".gitignore", result["missing_checks"][0])

    def test_edge_case_empty_or_whitespace_project_name_returns_error(self) -> None:
        for bad_name in ("", "   ", "\t\n"):
            with self.subTest(bad_name=bad_name):
                result = check_agent_readiness(
                    project_name=bad_name,
                    has_env_gitignored=True,
                    has_okf_docs=True,
                )
                self.assertEqual(result["status"], "error")
                self.assertIsInstance(result["message"], str)
                self.assertTrue(len(result["message"]) > 0)

    def test_error_return_dict_format_for_invalid_booleans(self) -> None:
        result = check_agent_readiness(
            project_name="demo-agent",
            has_env_gitignored="yes",  # type: ignore[arg-type]
            has_okf_docs=True,
        )
        self.assertEqual(set(result.keys()), {"status", "message"})
        self.assertEqual(result["status"], "error")
        self.assertIn("has_env_gitignored", result["message"])


class TestGetCurrentUtcTime(unittest.TestCase):
    """Happy path, edge case, and error contract tests for `get_current_utc_time`."""

    def test_happy_path_returns_valid_iso_utc_timestamp(self) -> None:
        result = get_current_utc_time("  Tokyo  ")
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["city"], "Tokyo")
        self.assertTrue(result["utc_time_iso"].endswith("Z"))
        # Confirm timestamp parses cleanly as ISO-8601 UTC.
        parsed = datetime.strptime(result["utc_time_iso"], "%Y-%m-%dT%H:%M:%SZ")
        self.assertIsInstance(parsed, datetime)

    def test_edge_case_empty_or_whitespace_city_returns_error(self) -> None:
        for bad_city in ("", "   ", "\n"):
            with self.subTest(bad_city=bad_city):
                result = get_current_utc_time(bad_city)
                self.assertEqual(set(result.keys()), {"status", "message"})
                self.assertEqual(result["status"], "error")
                self.assertIn("city", result["message"])

    def test_error_return_dict_format_for_non_string_city(self) -> None:
        result = get_current_utc_time(None)  # type: ignore[arg-type]
        self.assertEqual(set(result.keys()), {"status", "message"})
        self.assertEqual(result["status"], "error")
        self.assertTrue(len(result["message"]) > 0)


if __name__ == "__main__":
    unittest.main()
