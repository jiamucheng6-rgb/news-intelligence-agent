# News Intelligence Agent

A lightweight news analysis project that started as a Python pipeline and evolved toward an agent-based workflow with DeepAgents.

The project collects recent news from RSS feeds, classifies each item, generates a short summary, explains why it matters, and estimates possible impact. The current version also exposes the pipeline as a tool for a DeepAgent-powered `News Intelligence Agent`.

## Project Goal

Build a practical news intelligence workflow that can:

- collect recent news from RSS feeds
- classify news into meaningful tags
- generate short summaries
- explain why a story matters
- estimate possible impact
- expose the workflow as an agent tool

## Current Features

- RSS news collection via `feedparser`
- Structured news item format:
  - `title`
  - `content`
  - `source`
  - `published_at`
- Multi-label news classification
- Parallel evolution from:
  - rule-based classifier
  - LLM-based classifier
- Parallel evolution from:
  - truncation-based summarizer
  - LLM-based summarizer
- Heuristic impact analysis that is driven mainly by news content rather than tags
- End-to-end pipeline runner in `src/main.py`
- Tool wrapper for agent use
- DeepAgents integration with:
  - model initialization
  - tool registration
  - system prompt
- Minimal runtime tests for both the pipeline pieces and the agent runtime

## Project Structure

```text
news-intelligence-agent/
├─ README.md
├─ docs/
│  ├─ development_log.md
│  └─ project_definition.md
└─ src/
   ├─ agent_app.py
   ├─ config.py
   ├─ deepagent_runner.py
   ├─ impact_analyzer.py
   ├─ main.py
   ├─ news_classifier.py
   ├─ news_classifier_llm.py
   ├─ news_collector.py
   ├─ news_summarizer.py
   ├─ news_summarizer_llm.py
   ├─ test_agent_app.py
   ├─ test_deepagent_runner.py
   ├─ test_impact_analyzer.py
   ├─ test_news_classifier.py
   ├─ test_news_classifier_llm.py
   ├─ test_news_collector.py
   ├─ test_news_summarizer.py
   └─ test_news_summarizer_llm.py
```

## Main Pipeline

The current main pipeline is:

1. Read RSS sources from `src/config.py`
2. Fetch news via `fetch_news(...)`
3. Classify each item with the LLM classifier `tag_news_llm(...)`
4. Summarize each item with the LLM summarizer `summarize_news_llm(...)`
5. Analyze impact with `analyze_impact(...)`
6. Assemble a final structured result

The final output for each news item contains:

- `title`
- `source`
- `published_at`
- `tags`
- `summary`
- `why_it_matters`
- `possible_impact`

## Tech Stack

- Python
- `feedparser`
- LangChain
- Gemini via `langchain-google-genai`
- DeepAgents / `deepagents`

## Version Evolution

This project intentionally evolved in stages:

1. Rule-based pipeline
   - RSS collection
   - keyword-based classification
   - truncation-based summary
   - tag-driven impact templates

2. LLM-enhanced pipeline
   - LLM classification with structured output
   - LLM summary generation
   - content-driven heuristic impact analysis

3. Agent integration
   - tool wrapper around the pipeline
   - DeepAgent creation with model, tool, and system prompt
   - minimal invoke test to confirm the runtime is actually connected

This progression is the main idea of the project: moving from a standard pipeline toward an agentized workflow without throwing away earlier modules.

## Installation

Create and activate an environment first. Then install the required packages.

```powershell
python -m pip install -U deepagents langchain langchain-google-genai feedparser
```

You also need a Gemini API key:

```powershell
$env:GOOGLE_API_KEY="your_api_key"
```

If you are using Anaconda, activate your environment before running the project:

```powershell
conda activate deepagents
```

## Run the Pipeline

Run the current end-to-end pipeline:

```powershell
python src/main.py
```

## Run Individual Tests

Collector test:

```powershell
python src/test_news_collector.py
```

Rule-based classifier test:

```powershell
python src/test_news_classifier.py
```

LLM classifier comparison test:

```powershell
python src/test_news_classifier_llm.py
```

Basic summarizer test:

```powershell
python src/test_news_summarizer.py
```

LLM summarizer test:

```powershell
python src/test_news_summarizer_llm.py
```

Impact analyzer test:

```powershell
python src/test_impact_analyzer.py
```

Agent tool test:

```powershell
python src/test_agent_app.py
```

DeepAgent runtime test:

```powershell
python src/test_deepagent_runner.py
```

## Example Output

Example shape of one processed result:

```python
{
    "title": "Finance ministers raise concerns about a new AI model",
    "source": "Example Tech",
    "published_at": "2026-04-18",
    "tags": ["AI", "Security", "Business"],
    "summary": "Officials raised concerns that the new AI model could create serious cybersecurity risks in financial systems.",
    "why_it_matters": "This matters because it points to how science or technology developments could influence real-world decisions, capabilities, or risks.",
    "possible_impact": "Possible impact: wider adoption in some areas, more scrutiny in others, and follow-up discussion about oversight or practical use."
}
```

The exact wording will vary when the LLM-based modules are used.

## DeepAgent / DeepAgents Integration

The agent integration is intentionally minimal and focused:

- `src/agent_app.py`
  - exposes `run_news_pipeline_tool()`
- `src/deepagent_runner.py`
  - initializes the chat model
  - builds the DeepAgent
  - registers the pipeline tool
  - sets a small `system_prompt`

Current model setup uses Gemini through:

```python
init_chat_model(model="google_genai:gemini-2.5-flash-lite")
```

The current agent test confirms that:

- the DeepAgent can be created
- `agent.invoke(...)` works
- the agent can call the news tool
- the final answer starts reflecting the intended `News Intelligence Agent` role

## Current Status

Current status: working prototype

What is already working:

- collection -> classification -> summary -> impact pipeline
- LLM-based classifier and summary modules
- content-driven heuristic impact analysis
- agent tool wrapper
- DeepAgent runtime connection

What is still prototype-level:

- no persistence layer
- no UI
- no evaluation harness
- no caching, retries, or request management around LLM calls
- limited prompt tuning for classification and summary quality

## Limitations

- RSS source list is still small
- LLM quality depends on API availability and prompt quality
- classification boundaries can still drift on edge cases
- impact analysis is still heuristic, not model-generated
- no test framework yet; current tests are lightweight runnable scripts
- no batching or async processing, so LLM-backed pipeline steps can be slow

## Roadmap

- improve LLM classification boundaries, especially for borderline categories
- add a dedicated LLM-based impact analysis module
- introduce caching and timing instrumentation for LLM calls
- expand RSS sources and domain coverage
- add formal tests with `pytest`
- add persistence or export options
- support a richer agent workflow beyond one pipeline tool

## Why This Project Matters

This project is a good example of an engineering path that starts with simple, explainable pipeline logic and then incrementally upgrades key steps with LLMs and agent tooling.

Instead of jumping directly to a fully agentic system, it shows a more practical progression:

- build the pipeline first
- validate each module independently
- replace brittle parts with LLM-powered versions
- wrap the pipeline as a tool
- connect it to an agent runtime

That progression is the core story of the repository.
