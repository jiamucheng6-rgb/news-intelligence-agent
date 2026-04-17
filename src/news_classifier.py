def tag_news(news_item: dict) -> list[str]:
    """
    Assign one or more tags to a news item.
    """
    text = (news_item.get("title", "") + " " + news_item.get("content", "")).lower()
    tags = []

    ai_keywords = [
        "artificial intelligence",
        " ai ",
        "ai ",
        " ai",
        "llm",
        "large language model",
        "large language models",
        "generative ai",
        "machine learning",
        "neural network",
        "foundation model",
        "chatbot",
    ]
    if any(keyword in text for keyword in ai_keywords):
        tags.append("AI")
    if any(keyword in text for keyword in ["market", "company", "business", "economy", "stock"]):
        tags.append("Business")
    if any(keyword in text for keyword in ["election", "government", "president", "policy", "minister"]):
        tags.append("Politics")
    if any(keyword in text for keyword in ["research", "scientist", "science", "discovery", "study"]):
        tags.append("Science")
    if any(keyword in text for keyword in ["cyber", "security", "attack", "hack", "threat"]):
        tags.append("Security")
    if any(keyword in text for keyword in ["football", "match", "player", "coach", "cup", "league", "goal", "sport"]):
        tags.append("Sports")
    if any(keyword in text for keyword in ["war", "country", "international", "global", "border", "diplomatic", "foreign"]):
        tags.append("World")
    if any(keyword in text for keyword in ["health", "school", "family", "community", "social", "education", "hospital"]):
        tags.append("Society")

    return tags
