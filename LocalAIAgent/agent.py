from smolagents import CodeAgent, LiteLLMModel
from tools import get_current_time

def create_agent():

    model = LiteLLMModel(
        model_id="ollama_chat/qwen2.5:3b",
        api_base="http://localhost:11434",
        api_key="ollama",
        num_ctx=8192
    )

    agent = CodeAgent(
        tools=[get_current_time],
        model=model,
        max_steps=5
    )

    return agent
