# News Intelligence Agent - Project Definition

## Version 1 Goal

Build a lightweight `News Intelligence Agent` that can automatically process recent news and produce structured outputs that are useful for analysis.

The first version focuses on a simple but complete workflow:

1. collect recent news
2. classify each story
3. generate a short summary
4. explain why the story matters
5. estimate possible impact

## Input

Each news item should follow this structure:

- `title`
- `content`
- `source`
- `published_at`

## Output

Each processed result should include:

- `title`
- `source`
- `published_at`
- `tags`
- `summary`
- `why_it_matters`
- `possible_impact`

## Core Categories

The project currently works with this tag set:

- `AI`
- `Business`
- `Politics`
- `Science`
- `Security`
- `Sports`
- `World`
- `Society`

## First-Version News Source

Use RSS feeds as the first input source for news collection.

This keeps the first version lightweight, easy to test, and easy to expand later.

## First-Version Workflow

### 1. Collect News

Responsibilities:

- read RSS feeds
- fetch recent entries
- normalize results into structured news items

### 2. Classify News

Responsibilities:

- assign one or more tags to each news item
- support multi-label classification
- keep output within the project's predefined tag set

Implementation path:

- start with a rule-based classifier
- evolve to an LLM-based classifier

### 3. Summarize News

Responsibilities:

- generate a short summary for each news item
- focus on the core event
- keep the summary concise and readable

Implementation path:

- start with a simple truncation-based baseline
- evolve to an LLM-based summarizer

### 4. Analyze Impact

Responsibilities:

- explain why the story matters
- estimate the possible impact
- keep the analysis short and structured

Implementation path:

- start with simple heuristic logic
- use news content as the main analysis basis
- leave room for a future LLM-based impact module

## Result Template

```python
{
    "title": "...",
    "source": "...",
    "published_at": "...",
    "tags": ["..."],
    "summary": "...",
    "why_it_matters": "...",
    "possible_impact": "..."
}
```

## Technical Direction

The project is being developed in stages:

- Python for core implementation
- RSS ingestion for first-version data collection
- LangChain + Gemini for LLM-based modules
- DeepAgents for agent integration

## Evolution Strategy

The project is intentionally built as an incremental system:

### Stage 1: Baseline Pipeline

- RSS collection
- rule-based classification
- basic summary generation
- simple impact analysis

### Stage 2: LLM Upgrades

- LLM classifier
- LLM summarizer
- improved content-driven impact analysis

### Stage 3: Agent Integration

- wrap the pipeline as a tool
- connect it to a DeepAgent runtime
- define a news-specific agent role through a system prompt

## Design Principles

- keep the first version simple
- prefer a working end-to-end pipeline over a complex design
- preserve earlier baseline modules while upgrading key steps
- make each module independently testable
- keep the system easy to extend into a richer agent workflow later
