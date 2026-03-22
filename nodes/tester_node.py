from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.prompts import TESTER_PROMPT
from core.llm_provider import get_llm
from utils.parser_utils import parse_status


def tester_node(state: AgentState) -> dict:
    test_round = state.get("test_round", 0) + 1
    print(f"\n🧪 Tester running... (round {test_round}/3)")
 
    llm = get_llm(temperature=0.1)
 
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=TESTER_PROMPT),
        HumanMessage(content=(
            f"TASK ANALYSIS:\n\n{state['agent_output']['task_analysis']}\n\n"
            f"CODE:\n\n{state['agent_output']['current_code']}"
        )),
    ])
 
    chain  = prompt | llm
    result = chain.invoke({})
 
    status = parse_status(result.content)
 
    # Extract test feedback for developer if failed
    test_feedback = result.content if status == "failed" else None
 
    state["agent_output"]["unit_tests"]    = result.content
    state["agent_output"]["test_feedback"] = test_feedback
    state["agent_process"]["test_round"] = test_round
    state["agent_process"]["test_status"] = status
 
    return {
        **state,
        "messages":    [AIMessage(content=result.content)],
    }
 