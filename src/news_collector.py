import feedparser


def fetch_news(rss_urls: list[str]) -> list[dict]:
    """
    Fetch latest news items from RSS feeds.

    Each news item contains:
    - title
    - content
    - source
    - published_at
    """
    all_news = []

    for url in rss_urls:
        feed = feedparser.parse(url)
        

        for entry in feed.entries:
            title = entry.get("title", "")
            source = feed.feed.get("title", url)
            published_at = entry.get("published", "")

            content = ""
            if "summary" in entry:
                content = entry.get("summary", "")
            elif "description" in entry:
                content = entry.get("description", "")

            news_item = {
                "title": title,
                "content": content,
                "source": source,
                "published_at": published_at,
            }

            all_news.append(news_item)

    return all_news