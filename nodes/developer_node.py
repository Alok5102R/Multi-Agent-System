from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.prompts import DEVELOPER_PROMPT
from core.llm_provider import get_llm


def developer_node(state: AgentState) -> dict:
    print("\n👨‍💻 Developer writing code...")
 
    llm = get_llm(temperature=0.3)
 
    # Build context — include feedback if this is a revision
    user_content = f"TASK ANALYSIS:\n\n{state['agent_output']['task_analysis']}\n\n"
 
    if state.get("agent_output", {}).get("current_code"):
        user_content += f"CURRENT CODE (revision requested):\n\n{state['agent_output']['current_code']}\n\n"
 
    if state.get("agent_output", {}).get("reviewer_feedback"):
        user_content += f"REVIEWER FEEDBACK:\n\n{state['agent_output']['reviewer_feedback']}\n\n"
 
    if state.get("agent_output", {}).get("test_feedback"):
        user_content += f"TEST FAILURE FEEDBACK:\n\n{state['agent_output']['test_feedback']}\n\n"
 
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=DEVELOPER_PROMPT),
        HumanMessage(content=user_content),
    ])
 
    chain  = prompt | llm
    result = chain.invoke({})
 
    state["agent_output"]["current_code"]      = result.content
    state["agent_output"]["reviewer_feedback"] = None   # reset for next review round
    state["agent_output"]["test_feedback"]     = None   # reset for next test round
 
    return {
        **state,
        "messages": [AIMessage(content=result.content)],
    }