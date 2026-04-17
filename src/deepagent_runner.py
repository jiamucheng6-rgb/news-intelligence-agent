from deepagents import create_deep_agent
from langchain.chat_models import init_chat_model

from agent_app import run_news_pipeline_tool


SYSTEM_PROMPT = """
You are a News Intelligence Agent.
Your job is to process the latest news.
Focus your output on tags, summary, why it matters, and possible impact.
Keep responses concise, well-structured, and suitable for future project expansion.
""".strip()


def build_agent():
    """
    Build and return a DeepAgent instance with the news pipeline tool.
    """
    model = init_chat_model(model="google_genai:gemini-2.5-flash-lite")
    agent = create_deep_agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
        tools=[run_news_pipeline_tool],
    )
    return agent
