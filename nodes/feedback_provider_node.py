from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
import json
from core.llm_provider import get_llm
from utils.prompt_utils import identify_prompt_via_agent_mode


def feedback_provider_node(state: AgentState) -> AgentState:
    """
    Node 2: Evaluate the idea and generate a detailed feedback report.
    """
    system_message = identify_prompt_via_agent_mode(state["agent_mode"], agent_type="feedback_provider")
        
    print("\n📝 Generating feedback report...")

    llm = get_llm(temperature=0.5)   # slightly higher temp for richer text

    intent_str = json.dumps(state["agent_output"]["parsed_intent"], indent=2)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=system_message),
        HumanMessage(content=f"Parsed project intent:\n\n{intent_str}"),
    ])

    chain  = prompt | llm
    result = chain.invoke({})
    state["agent_output"]["feedback_report"] = result.content

    return {
        **state,
        "messages": [AIMessage(content=result.content)],
    }
