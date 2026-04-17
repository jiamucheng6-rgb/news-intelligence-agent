from news_classifier import tag_news

sample_news = {
    "title": "OpenAI launches a new AI model for enterprise use",
    "content": "The company says the new model may reshape business productivity and enterprise adoption.",
    "source": "Example News",
    "published_at": "2026-04-16",
}

tags = tag_news(sample_news)

print("Tags:", tags)