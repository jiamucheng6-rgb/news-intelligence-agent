from news_summarizer import summarize_news


sample_news = {
    "title": "OpenAI launches a new AI model for enterprise use",
    "content": "The company says the new model may reshape business productivity and enterprise adoption across multiple industries.",
    "source": "Example News",
    "published_at": "2026-04-17",
}

summary = summarize_news(sample_news)

print("Summary:", summary)
