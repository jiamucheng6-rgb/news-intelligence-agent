from config import RSS_URLS
from impact_analyzer import analyze_impact
from news_classifier_llm import tag_news_llm
from news_collector import fetch_news
from news_summarizer_llm import summarize_news_llm


def build_result(news_item: dict, tags: list[str], summary: str, impact: dict) -> dict:
    """
    Build the final structured result for one news item.
    """
    return {
        "title": news_item.get("title", ""),
        "source": news_item.get("source", ""),
        "published_at": news_item.get("published_at", ""),
        "tags": tags,
        "summary": summary,
        "why_it_matters": impact["why_it_matters"],
        "possible_impact": impact["possible_impact"],
    }


def run_news_pipeline() -> list[dict]:
    """
    Run the end-to-end news pipeline and return structured results.
    """
    print("[DEBUG] Starting fetch_news(...)")
    news_list = fetch_news(RSS_URLS)
    print(f"[DEBUG] fetch_news(...) completed, fetched {len(news_list)} items")
    results = []

    for index, news_item in enumerate(news_list[:3], start=1):
        print(f"[DEBUG] Starting processing for news item #{index}")

        print("[DEBUG] Calling tag_news_llm(...)")
        tags = tag_news_llm(news_item)
        print(f"[DEBUG] tag_news_llm(...) completed with tags: {tags}")

        print("[DEBUG] Calling summarize_news_llm(...)")
        summary = summarize_news_llm(news_item)
        print("[DEBUG] summarize_news_llm(...) completed")

        print("[DEBUG] Calling analyze_impact(...)")
        impact = analyze_impact(news_item, tags)
        print("[DEBUG] analyze_impact(...) completed")

        final_result = build_result(news_item, tags, summary, impact)
        print(f"[DEBUG] build_result(...) completed for news item #{index}")
        results.append(final_result)

    return results


def main() -> None:
    results = run_news_pipeline()

    print(f"Total processed news items: {len(results)}")

    for index, result in enumerate(results, start=1):
        print(f"\nNews #{index}")
        print(result)


if __name__ == "__main__":
    main()
