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
    task_analysis:              Optional[str]                     # implementation brief from task_analyzer_node
    current_code:               Optional[str]                     # latest code from developer_node
    reviewer_feedback:          Optional[str]                     # latest reviewer output (reset each dev round)
    test_feedback:              Optional[str]                     # tester failure details sent back to developer
    unit_tests:                 Optional[str]                     # final unit tests from tester_node


class AgentContext(TypedDict):
    readme:                 str
    architecture:           str
    micro_task_breakdown:   str


class AgentProcess(TypedDict):
    # ── loop control ──────────────────────────
    review_round:           int     # dev ↔ reviewer iterations (max 3)
    test_round:             int     # tester ↔ developer iterations (max 3)
 
    # ── routing signals ───────────────────────
    review_status:          str     # "approved" | "rejected" | "unknown"
    test_status:            str     # "passed"   | "failed"   | "unknown"


class AgentState(TypedDict):
    """State that flows through every node in the graph."""
    raw_input:       str                            # original message
    agent_mode:      str                            # Whether message is general or dev focused
    agent_output:    AgentOutput                    # Contains agent's output for all nodes
    agent_context:   Optional[AgentContext]          # Contains relevant context for agent to refer to
    agent_process:   Optional[AgentProcess]        # Contains relevant process state for agent to refer to
    messages:        Annotated[list, operator.add]  # conversation history
