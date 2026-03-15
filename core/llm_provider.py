import os
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

def get_cloud_llm(temperature: float = 0.3) -> ChatOpenAI:
    llm = ChatOpenAI(
        openai_api_key=os.getenv("LLM_API_KEY"),
        openai_api_base=os.getenv("LLM_BASE_URL"),
        model=os.getenv("LLM_MODEL"),
        temperature=temperature,
    )
    return llm

def get_local_llm(temperature: float = 0.3) -> ChatOllama:
    model = os.getenv("LOCAL_LLM_MODEL", "qwen2.5:3b")
    llm = ChatOllama(model=model, temperature=temperature)
    return llm

def get_llm(temperature: float = 0.3):
    if os.getenv("LLM_TYPE") == "LOCAL":
        print("LLM Used: Locally hosted")
        return get_local_llm(temperature)
    else:
        print("LLM Used: Cloud hosted")
        return get_cloud_llm(temperature)