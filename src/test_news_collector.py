from news_collector import fetch_news
import feedparser

rss_url = "https://feeds.bbci.co.uk/news/rss.xml"
feed = feedparser.parse(rss_url)

print("Feed title:", feed.feed.get("title", ""))
print("Entries count:", len(feed.entries))

news_list = fetch_news([rss_url])

print(f"Total news items: {len(news_list)}")

if news_list:
    print(news_list[0])