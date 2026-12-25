---
id: ATL015
type: Category Overview
title: "LLM Chat UIs - Overview"
description: "The chat interface for your local LLMs."
category: LLM Chat UIs
tier: Core
last-reviewed: 2026-11-10
tags: [overview, llm, ui]
---

# 02 LLM Chat UIs - overview

The chat interface for your local LLMs. Where a runtime like [[01 Local LLM Runtimes/Ollama|Ollama]] gives you the engine, a chat UI gives you something that looks and feels like ChatGPT - but running entirely on your computer.

---

## The problem this category solves

[[01 Local LLM Runtimes/Ollama|Ollama]] in a terminal works, but it's not the experience you'd give a colleague or use for daily work. You want a browser-based chat with conversation history, file uploads, system prompts, model switching, and ideally RAG built in.

That's what these tools deliver.

---

## The field in 2026

**Open WebUI dominates.** Polished, feature-complete, actively developed. Docker install, OpenAI-compatible. It's the chat UI we recommend to most people.

**Jan is the desktop-native challenger.** Tauri app, Apache 2.0, bundles a llama.cpp runtime. The "double-click and chat" experience. Less powerful than Open WebUI but easier to teach.

**LibreChat is the multi-model power user choice.** Connects to local *and* cloud LLMs in one interface. If you want to compare Llama vs Claude vs GPT side by side, LibreChat is built for it.

**AnythingLLM crosses categories.** It's a chat UI *and* a RAG system. We list it primarily in [[08 RAG & Knowledge/_ Overview|08 RAG & Knowledge]] but it deserves a mention here.

**Closed-source alternatives** (MSTY) are slicker out of the box but excluded as picks on principle. [[LM Studio]] is the one exception we make: free, closed, and our pick for a local model server; its card is in 01.

The field is mature. Pick based on whether you want a web app (Open WebUI), a desktop app (Jan), or a multi-model hub (LibreChat).

---

## Start here

- **First-time setup, want it working in 10 minutes?** Use [[Jan]]
- **Setting up for a team or want max features?** Use [[Open WebUI]]
- **Need to compare local vs cloud models?** Use LibreChat (homepage below)
- **Want chat + RAG in one tool?** Use [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]]

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Open WebUI]] | 2 | All (Docker) | Open WebUI License (BSD-3 based, branding clause) | **Yes - in-production** | The polished, full-featured chat UI. |
| [[Jan]] | 1 | Mac / Win / Linux | Apache 2.0 | **Yes - tested** | Desktop app, double-click and chat. |
| [[OpenJarvis]] | 2 | Mac / Win / Linux | Apache 2.0 | **Yes - tested** | Stanford's local-first assistant with agents and an energy and cost dashboard. |
| **LibreChat** | 3 | All (Docker) | MIT | No (heavy for most setups) | Multi-model, polished, complex. [Homepage](https://librechat.ai) |
| **AnythingLLM** | 2 | All | MIT | Yes (in [[08 RAG & Knowledge/AnythingLLM\|RAG]] category) | Chat + RAG combined. |
| **Big-AGI** | 2 | All | MIT | No | Power-user features, less polish. [Homepage](https://big-agi.com) |
| **Chatbot UI** | 2 | All | MIT | No | Clean, minimal, inactive: no push since 2024-08-03. [Homepage](https://github.com/mckaywrigley/chatbot-ui) |
| **MSTY** | 1 | Mac / Win / Linux | Proprietary | Excluded (not OSS) | Slickest GUI, closed source. [Homepage](https://msty.ai) |

---

## Field watch - emerging

- **Hollama** - minimalist Svelte-based UI. Lightweight alternative to Open WebUI.
- **page-assist** - browser extension that adds local LLM chat to any page.

---

## Last reviewed

2026-11-10 (licences, links and activity re-checked; no hands-on retest).
