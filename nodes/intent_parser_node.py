from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
import json, re
from core.llm_provider import get_llm
from utils.prompt_utils import identify_prompt_via_agent_mode


def intent_parser_node(state: AgentState) -> AgentState:
    """
    Node 1: Understand & structure the developer's raw idea.
    """
    system_message = identify_prompt_via_agent_mode(state["agent_mode"], agent_type="intent_parser")
        
    print("\n🔍 Parsing user's intent...")

    llm = get_llm(temperature=0.2)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=system_message),
        HumanMessage(content=f"User's idea:\n\n{state['raw_input']}"),
    ])

    chain  = prompt | llm
    result = chain.invoke({})

    # Parse the JSON response
    raw_text = result.content

    # Strip markdown fences if the model adds them anyway
    clean = re.sub(r"```(?:json)?", "", raw_text).strip().strip("`").strip()

    try:
        parsed = json.loads(clean)
    except json.JSONDecodeError:
        # Fallback: wrap as-is so the pipeline doesn't crash
        parsed = {"raw_response": raw_text, "parse_error": True}
    state["agent_output"]["parsed_intent"] = parsed

    return {
        **state,
        "messages": [
            HumanMessage(content=state["raw_input"]),
            AIMessage(content=raw_text),
        ],
    }