from __future__ import annotations

from typing import TypedDict, Annotated
import operator


class AgentState(TypedDict):
    """State that flows through every node in the graph."""
    raw_input:       str                        # developer's original message
    agent_mode:      str                        # Whether idea is general or dev focused
    parsed_intent:   dict                       # structured intent extracted by Node-1
    feedback_report: str                        # full markdown report from Node-2
    messages:        Annotated[list, operator.add]  # conversation history

