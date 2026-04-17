# Document Update Log

This file records the major project changes completed across the current development cycle, including both code evolution and documentation updates.

## 2026-04-16

### Project Initialization and Early Structure

Updated or created:

- `README.md`
- `src/news_collector.py`
- `src/news_classifier.py`
- `src/test_news_collector.py`
- `src/test_news_classifier.py`
- `docs/project_definition.md`

What was done:

- defined the initial project goal as a `News Intelligence Agent`
- documented the first-version workflow:
  - collect news
  - classify news
  - summarize news
  - analyze impact
- implemented RSS-based news collection in `news_collector.py`
- standardized the core news item fields:
  - `title`
  - `content`
  - `source`
  - `published_at`
- implemented the first rule-based multi-label classifier in `news_classifier.py`
- added early lightweight test scripts for collector and classifier

Why it mattered:

- established the first working pipeline foundation
- provided a simple, explainable baseline before adding LLM and agent layers

## 2026-04-17

### Baseline Pipeline Completion

Updated or created:

- `src/news_summarizer.py`
- `src/test_news_summarizer.py`
- `src/impact_analyzer.py`
- `src/test_impact_analyzer.py`
- `src/main.py`
- `src/config.py`
- `src/agent_app.py`
- `src/test_agent_app.py`

What was done:

- added `summarize_news(news_item: dict) -> str`
- used a simple baseline summarization strategy:
  - prefer `content`
  - truncate when long
  - fall back to `title`
- added `analyze_impact(news_item: dict, tags: list[str]) -> dict`
- created the first impact analysis version with:
  - `why_it_matters`
  - `possible_impact`
- created `src/main.py` to run the end-to-end pipeline
- added `build_result(...)` to assemble structured output
- added `run_news_pipeline() -> list[dict]`
- moved RSS URLs into `src/config.py`
- added `src/agent_app.py` with `run_news_pipeline_tool()`
- added simple test scripts for summarizer, impact analyzer, and tool wrapper

Why it mattered:

- completed the first end-to-end runnable version
- made the project modular enough to be wrapped as an agent tool later

### DeepAgent Integration

Updated or created:

- `src/deepagent_runner.py`
- `src/test_deepagent_runner.py`

What was done:

- integrated `create_deep_agent`
- initialized the chat model with `init_chat_model(...)`
- connected `run_news_pipeline_tool` as a tool
- added a minimal `SYSTEM_PROMPT`
- added a runtime test to verify:
  - the agent can be built
  - `agent.invoke(...)` works
  - the news tool can be called

Why it mattered:

- moved the project from a plain pipeline into an actual agent-enabled prototype

### Rule Classifier Expansion

Updated:

- `src/news_classifier.py`

What was done:

- expanded rule-based tags to include:
  - `Sports`
  - `World`
  - `Society`
- kept the multi-label behavior intact

Why it mattered:

- broadened topic coverage before LLM-based classification was introduced

## 2026-04-18

### LLM Classifier Introduction

Updated or created:

- `src/news_classifier_llm.py`
- `src/test_news_classifier_llm.py`

What was done:

- added an LLM-based classifier as a parallel version
- used LangChain structured output with a Pydantic schema
- kept the existing tag set unchanged
- kept multi-label classification support
- added a comparison test against the rule-based classifier

Why it mattered:

- improved classification quality on ambiguous cases
- preserved the old rule-based version for comparison and fallback

### Rule Classifier Tightening

Updated:

- `src/news_classifier.py`

What was done:

- tightened the `AI` rule
- removed overly broad triggers such as `model`
- replaced them with clearer AI-specific signals like:
  - `artificial intelligence`
  - `llm`
  - `large language model`
  - `generative ai`
  - `machine learning`
  - `chatbot`

Why it mattered:

- reduced obvious false positives where non-AI news was mistakenly tagged as `AI`

### LLM Summarizer Introduction

Updated or created:

- `src/news_summarizer_llm.py`
- `src/test_news_summarizer_llm.py`

What was done:

- added an LLM-based summarizer as a parallel version
- kept the original truncation summarizer unchanged
- added a minimal standalone test with hand-built sample news items

Why it mattered:

- moved summarization from string truncation toward actual event-focused summarization

### Main Pipeline Upgrades

Updated:

- `src/main.py`

What was done:

- switched the main pipeline from rule-based classification to `tag_news_llm(...)`
- switched the main pipeline from the basic summarizer to `summarize_news_llm(...)`
- added debug prints around major steps:
  - before and after `fetch_news(...)`
  - before processing each item
  - before and after classifier
  - before and after summarizer
  - before and after impact analysis
  - after `build_result(...)`

Why it mattered:

- made the main pipeline reflect the newer LLM-based version
- improved observability when debugging delays or runtime issues

### Impact Analyzer Evolution

Updated:

- `src/impact_analyzer.py`

What was done:

- moved from a tag-driven template style toward content-driven heuristic analysis
- changed the logic from immediate `if -> return` branches to a lightweight scoring model
- made `title` carry more weight than `content`
- reduced the influence of `tags` to a supporting signal only
- added event types for:
  - politics / governance
  - safety / crime
  - business / market
  - science / technology
  - society / public attention
  - general fallback
- added a low-confidence fallback path
- later applied a small obituary-focused patch to avoid misrouting public figure death news into science / technology

Why it mattered:

- made the impact analysis more grounded in the actual story text
- improved output quality without introducing an LLM dependency

### Documentation Refresh

Updated or created:

- `README.md`
- `docs/project_summary.md`
- `docs/project_definition.md`
- `docs/development_log.md`
- `docs/document_update_log.md`

What was done:

- rewrote `README.md` for GitHub presentation
- added a clearer project summary document
- replaced garbled content in `project_definition.md`
- aligned the documents with the current architecture:
  - RSS collection
  - LLM classifier
  - LLM summarizer
  - heuristic impact analysis
  - tool wrapper
  - DeepAgent integration

Why it mattered:

- made the repository easier to understand for reviewers, collaborators, and recruiters
- ensured the documentation matched the actual codebase state

## Current Outcome

At this point, the project includes:

- a working RSS-based news pipeline
- both baseline and LLM-upgraded modules
- a content-driven heuristic impact analyzer
- a tool wrapper around the pipeline
- a connected DeepAgent runtime
- refreshed documentation suitable for GitHub presentation
