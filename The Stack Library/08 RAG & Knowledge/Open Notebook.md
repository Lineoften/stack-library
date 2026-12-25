---
id: ATL028
type: Tool
title: "Open Notebook"
description: "An open source, privacy-focused alternative to Google's NotebookLM. Upload your sources (PDFs, video, audio, web pages), then chat with them, summarize them, and generate podcasts from them."
resource: https://www.open-notebook.ai
name: Open Notebook
homepage: https://www.open-notebook.ai
repo: https://github.com/lfnovo/open-notebook
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: 4GB+ for the app; model-dependent
difficulty: 2
interface: Web UI (Docker)
status: on-radar
first-added: 2026-05-20
last-reviewed: 2026-11-10
tags: [rag, knowledge, notebooklm-alternative, podcast, privacy]
---

# Open Notebook

> **What it is.** An open source, privacy-focused alternative to Google's NotebookLM. Upload your sources (PDFs, video, audio, web pages), then chat with them, summarize them, and generate podcasts from them.

> **Why it exists.** NotebookLM is genuinely useful and genuinely closed: a Google product, cloud-only, with your sources sitting on Google's servers. Open Notebook rebuilds the experience as software you run yourself. Same core idea (a notebook grounded in sources you provide), same standout feature (audio overviews, the AI-podcast format), but local, MIT-licensed, and able to run on your own models. It is the answer to "I like NotebookLM but I will not put my research on Google's servers."

---

## What it does for a business

**Use it for.** Research notebooks over your own sources (PDFs, audio, web pages), with summaries and spoken audio overviews. A private alternative to a cloud notebook tool. We have not tested it.

**What it saves.** Free (MIT), with no subscription. The cloud original keeps your sources on its provider's servers; this does not.

**Your files.** Sources stay on your own infrastructure when you run it with a local model.

---

## Stop here if...

- You want the agent to go and find sources for you. That is deep research, see [[18 Deep Research/_ Overview|18 Deep Research]]. Open Notebook works with sources you provide.
- You will not run Docker. Open Notebook's deployment is Docker-based.
- You only need plain document chat with no extras. [[AnythingLLM]] is lighter for that.

---

## Try it in 60 seconds

```bash
# download the compose file, set an encryption key, run it
curl -O https://raw.githubusercontent.com/lfnovo/open-notebook/main/docker-compose.yml
docker compose up -d
```

Then open `http://localhost:8502`. (Check the repo for the current compose file and required environment variables.)

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

Open Notebook is Docker-based on every platform.

### macOS / Windows / Linux

```bash
# 1. get the compose file from the repo
curl -O https://raw.githubusercontent.com/lfnovo/open-notebook/main/docker-compose.yml

# 2. set an encryption key (the app requires one; see the repo README)

# 3. start it
docker compose up -d

# 4. open the web UI
# http://localhost:8502
```

### Running it fully local with Ollama

The repo ships `examples/docker-compose-ollama.yml` for an Ollama-backed setup, so the AI runs locally with no API costs. Use that compose file instead of the default to keep everything on your computer.

```bash
# clone for the example compose files
git clone https://github.com/lfnovo/open-notebook
cd open-notebook
docker compose -f examples/docker-compose-ollama.yml up -d
```

Requires Docker Desktop (macOS/Windows) or Docker Engine (Linux).

---

## First commands that prove it works

There are no commands beyond `docker compose up`. The flow is GUI:

1. Open `http://localhost:8502`
2. Create a notebook
3. Add sources: drag in PDFs, paste web URLs, add video or audio
4. Wait for ingestion
5. Chat with the sources, or generate a summary
6. Try the standout feature: generate a podcast from the notebook (multi-speaker audio overview)

---

## What you can build

- A private NotebookLM: research notebooks grounded in your own documents
- Audio overviews: turn a research notebook into a multi-speaker podcast
- Summaries and structured notes from dense source material
- A shared "chat with our documents" workspace that runs on your infrastructure
- Audio versions of research for review while away from the screen

---

## Line of Ten verdict

Not tested by Line of Ten yet. Open Notebook is the clearest open answer to "NotebookLM but local." It has two strong uses: a private research workspace, and the podcast feature for turning research or articles into audio.

It pairs naturally with [[AnythingLLM]] in the [[_ Overview|RAG and Knowledge]] category: AnythingLLM is our proven document-chat pick; Open Notebook adds the notebook structure and the audio-overview feature. The two overlap but serve slightly different moments.

The honest caveat: it is Docker-only and the project is younger than AnythingLLM. Test the Ollama compose path for the fully-local story before relying on it.

---

## Pairs with

- [[01 Local LLM Runtimes/Ollama|Ollama]] - local model backend (use the Ollama compose file)
- [[AnythingLLM]] - the proven document-chat pick; Open Notebook adds notebooks plus podcasts
- [[12 Document & OCR/Marker|Marker]] - pre-process complex PDFs before adding them as sources
- [[06 Voice & TTS/Kokoro|Kokoro]] - related audio work; Open Notebook handles its own podcast generation

---

## Closest alternatives

- **NotebookLM** - the closed, cloud-only Google original. Excluded from the Stack Library on principle.
- **[[AnythingLLM]]** - lighter, proven, document-chat focused, no podcast feature.
- **Khoj** - personal AI over your notes, connects to Obsidian and more. [Repo](https://github.com/khoj-ai/khoj)
- **SurfSense** - NotebookLM plus Perplexity hybrid. [Repo](https://github.com/MODSetter/SurfSense)
- **Podcastfy** - focused purely on the document-to-podcast feature.

---

## Gotchas

- **Docker-only.** No native install path. Docker Desktop or Docker Engine required.
- **Encryption key required.** The app needs one set at deploy time. Read the repo README before first run.
- **Two compose files.** The default and the Ollama example. Use the Ollama one for the fully-local story.
- **Younger than AnythingLLM.** Capable but less battle-tested. Pin a version for important work.
- **Podcast quality varies by model.** The audio overview is only as good as the underlying LLM and TTS. Test before relying on it for anything customers will see.

---

## Resources

- **Homepage:** https://www.open-notebook.ai
- **Repo:** https://github.com/lfnovo/open-notebook
- **Ollama setup:** `examples/docker-compose-ollama.yml` in the repo
