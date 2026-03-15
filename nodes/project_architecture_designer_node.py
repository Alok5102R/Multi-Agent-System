from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from core.schemas import AgentState
from core.prompts import PROJECT_ARCHITECTURE_PROMPT
from core.llm_provider import get_llm


def project_architecture_designer_node(state: AgentState):
    """
    Node 2: Evaluate the project's technical overview and generate a Project architecture.
    """
    system_message = PROJECT_ARCHITECTURE_PROMPT
        
    print("\n📝 Project architecture genarator...")

    llm = get_llm(temperature=0.2)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=system_message),
        HumanMessage(content=f"Project's Technical overview:\n\n{state['agent_output']['technical_overview']}"),
    ])

    chain  = prompt | llm
    result = chain.invoke({})
    state["agent_output"]["project_architecture"] = result.content

    return {
        **state,
        "messages": [AIMessage(content=result.content)],
    }
