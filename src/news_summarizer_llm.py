from langchain.chat_models import init_chat_model


def summarize_news_llm(news_item: dict) -> str:
    """
    Generate a short news-style summary for one news item with an LLM.
    """
    model = init_chat_model(model="google_genai:gemini-2.5-flash-lite", temperature=0)

    title = news_item.get("title", "").strip()
    content = news_item.get("content", "").strip()
    source = news_item.get("source", "").strip()
    published_at = news_item.get("published_at", "").strip()

    prompt = f"""
You are writing a short news summary for a News Intelligence Agent.

Write one concise summary sentence.

Rules:
- Keep it short and clear.
- Make it sound like a news summary.
- Focus on the core event.
- Do not copy long chunks of the original text.
- Use the title and content as the main basis.
- Source and published date are only supporting context.

News item:
Title: {title}
Content: {content}
Source: {source}
Published at: {published_at}
""".strip()

    response = model.invoke(prompt)
    summary = getattr(response, "content", "")

    if isinstance(summary, str):
        return summary.strip()

    if isinstance(summary, list):
        parts = []
        for item in summary:
            if isinstance(item, dict) and "text" in item:
                parts.append(str(item["text"]))
            else:
                parts.append(str(item))
        return " ".join(parts).strip()

    return str(summary).strip()
