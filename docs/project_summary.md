# Project Summary

## Overview

`News Intelligence Agent` is a lightweight news analysis project built with Python, LangChain, Gemini, and DeepAgents.

The project starts from a traditional pipeline and gradually evolves into an agent-enabled workflow. It collects recent news from RSS feeds, classifies each story, generates a short summary, explains why the story matters, and estimates its possible impact.

## Project Goal

The main goal is to build a practical news intelligence workflow that can:

- collect recent news
- classify news into meaningful categories
- generate concise summaries
- explain why a story matters
- estimate possible impact
- expose the workflow as a tool for an agent

## What Has Been Built

### 1. News Collection

- RSS-based collection through `feedparser`
- Standardized news item structure:
  - `title`
  - `content`
  - `source`
  - `published_at`

### 2. News Classification

Two classifier versions currently exist in parallel:

- Rule-based classifier
  - quick baseline
  - keyword-driven
- LLM-based classifier
  - better semantic classification
  - structured output
  - multi-label support

### 3. News Summarization

Two summarizer versions currently exist in parallel:

- Basic summarizer
  - simple truncation-based baseline
- LLM summarizer
  - short news-style summary
  - better at capturing the core event

### 4. Impact Analysis

- Content-driven heuristic impact analysis
- Focuses on:
  - `why_it_matters`
  - `possible_impact`
- Uses signals from title, content, and tags
- Designed to stay lightweight and explainable

### 5. Main Pipeline

The current main pipeline:

1. read RSS URLs from config
2. fetch news
3. classify news with the LLM classifier
4. summarize news with the LLM summarizer
5. analyze impact
6. build structured output

### 6. Agent Integration

The project has already been wrapped into an agent-friendly structure:

- `run_news_pipeline_tool()` exposes the pipeline as a tool
- `build_agent()` creates a DeepAgent instance
- the agent is configured with:
  - model
  - tool
  - system prompt

This means the project is no longer only a standalone pipeline; it has already moved into an agentized architecture.

## Current Architecture

At a high level, the project is organized into these layers:

- data ingestion
- classification
- summarization
- impact analysis
- pipeline orchestration
- tool wrapper
- DeepAgent runtime integration

## Tech Stack

- Python
- feedparser
- LangChain
- langchain-google-genai
- Gemini
- DeepAgents / deepagents

## Evolution Path

One of the strongest parts of this project is its evolution path:

### Stage 1: Pipeline Baseline

- RSS collection
- rule-based classification
- basic summary generation
- simple impact template

### Stage 2: LLM Upgrades

- LLM-based classification
- LLM-based summarization
- improved content-driven impact analysis

### Stage 3: Agent Integration

- toolized pipeline
- DeepAgent creation
- runtime invoke test
- role-oriented agent behavior

This progression shows how a simple automation script can be turned into a more agent-oriented system step by step.

## Current Strengths

- clear modular structure
- easy to understand and extend
- supports both baseline and upgraded implementations
- demonstrates practical LLM integration
- demonstrates early DeepAgent integration
- suitable as a portfolio or learning project

## Current Limitations

- still a prototype, not a production system
- no database or persistence layer
- no UI
- limited RSS source coverage
- no caching or retry layer for LLM calls
- testing is still script-based rather than full framework-based
- impact analysis is heuristic rather than LLM-generated

## Next Upgrade Directions

- improve category boundaries in the LLM classifier
- add an LLM-based impact analyzer
- introduce caching and timing logs for model calls
- add formal tests with `pytest`
- expand RSS sources
- add storage or export options
- support richer agent workflows

## Final Note

This project is valuable not because it is already a finished product, but because it clearly demonstrates a strong engineering path:

- start with a simple working pipeline
- validate each part independently
- replace brittle parts with LLM modules
- keep old versions for comparison
- wrap the system into an agent tool
- connect it to a real agent runtime

That makes it a good example of practical AI application development rather than a purely conceptual demo.
