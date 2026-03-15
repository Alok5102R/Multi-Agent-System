from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.prompts import MICRO_FEATURE_PLAN_PROMPT
from core.llm_provider import get_llm


def micro_feature_planner_node(state: AgentState):
    """
    Node 2: Evaluate the macro feature plan and generate a Micro feature plan.
    """
    system_message = MICRO_FEATURE_PLAN_PROMPT
        
    print("\n📝 Project micro feature plan genarator...")

    llm = get_llm(temperature=0.2)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=system_message),
        HumanMessage(content=f"Project's Macro Feature Plan:\n\n{state['agent_output']['macro_feature_plan']}"),
    ])

    chain  = prompt | llm
    result = chain.invoke({})
    state["agent_output"]["micro_feature_plan"] = result.content

    return {
        **state,
        "messages": [AIMessage(content=result.content)],
    }
