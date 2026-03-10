from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.llm_provider import get_local_deepseek_llm
from core.prompts import INTENT_SYSTEM_PROMPT

def intent_parser_node(state: AgentState) -> AgentState:
    """
    Node 1: Understand & structure the developer's raw idea.
    """
    print("\n🔍 Parsing developer intent...")

    llm = get_local_deepseek_llm(temperature=0.2)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=INTENT_SYSTEM_PROMPT),
        HumanMessage(content=f"Developer's idea:\n\n{state['raw_input']}"),
    ])

    chain  = prompt | llm
    result = chain.invoke({})

    # Parse the JSON response
    import json, re
    raw_text = result.content

    # Strip markdown fences if the model adds them anyway
    clean = re.sub(r"```(?:json)?", "", raw_text).strip().strip("`").strip()

    try:
        parsed = json.loads(clean)
    except json.JSONDecodeError:
        # Fallback: wrap as-is so the pipeline doesn't crash
        parsed = {"raw_response": raw_text, "parse_error": True}

    return {
        **state,
        "parsed_intent": parsed,
        "messages": [
            HumanMessage(content=state["raw_input"]),
            AIMessage(content=raw_text),
        ],
    }