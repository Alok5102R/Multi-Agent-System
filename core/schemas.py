from __future__ import annotations

from typing import TypedDict, Annotated, Optional
import operator


class AgentOutput(TypedDict):
    parsed_intent:              Optional[dict]                    # structured intent extracted by intent_parser_node
    feedback_report:            Optional[str]                     # full markdown report from feedback_provider_node
    technical_overview:         Optional[str]                     # full markdown report from technical_overview_generator_node
    project_architecture:       Optional[str]                     # full markdown report from project_architecture_designer_node
    macro_feature_plan:         Optional[str]                     # full markdown report from macro_feature_planner_node
    micro_feature_plan:         Optional[str]                     # full markdown report from micro_feature_planner_node


class AgentState(TypedDict):
    """State that flows through every node in the graph."""
    raw_input:       str                            # original message
    agent_mode:      str                            # Whether message is general or dev focused
    agent_output:    AgentOutput                    # Contains agent's output for all nodes
    messages:        Annotated[list, operator.add]  # conversation history
