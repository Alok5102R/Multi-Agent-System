from langgraph.graph import StateGraph, END
from core.schemas import AgentState
from nodes.intent_parser_node import intent_parser_node
from nodes.feedback_agent_node import feedback_agent_node


BANNER = """
╔══════════════════════════════════════════════════════╗
║       🤖  Project Idea Analyst Agent                 ║
║       Powered by LangChain + LangGraph               ║
╚══════════════════════════════════════════════════════╝
"""

def build_graph() -> StateGraph:
    graph = StateGraph(AgentState)

    # Register nodes
    graph.add_node("intent_parser",   intent_parser_node)
    graph.add_node("feedback_agent",  feedback_agent_node)

    # Define edges
    graph.set_entry_point("intent_parser")
    graph.add_edge("intent_parser",  "feedback_agent")
    graph.add_edge("feedback_agent", END)

    return graph.compile()

def analyse_idea(user_input: str) -> dict:
    """
    Main entry point. Pass a raw project idea string; get back the full state dict.

    Returns:
        {
            "parsed_intent":   dict,   # structured breakdown
            "feedback_report": str,    # full markdown report
            "messages":        list,   # conversation messages
        }
    """
    app = build_graph()

    initial_state: AgentState = {
        "raw_input":       user_input,
        "parsed_intent":   {},
        "feedback_report": "",
        "messages":        [],
    }

    final_state = app.invoke(initial_state)
    return final_state