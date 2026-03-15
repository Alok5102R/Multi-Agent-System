from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.prompts import TECHNICAL_OVERVIEW_PROMPT
from core.llm_provider import get_llm


def technical_overview_generator_node(state: AgentState):
    """
    Node 2: Evaluate the project detail and generate a Technical overview.
    """
    system_message = TECHNICAL_OVERVIEW_PROMPT
        
    print("\n📝 Technical overview genarator...")

    llm = get_llm(temperature=0.2)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=system_message),
        HumanMessage(content=f"Project details:\n\n{state['raw_input']}"),
    ])

    chain  = prompt | llm
    result = chain.invoke({})
    state["agent_output"]["technical_overview"] = result.content
    
    return {
        **state,
        "messages": [AIMessage(content=result.content)],
    }
