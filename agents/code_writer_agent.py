from langgraph.graph import StateGraph, END
from core.schemas import AgentState
from nodes import (
    task_analyzer_node,
    developer_node,
    reviewer_node,
    tester_node,
)

BANNER = """
╔══════════════════════════════════════════════════════╗
║       🤖  Code Writer Agent                          ║
║       Powered by LangChain + LangGraph               ║
╚══════════════════════════════════════════════════════╝
"""


# ─────────────────────────────────────────────
# Routing functions
# ─────────────────────────────────────────────

def route_reviewer(state: AgentState) -> str:
    """After reviewer: go to tester if approved or max rounds hit, else back to developer."""
    if state["agent_process"]["review_round"] >= 3 or state["agent_process"]["review_status"] == "approved":
        return "tester_node"
    return "developer_node"


def route_tester(state: AgentState) -> str:
    """After tester: end if passed or max rounds hit, else back to developer."""
    if state["agent_process"]["test_round"] >= 3 or state["agent_process"]["test_status"] == "passed":
        return END
    return "developer_node"


# ─────────────────────────────────────────────
# Graph builder
# ─────────────────────────────────────────────

def build_graph() -> StateGraph:
    graph = StateGraph(AgentState)

    # Register nodes
    graph.add_node("task_analyzer_node", task_analyzer_node)
    graph.add_node("developer_node",     developer_node)
    graph.add_node("reviewer_node",      reviewer_node)
    graph.add_node("tester_node",        tester_node)

    # Linear entry
    graph.set_entry_point("task_analyzer_node")
    graph.add_edge("task_analyzer_node", "developer_node")
    graph.add_edge("developer_node",     "reviewer_node")

    # Conditional: reviewer → developer (retry) or tester (approved)
    graph.add_conditional_edges(
        "reviewer_node",
        route_reviewer,
        {
            "developer_node": "developer_node",
            "tester_node":    "tester_node",
        }
    )

    # Conditional: tester → developer (retry) or END (passed)
    graph.add_conditional_edges(
        "tester_node",
        route_tester,
        {
            "developer_node": "developer_node",
            END:               END,
        }
    )

    return graph.compile()


# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────

def write_code(readme: str, architecture: str, micro_task_breakdown: str) -> dict:
    """
    Main entry point for the code writer agent.

    Args:
        readme:               Contents of README.md
        architecture:         Contents of architecture.md
        micro_task_breakdown: Contents of detailed_feature_plan.md

    Returns:
        Final state dict containing agent_output with code and unit tests.
    """
    app = build_graph()

    initial_state: AgentState = {
        "raw_input":     "",
        "agent_mode":    "dev",
        "agent_context": {
            "readme":               readme,
            "architecture":         architecture,
            "micro_task_breakdown": micro_task_breakdown,
        },
        "agent_output": {
            "task_analysis":     None,
            "current_code":      None,
            "reviewer_feedback": None,
            "test_feedback":     None,
            "unit_tests":        None,
        },
        "agent_process": {
            "review_round":  0,
            "test_round":    0,
            "review_status": "unknown",
            "test_status":   "unknown",
        },        
        "messages":      [],
    }

    return app.invoke(initial_state)