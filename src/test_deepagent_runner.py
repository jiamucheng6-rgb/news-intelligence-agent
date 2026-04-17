from deepagent_runner import build_agent


def _get_message_content(message) -> str:
    if isinstance(message, dict):
        content = message.get("content", "")
    else:
        content = getattr(message, "content", "")

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, dict) and "text" in item:
                parts.append(str(item["text"]))
            else:
                parts.append(str(item))
        return " ".join(parts)

    return str(content)


def _message_uses_news_tool(message) -> bool:
    if isinstance(message, dict):
        tool_calls = message.get("tool_calls", [])
        name = message.get("name", "")
        role = message.get("role", "")
        return any(call.get("name") == "run_news_pipeline_tool" for call in tool_calls) or (
            role == "tool" and name == "run_news_pipeline_tool"
        )

    tool_calls = getattr(message, "tool_calls", []) or []
    name = getattr(message, "name", "")
    if any(getattr(call, "name", None) == "run_news_pipeline_tool" for call in tool_calls):
        return True

    return getattr(message, "type", "") == "tool" and name == "run_news_pipeline_tool"


def test_build_agent_news_behavior() -> None:
    agent = build_agent()

    request = {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Use the news tool to collect the latest news and present the result "
                    "in a structured format with tags, a short summary, why it matters, "
                    "and possible impact."
                ),
            }
        ]
    }

    result = agent.invoke(request)

    assert "messages" in result

    messages = result["messages"]
    print("Messages count:", len(messages))

    assert any(_message_uses_news_tool(message) for message in messages)

    last_message = messages[-1]
    last_content = _get_message_content(last_message)

    normalized_content = last_content.lower()
    assert any(
        keyword in normalized_content
        for keyword in ["tags", "summary", "why", "impact"]
    )

    print("Last message:", last_content)


if __name__ == "__main__":
    test_build_agent_news_behavior()
