from typing import Literal

from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field


AllowedTag = Literal[
    "AI",
    "Business",
    "Politics",
    "Science",
    "Security",
    "Sports",
    "World",
    "Society",
]

ALLOWED_TAGS = [
    "AI",
    "Business",
    "Politics",
    "Science",
    "Security",
    "Sports",
    "World",
    "Society",
]


class NewsTaggingResult(BaseModel):
    tags: list[AllowedTag] = Field(
        default_factory=list,
        description="Zero or more tags selected from the allowed news tag set.",
    )


def tag_news_llm(news_item: dict) -> list[str]:
    """
    Classify one news item into zero or more existing project tags with an LLM.
    """
    model = init_chat_model(model="google_genai:gemini-2.5-flash-lite", temperature=0)
    structured_model = model.with_structured_output(NewsTaggingResult)

    title = news_item.get("title", "").strip()
    content = news_item.get("content", "").strip()
    source = news_item.get("source", "").strip()
    published_at = news_item.get("published_at", "").strip()

    prompt = f"""
You are classifying a news item for a News Intelligence Agent.

Choose zero or more tags from this allowed set only:
{", ".join(ALLOWED_TAGS)}

Rules:
- Return only tags from the allowed set.
- Do not invent new tags.
- Multi-label classification is allowed.
- If no tag is clearly supported, return an empty list.

News item:
Title: {title}
Content: {content}
Source: {source}
Published at: {published_at}
""".strip()

    result = structured_model.invoke(prompt)

    deduplicated_tags = []
    for tag in result.tags:
        if tag not in deduplicated_tags:
            deduplicated_tags.append(tag)

    return deduplicated_tags
