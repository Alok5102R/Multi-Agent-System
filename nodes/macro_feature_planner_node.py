from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.prompts import MACRO_FEATURE_PLAN_PROMPT
from core.llm_provider import get_llm


def macro_feature_planner_node(state: AgentState):
    """
    Node 2: Evaluate the project's architecture plan and generate a Macro feature plan.
    """
    system_message = MACRO_FEATURE_PLAN_PROMPT
        
    print("\n📝 Project macro feature plan genarator...")

    llm = get_llm(temperature=0.2)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=system_message),
        HumanMessage(content=f"Project's Architecture Plan:\n\n{state['agent_output']['project_architecture']}"),
    ])

    chain  = prompt | llm
    result = chain.invoke({})
    state["agent_output"]["macro_feature_plan"] = result.content

    return {
        **state,
        "messages": [AIMessage(content=result.content)],
    }
