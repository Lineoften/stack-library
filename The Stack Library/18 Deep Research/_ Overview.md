---
id: ATL072
type: Category Overview
title: "Deep Research - Overview"
description: "Tools that take a research question, autonomously search many sources, read and crawl the results, and produce a sourced report."
category: Deep Research
tier: Emerging
last-reviewed: 2026-11-10
tags: [overview, deep-research, agents, search, reports]
---

# 18 Deep Research - overview

Tools that take a research question, autonomously search many sources, read and crawl the results, and produce a sourced report. The "give it a question, get a cited analyst-grade report back" class.

---

## The problem this category solves

You have a question that needs real research, not a single LLM guess: "what is the current state of open video models," "compare these three vendors," "what happened in this field over the last quarter." Answering it properly means searching multiple sources, reading them, cross-checking, and writing up findings with citations. That is hours of manual work.

Deep Research tools automate the loop: plan the sub-questions, search, read, synthesize, cite, repeat. The output is a structured report you can actually use.

---

## How this is different from neighbouring categories

| Not to be confused with | The difference |
|---|---|
| [[08 RAG & Knowledge/_ Overview\|08 RAG & Knowledge]] | RAG chats with documents you provide. Deep Research goes out and finds the documents. |
| [[15 Agent Frameworks/_ Overview\|15 Agent Frameworks]] | Those are SDKs you build agents with. Deep Research tools are finished products you run. |
| [[11 Coding Agents/_ Overview\|11 Coding Agents]] | Those write code. Deep Research writes sourced reports. |

---

## The field in 2026

The closed leaders (OpenAI Deep Research, Google Gemini Deep Research, Perplexity) defined the category. Open source has caught up fast, and the local-first path is now genuinely viable.

**DeerFlow** (ByteDance) is the broad, modern entry. A "SuperAgent" framework that researches, codes, and creates, with sub-agents, sandboxed execution, persistent memory, and skills. MIT, model-agnostic, local-first by default.

**GPT-Researcher** is the established specialist. Focused purely on deep research: planner and execution agents produce 2,000-plus-word cited reports, exportable to PDF and Word. Apache 2.0, the most battle-tested option.

**Local Deep Research** (LearningCircuit) is the fully local option. Built to run with Ollama and SearXNG so nothing leaves your computer, while still reaching academic sources (arXiv, PubMed, Semantic Scholar) alongside the web. It pairs directly with a self-hosted SearXNG instance.

**STORM** (Stanford) is the article writer. It researches a topic and produces a long Wikipedia-style structured article rather than an analyst report.

**Answer engines** (Perplexica, now renamed Vane, and morphic) are the lighter cousins: fast Perplexity-style search-and-answer, not long multi-step reports. Useful, but a different weight class.

The category is young and moving fast. Re-review quarterly.

---

## Start here

- **Want the broadest modern framework (research + code + create)?** -> [[DeerFlow]] (DeerFlow: not tested by Line of Ten yet)
- **Want a focused, proven deep-research agent?** -> [[GPT-Researcher]] (GPT-Researcher: not tested by Line of Ten yet)
- **Want fully local, nothing leaving your computer?** -> [[Local Deep Research]] (pairs with a self-hosted SearXNG; not tested by Line of Ten yet)
- **Want a long Wikipedia-style article on a topic?** -> STORM (homepage below)
- **Just want a fast Perplexity-style answer?** -> Perplexica or morphic (homepages below)

---

## The full field

| Tool | Difficulty | Style | Local-capable | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|---|
| [[DeerFlow]] | 3 | Full framework (research + code + create) | Yes | MIT | On-radar | Broad modern SuperAgent framework from ByteDance. |
| [[GPT-Researcher]] | 2 | Focused deep-research agent | Partial | Apache 2.0 | On-radar | The established specialist. Long cited reports. |
| [[Local Deep Research]] | 2 | Fully-local research agent | Yes (Ollama + SearXNG) | MIT | On-radar | Nothing leaves your computer. Academic + web sources. |
| **STORM** | 3 | Wikipedia-style article writer | Partial | MIT | On-radar | Stanford. Long structured articles. [Repo](https://github.com/stanford-oval/storm) |
| **local-deep-researcher** | 2 | Fully-local research agent | Yes (Ollama) | MIT | On-radar | LangChain's local research loop. [Repo](https://github.com/langchain-ai/local-deep-researcher) |
| **SurfSense** | 3 | NotebookLM + Perplexity hybrid | Yes | Apache 2.0 | On-radar | Research + knowledge base hybrid. [Repo](https://github.com/MODSetter/SurfSense) |
| **Perplexica (now Vane)** | 2 | Answer engine (quick) | Yes | MIT | On-radar | Open Perplexity-style search. Renamed Vane; the old URL redirects. [Repo](https://github.com/ItzCrazyKns/Vane) |
| **morphic** | 2 | Answer engine (quick) | Partial | Apache 2.0 | On-radar | Open AI answer engine. [Repo](https://github.com/miurla/morphic) |
| **OpenAI / Gemini / Perplexity Deep Research** | 1 | Cloud | No | Proprietary | Excluded | The closed leaders. Cloud-only, paid. |

---

## Field watch - emerging

- The gap between closed Deep Research and open tools is closing fast. Expect new entrants quarterly.
- Local-first deep research is newly practical because local search (SearXNG) plus capable local models (Nemotron, Qwen) finally make the full loop work offline.
- Quality still trails the closed leaders on hard, ambiguous questions. For mission-critical research, cross-check.

---

## Last reviewed

2026-11-10. Re-review quarterly - this category moves fast.
