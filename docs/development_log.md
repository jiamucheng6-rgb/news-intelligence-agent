# Development Log

## Current Progress Summary

This log records the main changes completed for the News Intelligence Agent prototype.

## 1. News Collection

- Implemented `fetch_news(rss_urls: list[str]) -> list[dict]` in `src/news_collector.py`.
- Added RSS-based collection for news items.
- Standardized each news item to include:
  - `title`
  - `content`
  - `source`
  - `published_at`
- Added a simple validation script in `src/test_news_collector.py`.

## 2. Rule-Based News Classification

- Implemented `tag_news(news_item: dict) -> list[str]` in `src/news_classifier.py`.
- Kept multi-label classification instead of forcing single-label output.
- Added rule coverage for:
  - `AI`
  - `Business`
  - `Politics`
  - `Science`
  - `Security`
  - `Sports`
  - `World`
  - `Society`
- Tightened the `AI` rule to reduce false positives by removing overly broad matching such as `model`.
- Added a lightweight test script in `src/test_news_classifier.py`.

## 3. News Summarization

- Implemented `summarize_news(news_item: dict) -> str` in `src/news_summarizer.py`.
- First-version behavior:
  - prefer `content`
  - truncate long text
  - fall back to `title` when content is empty
- Added a lightweight test script in `src/test_news_summarizer.py`.

## 4. Impact Analysis

- Implemented `analyze_impact(news_item: dict, tags: list[str]) -> dict` in `src/impact_analyzer.py`.
- Added first-version template-based outputs for:
  - `why_it_matters`
  - `possible_impact`
- Template routing currently depends on the detected tags.
- Added a lightweight test script in `src/test_impact_analyzer.py`.

## 5. Main Pipeline

- Created `src/main.py` as the main orchestration module.
- Added `build_result(news_item, tags, summary, impact) -> dict` to assemble final structured output.
- Added `run_news_pipeline() -> list[dict]` to:
  - read RSS sources
  - fetch news
  - process only the first few items
  - classify
  - summarize
  - analyze impact
  - return structured results
- Simplified `main()` so it only runs the pipeline and prints results.

## 6. Configuration

- Added `src/config.py`.
- Moved RSS feed configuration into `RSS_URLS`.
- Updated the main pipeline to read RSS sources from config instead of hardcoding them in `main()`.

## 7. Tool Entry for Agent Use

- Added `src/agent_app.py`.
- Implemented `run_news_pipeline_tool() -> list[dict]` as a minimal tool entrypoint.
- Kept this layer thin so it only delegates to `run_news_pipeline()`.

## 8. DeepAgent Integration

- Added `src/deepagent_runner.py`.
- Implemented `build_agent()` to:
  - initialize a chat model
  - create a DeepAgent instance
  - register `run_news_pipeline_tool` as a tool
- Configured Gemini via `init_chat_model(model="google_genai:gemini-2.5-flash-lite")`.
- Added a minimal `SYSTEM_PROMPT` to define the agent as a News Intelligence Agent.
- The prompt now guides the agent to focus on:
  - tags
  - summary
  - why it matters
  - possible impact

## 9. DeepAgent Runtime Testing

- Added `src/test_deepagent_runner.py`.
- Verified that:
  - `build_agent()` can create the agent successfully
  - `agent.invoke(...)` runs successfully
  - the agent can call the news pipeline tool
  - the final answer begins to follow the News Intelligence Agent style

## 10. LLM-Based Classifier (Parallel Version)

- Added `src/news_classifier_llm.py` as a parallel classifier module.
- Kept the original `src/news_classifier.py` in place.
- Implemented `tag_news_llm(news_item: dict) -> list[str]`.
- Used LangChain structured output with a Pydantic schema.
- Restricted the output tags to the existing project tag set only.
- Preserved multi-label classification behavior.

## 11. LLM Classifier Testing

- Added `src/test_news_classifier_llm.py`.
- Compared rule-based tags and LLM-based tags on the same sample news items.
- Confirmed that:
  - LLM output is stable as `list[str]`
  - obvious non-AI news is no longer mislabeled as `AI`
  - LLM classification is generally more reasonable than the earlier loose rule-based version

## Next Suggested Focus

- Further tighten category boundaries in `news_classifier_llm.py`, especially for `Security`.
- Decide when to switch the main pipeline from rule-based classification to LLM-based classification.
- Improve impact analysis so it can better reflect multiple tags instead of only the first matching template.
