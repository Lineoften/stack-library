---
id: ATL029
type: Category Overview
title: "RAG & Knowledge - Overview"
description: "Tools for \"chat with your documents\" - combining LLMs with searchable knowledge stores."
category: RAG & Knowledge
tier: Frequent
last-reviewed: 2026-12-24
tags: [overview, rag, knowledge, search]
---

# 08 RAG & Knowledge - overview

Tools for "chat with your documents" - combining LLMs with searchable knowledge stores. The category that turns a generic chatbot into something that knows your specific data.

---

## The problem this category solves

LLMs are trained on the public internet, frozen at some date, and have no idea what's in your private PDFs, your Notion workspace, your company wiki, or your research folder. RAG (Retrieval-Augmented Generation) fixes this: ingest your documents, embed them, store them, and let an LLM answer questions by *first* retrieving the relevant docs.

This is the most-asked-for category among organizations starting with AI. Almost everyone wants to "chat with our docs."

---

## The field in 2026

**Two tiers: turnkey apps and developer toolkits.**

**Turnkey apps (AnythingLLM, kotaemon, PrivateGPT)** are full applications. Install, open browser, drag files, ask questions. No coding required. This is what we recommend for non-developers and for demos.

**Developer toolkits (LlamaIndex, Haystack, RAGFlow)** are libraries you build on top of. Far more flexible - custom chunking, advanced retrieval, agentic workflows - but require Python work.

**AnythingLLM is Line of Ten's pick.** Polished UI, runs locally, supports many LLM backends, has a desktop app and a server version. Best demo experience.

**kotaemon** is the newcomer worth watching. Cinnamon's open RAG app with strong UI and citation handling.

**PrivateGPT** was the original "RAG you can run at home" project. Still maintained, less polished than AnythingLLM.

**Open Notebook** is the open answer to Google's NotebookLM: the same notebook-grounded-in-your-sources idea, the same audio-overview podcast feature, but local and MIT-licensed. **Khoj** takes a personal-AI angle, connecting to your notes, Obsidian, PDFs, and more. NotebookLM itself is excluded from the Stack Library (closed, cloud-only); these are the open alternatives.

**RAGFlow** is more advanced - deep document parsing, table extraction, harder to set up. Worth it for complex documents.

**The building blocks.** If you build your own retrieval, you need somewhere to store vectors and a model to make them. [[PostgreSQL]] with the pgvector extension keeps embeddings in the same database as the rest of your data, and [[nomic-embed-text]] is a small open embedding model that runs on your own computer. We tested both and recommend them.

**Quality-wise:** all of these depend on the underlying LLM and embedding model. With a strong LLM (Llama 3.3 70B or larger via Ollama), local RAG is competitive with cloud RAG for most use cases. With small models, quality drops noticeably.

---

## Start here

- **Want a working chat-with-docs in 15 minutes?** Use [[AnythingLLM]]
- **Showing it to someone new?** Use [[AnythingLLM]] (best UI for that)
- **Want NotebookLM-style notebooks with AI podcasts, but local?** Use [[Open Notebook]] (not tested by Line of Ten yet)
- **Developer, building custom RAG?** Use LlamaIndex (homepage below)
- **Want vector search in a database you can also use for everything else?** Use [[PostgreSQL]] with pgvector
- **Need a local embedding model?** Use [[nomic-embed-text]]
- **Have complex PDFs with tables/figures?** Use RAGFlow (homepage below)

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[AnythingLLM]] | 2 | Mac / Win / Linux (Desktop + Docker) | MIT | **Yes - in-production** | Best demo experience. Just works. |
| [[Open Notebook]] | 2 | All (Docker) | MIT | On-radar | Open NotebookLM alternative. Notebooks plus AI podcasts. |
| **Khoj** | 3 | All | AGPL v3 | On-radar | Personal AI over your notes; connects to Obsidian. [Repo](https://github.com/khoj-ai/khoj) |
| **kotaemon** | 2 | All (Docker) | Apache 2.0 | On-radar | Strong UI, great citation handling. [Homepage](https://github.com/Cinnamon/kotaemon) |
| **PrivateGPT** | 3 | All | Apache 2.0 | No (overtaken) | Original "private RAG" project. [Homepage](https://github.com/zylon-ai/private-gpt) |
| **RAGFlow** | 4 | All (Docker) | Apache 2.0 | On-radar | Advanced parsing, complex setup. [Homepage](https://github.com/infiniflow/ragflow) |
| [[PostgreSQL]] | 3 | Mac / Win / Linux (+ Docker) | PostgreSQL License | **Yes - in-production** (pgvector: tested) | One database for your data and its embeddings. |
| [[nomic-embed-text]] | 2 | All (Ollama, LM Studio, Python) | Apache 2.0 | **Yes - tested** | Small open embedding model. Add the task prefix. |
| **LlamaIndex** | 4 | All (Python library) | MIT | No (library, not app) | Build custom RAG. [Homepage](https://www.llamaindex.ai) |
| **Haystack** | 4 | All (Python library) | Apache 2.0 | No (library) | Production-grade RAG framework. [Homepage](https://haystack.deepset.ai) |
| **Open WebUI** | 2 | All (Docker) | Open WebUI License (BSD-3 based, branding clause) | Yes - in-production (in [[02 LLM Chat UIs/Open WebUI\|Chat UIs]]) | Has built-in RAG. |
| **GPT4All** | 1 | Mac / Win / Linux | MIT | No (less polished) | Desktop chat-with-docs. [Homepage](https://www.nomic.ai/gpt4all) |
| **NotebookLM** | 1 | Cloud only | Proprietary | Excluded (closed, cloud) | Google's product. The thing this category is the open alternative to. |

---

## Field watch - emerging

- **R2R** - production-RAG framework with built-in evaluation
- **Vectara** - strong but cloud-focused
- **Lightrag** - graph-based RAG variant from HK University (MIT, https://github.com/HKUDS/LightRAG)

---

## Last reviewed

2026-12-24 (PostgreSQL and nomic-embed-text added).
