from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.prompts import TASK_ANALYZER_PROMPT
from core.llm_provider import get_llm

def task_analyzer_node(state: AgentState) -> dict:
    print("\n🔍 Task analyzer running...")
 
    llm = get_llm(temperature=0.2)
 
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=TASK_ANALYZER_PROMPT),
        HumanMessage(content=(
            f"README:\n\n{state['agent_context']['readme']}\n\n"
            f"ARCHITECTURE:\n\n{state['agent_context']['architecture']}\n\n"
            f"MICRO TASK BREAKDOWN:\n\n{state['agent_context']['micro_task_breakdown']}"
        )),
    ])
 
    chain  = prompt | llm
    result = chain.invoke({})
 
    state["agent_output"]["task_analysis"] = result.content
 
    return {
        **state,
        "messages": [AIMessage(content=result.content)],
    }