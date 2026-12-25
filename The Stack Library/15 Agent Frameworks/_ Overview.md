---
id: ATL054
type: Category Overview
title: "Agent Frameworks - Overview"
description: "Libraries and SDKs for building AI agents - not end-user agent products."
category: Agent Frameworks
tier: Emerging
last-reviewed: 2026-12-24
tags: [overview, agent, framework, developer]
---

# 15 Agent Frameworks - overview

Libraries and SDKs for *building* AI agents - not end-user agent products. Different from [[11 Coding Agents/_ Overview|Coding Agents]] (#11). Coding agents are tools you use. Agent frameworks are tools you use to build your own agents.

This category sits late in the list because the field is **hype-heavy and substance-light** in 2026 for most everyday use cases. It is listed for completeness and for the rare cases where building a custom agent makes sense.

---

## The problem this category solves

You want to build a multi-step AI workflow: research a topic, generate options, evaluate them, take an action, report back. You could code all of this yourself (often the right answer). Or you could use a framework that gives you abstractions for tools, memory, multi-agent coordination, and step management.

Frameworks are useful when:
- You're building a complex agent with many tools and steps
- You want multi-agent coordination (multiple agents collaborating)
- You're prototyping and want fast iteration on agent designs

Frameworks are often *not* useful when:
- A simple LLM-with-a-loop would do the job
- The framework's abstractions don't fit your problem
- You'd spend more time fighting the framework than building the agent

---

## The field in 2026

**The honest take:** most agent frameworks add complexity without proportional value for typical work. A well-prompted LLM in a loop, with a few function tools, often beats a framework-based solution.

**smolagents (HuggingFace)** is the antidote. Minimal, code-execution-based agents. The framework you reach for when you want an agent without ceremony. **Line of Ten's pick.**

**CrewAI** has gained mindshare for multi-agent coordination ("a team of agents collaborating"). The use cases are narrower than the marketing suggests.

**AutoGen (Microsoft)** was conversation-driven and used in research more than production. It is now archived (see the correction below).

> **Correction (2026-11-10).** AutoGen is now archived and no longer maintained by Microsoft, per its README (https://github.com/microsoft/autogen). Microsoft points new users to Microsoft Agent Framework (https://github.com/microsoft/agent-framework, MIT).

**LangGraph (LangChain)** is a graph-based agent runtime. Powerful but complex. Most people who try it end up writing less framework code over time.

**OpenAI Agents SDK** is the OpenAI offering. Tied to OpenAI's models primarily, not a strong fit for local-first work.

**Pydantic AI** is the newer entrant focused on type safety and structured outputs. Worth watching.

**[[Google ADK]]** (Agent Development Kit, Apache 2.0) is Google's code-first framework. ADK 2.0 adds a graph-based workflow runtime, agent-to-agent task handoff, tool confirmation and built-in evaluation. It is tuned for Gemini but runs local models through LiteLLM; in testing, ADK itself sent nothing outside. Bigger than smolagents, and worth it when you need workflows, approvals or evaluation.

---

## Start here

- **Want to build a minimal agent without ceremony?** Use [[smolagents]]
- **Need multi-agent coordination?** Use CrewAI (homepage below) - but think twice
- **Building a complex graph-based workflow?** Use [[Google ADK]], or LangGraph (homepage below)
- **Want evaluation and human approval steps built in?** Use [[Google ADK]]
- **Honestly just need an LLM in a loop with tools?** Don't use a framework. Write the loop yourself.

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[smolagents]] | 2 | All (Python) | Apache 2.0 | **Yes - tested** | Minimal, code-execution-based. The Line of Ten pick. |
| [[Google ADK]] | 3 | All (Python 3.11+; also Java, Kotlin, Go, TypeScript) | Apache 2.0 | **Yes - tested** | Google's framework: workflow graphs, evaluation, dev UI. Runs local models via LiteLLM. |
| **CrewAI** | 3 | All (Python) | MIT | On-radar (skeptical) | Multi-agent coordination. Heavy abstractions. [Homepage](https://github.com/crewAIInc/crewAI) |
| **AutoGen** | 3 | All (Python) | MIT | On-radar | Microsoft's framework, research-leaning. Archived; successor is Microsoft Agent Framework. [Homepage](https://github.com/microsoft/autogen) |
| **LangGraph** | 4 | All (Python) | MIT | No (too complex for most cases) | Graph-based agent runtime. [Homepage](https://github.com/langchain-ai/langgraph) |
| **Pydantic AI** | 2 | All (Python) | MIT | On-radar | Type-safe agent framework. [Homepage](https://github.com/pydantic/pydantic-ai) |
| **OpenAI Agents SDK** | 2 | All (Python) | MIT | No (OpenAI-centric) | OpenAI's official agent SDK. [Homepage](https://github.com/openai/openai-agents-python) |
| **LangChain** | 3 | All (Python, JS) | MIT | No (too much surface area) | The original LLM framework. [Homepage](https://github.com/langchain-ai/langchain) |

---

## Field watch - emerging

- **Anthropic's Computer Use** approach - running agents that control desktop apps
- **MCP (Model Context Protocol)** - Anthropic's standard for tool integration; multiple frameworks adopting it

---

## Last reviewed

2026-12-24 (Google ADK added).
