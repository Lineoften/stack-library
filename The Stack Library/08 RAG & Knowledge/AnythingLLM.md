---
id: ATL027
type: Tool
title: "AnythingLLM"
description: "A polished chat-with-your-documents application. RAG made dead simple."
resource: https://anythingllm.com
name: AnythingLLM
homepage: https://anythingllm.com
repo: https://github.com/Mintplex-Labs/anything-llm
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend's GPU if it has one)
ram: 4GB for the app itself (plus your LLM)
difficulty: 2
interface: Desktop app + Docker server
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [rag, knowledge, chat, demo-ready]
---

# AnythingLLM

> **What it is.** A polished chat-with-your-documents application. RAG made dead simple.

> **Why it exists.** "Can we chat with our documents?" is the most-asked question from organizations starting with AI. Doing this from scratch involves embeddings, vector databases, retrievers, chunking strategies, and a chat UI. AnythingLLM bundles all of it into one app - drag in a PDF, ask questions, see source citations. Available as both a desktop app (single-user) and a Docker server (multi-user), it's the right tool for both individual use and team rollouts.

---

## What it does for a business

**Use it for.** Asking questions of your own documents: policies, manuals, contracts, reports and research, with sources shown. A shared knowledge base for a team.

**What it saves.** Replaces a per-seat knowledge-base add-on. Free (MIT) and runs as a desktop app or a team server.

**Your files.** With a local model, your documents stay on your computer or server. With a cloud model, the passages it finds are sent to that provider with each question.

---

## Stop here if…

- You haven't set up a local LLM yet - install [[Ollama]] first
- You only want the chat experience (no documents) - use [[Open WebUI]] or [[Jan]]
- You need very advanced RAG (custom chunking, hybrid search, reranking) - consider RAGFlow or building with LlamaIndex

---

## Try it in 60 seconds

**Desktop app (easiest):**
1. Download from https://anythingllm.com/download
2. Install (drag to Applications on Mac, run installer on Windows/Linux)
3. Open the app
4. Pick "Ollama" as your LLM provider (auto-detected if running)
5. Create a workspace
6. Drag in a PDF
7. Ask a question

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

**Desktop (recommended for single users):**
- Download `AnythingLLMDesktop-Silicon.dmg` (Apple Silicon) or `AnythingLLMDesktop.dmg` (Intel) from https://anythingllm.com/download
- Drag to Applications
- Launch and walk through the setup wizard

**Docker (for multi-user or server use):**
```bash
# official command from docker/HOW_TO_USE_DOCKER.md in the repo
docker pull mintplexlabs/anythingllm
export STORAGE_LOCATION=$HOME/anythingllm && \
mkdir -p $STORAGE_LOCATION && \
touch "$STORAGE_LOCATION/.env" && \
docker run -d -p 3001:3001 \
  --cap-add SYS_ADMIN \
  -v ${STORAGE_LOCATION}:/app/server/storage \
  -v ${STORAGE_LOCATION}/.env:/app/server/.env \
  -e STORAGE_DIR="/app/server/storage" \
  mintplexlabs/anythingllm
```

Open http://localhost:3001.

### Windows

**Desktop:**
- Download `AnythingLLM_Win.exe` from https://anythingllm.com/download
- Run installer
- Launch and walk through setup

**Docker:**
```powershell
# official command from docker/HOW_TO_USE_DOCKER.md in the repo
docker pull mintplexlabs/anythingllm
$env:STORAGE_LOCATION="$HOME\Documents\anythingllm"; `
If(!(Test-Path $env:STORAGE_LOCATION)) {New-Item $env:STORAGE_LOCATION -ItemType Directory}; `
If(!(Test-Path "$env:STORAGE_LOCATION\.env")) {New-Item "$env:STORAGE_LOCATION\.env" -ItemType File}; `
docker run -d -p 3001:3001 `
  --cap-add SYS_ADMIN `
  -v "$env:STORAGE_LOCATION`:/app/server/storage" `
  -v "$env:STORAGE_LOCATION\.env:/app/server/.env" `
  -e STORAGE_DIR="/app/server/storage" `
  mintplexlabs/anythingllm
```

### Linux

**Desktop AppImage:**
- Download from https://anythingllm.com/download
- `chmod +x` and run

**Docker:**
```bash
# official command from docker/HOW_TO_USE_DOCKER.md in the repo
docker pull mintplexlabs/anythingllm
export STORAGE_LOCATION=$HOME/anythingllm && \
mkdir -p $STORAGE_LOCATION && \
touch "$STORAGE_LOCATION/.env" && \
docker run -d -p 3001:3001 \
  --cap-add SYS_ADMIN \
  -v ${STORAGE_LOCATION}:/app/server/storage \
  -v ${STORAGE_LOCATION}/.env:/app/server/.env \
  -e STORAGE_DIR="/app/server/storage" \
  mintplexlabs/anythingllm
```

---

## First commands that prove it works

There are no commands - everything is GUI. The flow:

1. Launch AnythingLLM
2. **Setup wizard** prompts for:
   - LLM provider (Ollama auto-detected, or pick another)
   - Embedding provider (uses built-in by default - fine)
   - Vector database (built-in LanceDB - fine)
3. Create a workspace (a folder for related documents and chats)
4. Open the workspace
5. Click the upload icon, drag in a PDF, .docx, .txt, .md, or paste a URL
6. Wait for embedding (usually under a minute for typical documents)
7. Ask a question in the chat
8. Answers include source citations - click to see the original passage

---

## What you can build

- A "chat with our docs" workspace per project
- A research assistant fed with industry reports, papers, briefs
- A company knowledge base - drag in everything, ask anything
- A documentation Q&A bot for an internal team
- A reading-assistant for long PDFs (summarize, extract, cross-reference)
- A multi-document research synthesizer

---

## Line of Ten verdict

The clearest way to show local AI to someone new. "Chat with our docs" is the #1 ask from organizations starting their AI journey, and AnythingLLM is the cleanest way to show it, fully local.

The desktop app removes all friction for individual users. The Docker version handles small-team rollouts well. The plugin/agent system is growing.

Trade-offs: the default chunking and retrieval are good enough for 80% of use cases but not state-of-the-art. For complex documents (tables, formulas, multi-column layouts), pre-process with [[Marker]] first to convert PDFs to clean markdown, then ingest that into AnythingLLM. Results jump noticeably.

The Mintplex Labs team is responsive on GitHub issues and shipping updates regularly. Healthy project.

---

## Pairs with

- [[Ollama]] - the default LLM backend
- [[MLX]] - alternative backend for speed on Apple Silicon
- [[Marker]] - pre-process complex PDFs before ingesting (better chunking)
- [[Open WebUI]] - has built-in RAG, but AnythingLLM is more polished for document workflows

---

## Closest alternatives

- **kotaemon** - Strong UI, very good citation handling. [Homepage](https://github.com/Cinnamon/kotaemon)
- **PrivateGPT** - Original "private RAG" project. [Homepage](https://github.com/zylon-ai/private-gpt)
- **RAGFlow** - More advanced parsing, harder setup. [Homepage](https://github.com/infiniflow/ragflow)
- **GPT4All** - Desktop with built-in chat-with-docs. [Homepage](https://www.nomic.ai/gpt4all)
- **[[Open WebUI]]** - Has built-in RAG, less polished for documents.
- **LlamaIndex / Haystack** - Libraries for building custom RAG, not apps.

---

## Gotchas

- **Embedding takes time on first ingest.** A 100-page PDF can take a few minutes. Walk away or use small docs for demos.
- **Default embedding model is local but slow on CPU.** Switch to a faster embedding provider in settings if speed matters.
- **Source citations are good but not perfect.** Sometimes points to nearby chunks instead of the exact passage. Watch for this in demos.
- **The Docker container needs `--cap-add SYS_ADMIN`** on some systems to handle PDF extraction. Without it, ingestion may fail silently.
- **Storage grows with vector embeddings.** A few hundred MB per large workspace is normal. Monitor disk usage.
- **Plugin and agent system is newer.** Stable, but the API may change. Document any custom workflows.

---

## Resources

- **Homepage:** https://anythingllm.com
- **Desktop download:** https://anythingllm.com/download
- **Repo:** https://github.com/Mintplex-Labs/anything-llm
- **Docs:** https://docs.anythingllm.com
- **Discord:** check the homepage for current invite
