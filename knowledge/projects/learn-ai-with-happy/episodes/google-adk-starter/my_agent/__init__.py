"""Google ADK starter agent package.

Exposes the `agent` module so `adk run my_agent` and `adk web` can
discover `root_agent` automatically.
"""

from . import agent

__all__ = ["agent"]
