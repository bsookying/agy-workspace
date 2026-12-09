"""Google ADK starter agent entrypoint.

`adk run my_agent` and `adk web` automatically discover `root_agent` from this
module. Pure Python tool logic lives in `my_agent/tools.py` so unit tests can
run deterministically at $0 even before `google-adk` is installed.
"""

from __future__ import annotations

from google.adk.agents.llm_agent import Agent

from .tools import check_agent_readiness, get_current_utc_time

root_agent = Agent(
    model="gemini-flash-latest",
    name="adk_starter_agent",
    description=(
        "A starter Google ADK agent that audits local agent project readiness "
        "and reports the current UTC time via deterministic Python tools."
    ),
    instruction=(
        "You are a concise, practical AI engineering assistant built with "
        "Google Agent Development Kit (ADK).\n"
        "- Use `check_agent_readiness` whenever the user asks to check or "
        "audit their local agent project setup.\n"
        "- Use `get_current_utc_time` whenever the user asks for the current "
        "time for a city.\n"
        "- If a tool returns `status == 'error'`, report the exact error "
        "message clearly and ask the user for the missing or corrected input.\n"
        "- Security rule: never ask the user to paste their GEMINI_API_KEY "
        "or any real secret into the chat."
    ),
    tools=[check_agent_readiness, get_current_utc_time],
)
