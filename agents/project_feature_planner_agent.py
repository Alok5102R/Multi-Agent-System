from langgraph.graph import StateGraph, END
from core.schemas import AgentState
from nodes import technical_overview_generator_node, project_architecture_designer_node, macro_feature_planner_node, micro_feature_planner_node

BANNER = """
╔══════════════════════════════════════════════════════╗
║       🤖  Feature Plan Generator Agent               ║
║       Powered by LangChain + LangGraph               ║
╚══════════════════════════════════════════════════════╝
"""

def build_graph() -> StateGraph:
    graph = StateGraph(AgentState)

    # Register nodes
    graph.add_node("technical_overview_generator_node", technical_overview_generator_node)
    graph.add_node("project_architecture_designer_node", project_architecture_designer_node)
    graph.add_node("macro_feature_planner_node", macro_feature_planner_node)
    graph.add_node("micro_feature_planner_node", micro_feature_planner_node)

    # Define edges
    graph.set_entry_point("technical_overview_generator_node")
    graph.add_edge("technical_overview_generator_node",  "project_architecture_designer_node")
    graph.add_edge("project_architecture_designer_node",  "macro_feature_planner_node")
    graph.add_edge("macro_feature_planner_node",  "micro_feature_planner_node")
    graph.add_edge("micro_feature_planner_node", END)

    return graph.compile()

def generate_feature_plan(user_input: str, mode: str) -> dict:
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
        "raw_input":    user_input,
        "agent_mode":   mode,
        "agent_output": {
            "parsed_intent":              None,
            "feedback_report":            None,
            "technical_overview":         None,
            "project_architecture":       None,
            "macro_feature_plan":         None,
            "micro_feature_plan":         None,
        },
        "messages": [],
    }

    final_state = app.invoke(initial_state)
    return final_state