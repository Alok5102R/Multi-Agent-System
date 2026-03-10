from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.llm_provider import get_local_deepseek_llm
from core.prompts import FEEDBACK_SYSTEM_PROMPT

def feedback_agent_node(state: AgentState) -> AgentState:
    """
    Node 2: Evaluate the idea and generate a detailed feedback report.
    """
    print("\n📝 Generating feedback report...")

    import json
    llm = get_local_deepseek_llm(temperature=0.5)   # slightly higher temp for richer text

    intent_str = json.dumps(state["parsed_intent"], indent=2)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=FEEDBACK_SYSTEM_PROMPT),
        HumanMessage(content=f"Parsed project intent:\n\n{intent_str}"),
    ])

    chain  = prompt | llm
    result = chain.invoke({})

    return {
        **state,
        "feedback_report": result.content,
        "messages": [AIMessage(content=result.content)],
    }
