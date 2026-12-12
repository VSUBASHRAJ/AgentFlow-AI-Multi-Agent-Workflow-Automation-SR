from langchain_ollama import ChatOllama
from config import LLM_MODEL, OLLAMA_BASE_URL, TEMPERATURE, NUM_PREDICT


def get_llm():
    return ChatOllama(
        model=LLM_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=TEMPERATURE,
        num_predict=NUM_PREDICT,
    )


def invoke_text(system_prompt: str, user_prompt: str) -> str:
    from langchain_core.messages import SystemMessage, HumanMessage

    response = get_llm().invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt),
    ])
    content = response.content
    return content if isinstance(content, str) else str(content)
