---
id: ATL049
type: Category Overview
title: "Evaluation & Testing - Overview"
description: "Meta-tools: software for testing, comparing, monitoring, and improving your AI tools and prompts."
category: Evaluation & Testing
tier: Situational
last-reviewed: 2026-11-10
tags: [overview, evaluation, testing, observability]
---

# 13 Evaluation & Testing - overview

Meta-tools: software for testing, comparing, monitoring, and improving your AI tools and prompts. The category that matters most to anyone *building* with AI, not just *using* it.

---

## The problem this category solves

You wrote a prompt. Does it work? On what inputs? With which model? Did your last change improve things or break them? When users complain, can you reproduce what went wrong?

These tools answer those questions. They're the "tests + monitoring + dashboards" layer that traditional software has had for decades, applied to AI.

They matter most when you *evaluate* tools: comparing models, prompts and configurations for your own work.

---

## The field in 2026

**Two layers: pre-production evaluation and runtime observability.**

**Pre-production: Promptfoo, DeepEval.** Test prompts against datasets, compare models, run regression tests. Promptfoo is Line of Ten's pick - clean CLI, YAML configuration, web UI for results, supports local models. DeepEval is more academic-feeling, RAG-focused.

**Runtime: Langfuse, OpenLLMetry, Helicone.** Log every prompt and response in production. Trace agent calls. Build dashboards. Langfuse leads on open self-hosted. OpenLLMetry is OpenTelemetry-compliant - fits standard observability stacks.

**Routing / multi-model: LiteLLM.** Not strictly evaluation, but lives in the same toolchain. Lets you swap models without rewriting code - invaluable when comparing options.

**A sensible split:** Promptfoo for "is this prompt better than that prompt?" Langfuse for any production deployment. LiteLLM for model-swapping convenience.

---

## Start here

- **Comparing prompts or models?** Use [[Promptfoo]]
- **Logging production AI usage?** Use Langfuse (homepage below)
- **Routing requests across multiple models?** Use LiteLLM (homepage below)
- **RAG-specific evaluation?** Use DeepEval (homepage below)

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Promptfoo]] | 2 | All (Node) | MIT | **Yes - in-production** | Test prompts and compare models. CLI + web UI. |
| **Langfuse** | 3 | All (Docker self-host) | MIT | On-radar | Production LLM observability. [Homepage](https://langfuse.com) |
| **OpenLLMetry** | 3 | All (library) | Apache 2.0 | On-radar | OpenTelemetry for LLM apps. [Homepage](https://github.com/traceloop/openllmetry) |
| **LiteLLM** | 2 | All (proxy + library) | MIT | On-radar | Multi-model routing. [Homepage](https://github.com/BerriAI/litellm) |
| **DeepEval** | 3 | All (Python) | Apache 2.0 | No (less polished) | RAG-focused eval. [Homepage](https://github.com/confident-ai/deepeval) |
| **Helicone** | 2 | All (cloud or self-host) | Apache 2.0 | On-radar | LLM observability + caching. [Homepage](https://www.helicone.ai) |
| **Trulens** | 3 | All (Python) | MIT | No (less active) | RAG triad evaluation. [Homepage](https://github.com/truera/trulens) |

---

## Field watch - emerging

- **Inspect (by AISI UK)** - frontier model evaluation framework, sophisticated
- **AgentOps** - observability specifically for agents, growing fast

---

## Last reviewed

2026-11-10.
