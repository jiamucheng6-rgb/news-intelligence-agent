def summarize_news(news_item: dict) -> str:
    """
    Generate a short summary for a news item.

    First version rules:
    - prefer content
    - truncate long text
    - fall back to title when content is empty
    """
    content = news_item.get("content", "").strip()
    title = news_item.get("title", "").strip()

    summary = content if content else title

    max_length = 120
    if len(summary) > max_length:
        return summary[: max_length - 3].rstrip() + "..."

    return summary
