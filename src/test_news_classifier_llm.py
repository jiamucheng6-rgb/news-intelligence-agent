from news_classifier import tag_news
from news_classifier_llm import tag_news_llm


sample_news_items = [
    {
        "title": "Chris Mason: Mandelson nightmare haunts Starmer again",
        "content": (
            "Chris Mason reports on the ongoing political fallout from Lord "
            "Mandelson's vetting process, which is causing frustration for the prime minister."
        ),
        "source": "Example Politics",
        "published_at": "2026-04-17",
    },
    {
        "title": "Finance ministers and top bankers raise serious concerns about Mythos AI model",
        "content": (
            "Experts say the Mythos AI model may have an unprecedented ability "
            "to identify and exploit cybersecurity weaknesses."
        ),
        "source": "Example Tech",
        "published_at": "2026-04-17",
    },
    {
        "title": "Singer D4vd arrested on suspicion of murdering teenage girl",
        "content": (
            "The remains of 14-year-old Celeste Rivas Hernandez were found in the "
            "singer's car last year."
        ),
        "source": "Example Crime",
        "published_at": "2026-04-17",
    },
]


def test_compare_rule_and_llm_classifier() -> None:
    llm_results = []

    for index, news_item in enumerate(sample_news_items, start=1):
        rule_tags = tag_news(news_item)
        llm_tags = tag_news_llm(news_item)
        llm_results.append(llm_tags)

        assert isinstance(llm_tags, list)
        assert all(isinstance(tag, str) for tag in llm_tags)

        print(f"\nNews #{index}")
        print("Title:", news_item["title"])
        print("Rule tags:", rule_tags)
        print("LLM tags:", llm_tags)

    # The political example should not be mislabeled as AI.
    assert "AI" not in llm_results[0]

    # The crime example should not be mislabeled as AI.
    assert "AI" not in llm_results[2]

    print("\nLLM classifier returned stable list[str] output and corrected obvious non-AI cases.")


if __name__ == "__main__":
    test_compare_rule_and_llm_classifier()
