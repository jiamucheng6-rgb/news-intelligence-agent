from impact_analyzer import analyze_impact


sample_news = {
    "title": "OpenAI launches a new AI model for enterprise use",
    "content": "The new model may accelerate adoption of AI tools across business workflows.",
    "source": "Example News",
    "published_at": "2026-04-17",
}

sample_tags = ["AI", "Business"]

impact = analyze_impact(sample_news, sample_tags)

print("Impact analysis:", impact)
