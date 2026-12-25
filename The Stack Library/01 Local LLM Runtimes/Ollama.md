---
id: ATL010
type: Tool
title: "Ollama"
description: "The easiest way to download, run, and serve open-source LLMs locally."
resource: https://ollama.com
name: Ollama
homepage: https://ollama.com
repo: https://github.com/ollama/ollama
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 16GB recommended (8GB minimum for small models)
difficulty: 1
interface: CLI + REST API
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-12-24
tags: [foundation, mac-native, openai-compatible, beginner-friendly]
---

# Ollama

> **What it is.** The easiest way to download, run, and serve open-source LLMs locally.

> **Why it exists.** Running an LLM locally used to require Python, virtual environments, model conversion, and patience. Ollama collapses all of that into one binary - install it, type `ollama run gemma4:e2b`, and you have a working model in 30 seconds. It built the same kind of "just works" experience for LLMs that Docker built for servers.

---

## What it does for a business

**Use it for.** A private assistant for the whole business: the engine behind chat, drafting, summarising and document questions, with one command to install and run.

**What it saves.** Free and open source, so no per-seat or per-message fees. One machine can serve the whole team.

**Your files.** Local models keep prompts and documents on your computer. Ollama now also offers optional cloud models, which run on Ollama's servers once you sign in. This library uses the local ones. To switch the cloud off, set `OLLAMA_NO_CLOUD=1` or put `"disable_ollama_cloud": true` in `~/.ollama/server.json` (per https://docs.ollama.com/cloud and https://docs.ollama.com/faq, checked 2026-12-24).

---

## Stop here if…

- You have less than 8GB of RAM (even small models will struggle)
- You only ever want to use cloud APIs (Ollama's optional cloud models need an Ollama account; this library covers the local ones)
- You need to serve hundreds of concurrent users (use vLLM instead for that)

---

## Try it in 60 seconds

```bash
# macOS
brew install ollama
ollama run gemma4:e2b
```

That's it. The model downloads on first run (about 4.6GB for Google's small Gemma 4 E2B, per https://ollama.com/library/gemma4/tags, checked 2026-12-24), then you're chatting. Type a question, get an answer, hit Ctrl+D to exit.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install ollama
# or download the .app from https://ollama.com/download
```

Needs macOS Sonoma (14) or newer. Apple Silicon gets CPU and GPU support; Intel Macs run CPU only (per https://docs.ollama.com/macos, checked 2026-12-24). The latest release is v0.40.25, 19 December 2026 (per https://github.com/ollama/ollama/releases, checked 2026-12-24).

After install, Ollama runs as a background service. To start it manually:
```bash
ollama serve
```

### Windows

```powershell
winget install Ollama.Ollama
# or download the installer from https://ollama.com/download
```

After install, Ollama runs as a background service. Open a terminal and:
```powershell
ollama run gemma4:e2b
```

For GPU acceleration, install your NVIDIA drivers and CUDA toolkit first.

### Linux

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

This installs Ollama and sets up a systemd service. To check status:
```bash
systemctl status ollama
```

For GPU acceleration, install NVIDIA drivers + CUDA, or AMD ROCm drivers, before running the installer.

---

## First commands that prove it works

```bash
# pull a model (one-time download)
ollama pull gemma4:e2b

# chat with it interactively
ollama run gemma4:e2b

# list installed models
ollama list

# remove a model when you're done with it
ollama rm gemma4:e2b

# show what's currently loaded in memory
ollama ps
```

Once you have a model, you can also hit Ollama's API directly (it listens on `localhost:11434` by default):

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "gemma4:e2b",
  "prompt": "Write a haiku about the ocean.",
  "stream": false
}'
```

Ollama is also OpenAI-API compatible at `http://localhost:11434/v1`, so any tool that "speaks ChatGPT" can point at it.

---

## What you can build

- A private chatbot - pair with [[Open WebUI]] for a polished UI
- "Chat with our documents" - pair with [[AnythingLLM]] for full RAG
- AI coding in your terminal - pair with [[Codex CLI]] (its `--oss` mode runs on Ollama; not tested by Line of Ten yet)
- An autonomous coding agent - pair with [[OpenHands]]
- A custom workflow - any script that calls a local API endpoint
- Offline AI on a plane, in a cabin, or during an outage

---

## Line of Ten verdict

The open-source foundation tool. It's the first thing we recommend to anyone starting, because it is fully open source and installs with one command. If you do not need open source, [[LM Studio]] adds a GUI and is free but closed. The combination of "one-command install," "OpenAI-compatible API," and "active development" makes it impossible to beat for everyday open-source local LLM work.

When we want raw speed on Apple Silicon, we reach for [[MLX]]. When we want production-grade serving for many users, we reach for vLLM. For everyday open-source local LLM work, it's Ollama.

---

## Pairs with

- [[Open WebUI]] - the polished chat interface that uses Ollama as its backend
- [[AnythingLLM]] - for chat-with-documents over an Ollama-served model
- [[Codex CLI]] - terminal coding agent that can run on an Ollama model
- [[Aider]] - terminal-based coding agent that can use Ollama
- [[Jan]] - desktop alternative that ships its own runtime

---

## Closest alternatives

- **llama.cpp** - The C++ engine Ollama is built on. More control, more complexity. [Homepage](https://github.com/ggml-org/llama.cpp)
- **LM Studio** - Slick GUI, similar ease of use, free but not open source. See [[LM Studio]].
- **Jan** - Open desktop app, bundles its own runtime. See [[Jan]].
- **GPT4All** - Desktop app with built-in chat. Less mature than Ollama for serving. Last release v3.10.0 (2025-02-25). [Homepage](https://www.nomic.ai/gpt4all)
- **MLX** - Apple Silicon-specific, faster on Macs. See [[MLX]].

---

## Gotchas

- **First run downloads multi-GB models.** Expect a wait. Pre-download in advance if showing it to someone else.
- **Memory usage is sticky.** Once a model is loaded, it stays in RAM until you unload it or another model bumps it. Use `ollama ps` to see what's loaded.
- **Default model storage is large.** On macOS, models live in `~/.ollama/models/`. Can grow to tens of GB fast.
- **Some models require specific prompt formats.** Llama 3.x is forgiving; some smaller models (Phi, Gemma) need their exact chat template to work well. Ollama handles this for officially-supported models.
- **GPU usage on Windows requires driver setup.** Out-of-the-box Ollama on Windows often runs CPU-only until you install proper NVIDIA drivers.

---

## Resources

- **Homepage:** https://ollama.com
- **Docs:** https://docs.ollama.com
- **Model library:** https://ollama.com/library
- **Repo:** https://github.com/ollama/ollama
- **Discord:** https://discord.gg/ollama
- **API docs:** https://docs.ollama.com/api
