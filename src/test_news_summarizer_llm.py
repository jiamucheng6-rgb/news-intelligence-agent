from news_summarizer_llm import summarize_news_llm


sample_news_items = [
    {
        "title": "Finance ministers raise concerns about a new AI model",
        "content": (
            "Officials and banking leaders said the new AI system may create serious "
            "cybersecurity risks if adopted without stronger safeguards."
        ),
        "source": "Example Tech",
        "published_at": "2026-04-18",
    },
    {
        "title": "Prime minister faces pressure after policy dispute",
        "content": (
            "The dispute has triggered criticism from opposition parties and renewed "
            "debate over government decision-making."
        ),
        "source": "Example Politics",
        "published_at": "2026-04-18",
    },
    {
        "title": "Broadcaster dies aged 82 after long media career",
        "content": (
            "Tributes have been paid to the veteran broadcaster, whose work shaped "
            "radio and television coverage for decades."
        ),
        "source": "Example Culture",
        "published_at": "2026-04-18",
    },
]


def test_summarize_news_llm() -> None:
    for index, news_item in enumerate(sample_news_items, start=1):
        summary = summarize_news_llm(news_item)

        print(f"\nNews #{index}")
        print("Title:", news_item["title"])
        print("Summary:", summary)


if __name__ == "__main__":
    test_summarize_news_llm()
