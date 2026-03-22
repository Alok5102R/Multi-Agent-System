from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.prompts import REVIEWER_PROMPT
from core.llm_provider import get_llm
from utils.parser_utils import parse_status


def reviewer_node(state: AgentState) -> dict:
    review_round = state["agent_process"].get("review_round", 0) + 1
    print(f"\n🔎 Reviewer running... (round {review_round}/3)")
 
    llm = get_llm(temperature=0.1)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=REVIEWER_PROMPT),
        HumanMessage(content=(
            f"README:\n\n{state['agent_context']['readme']}\n\n"
            f"ARCHITECTURE:\n\n{state['agent_context']['architecture']}\n\n"
            f"TASK ANALYSIS:\n\n{state['agent_output']['task_analysis']}\n\n"
            f"CODE:\n\n{state['agent_output']['current_code']}"
        )),
    ])

    chain  = prompt | llm
    result = chain.invoke({})
 
    status = parse_status(result.content)
    state["agent_output"]["reviewer_feedback"] = result.content
    state["agent_process"]["review_round"] = review_round
    state["agent_process"]["review_status"] = status
 
    return {
        **state,
        "messages":      [AIMessage(content=result.content)],
    }