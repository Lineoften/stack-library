---
id: ATL095
type: Tool
title: "LM Studio"
description: "A free desktop app and local server for running open models, with a chat window, a CLI and an OpenAI-compatible API."
resource: https://lmstudio.ai
name: LM Studio
homepage: https://lmstudio.ai
repo: https://github.com/lmstudio-ai/lms
license: Proprietary (free, including for work); lms CLI and SDKs MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 16GB+ recommended (8GB Macs work with small models)
difficulty: 1
interface: Desktop app + CLI (lms) + REST and OpenAI-compatible API
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [foundation, mac-native, openai-compatible, beginner-friendly, mlx, llama-cpp]
---

# LM Studio

> **What it is.** A free desktop app for downloading and running open models on your own computer. It has a chat window, a command line tool called `lms`, and a local server that speaks the OpenAI API.

> **Why it exists.** Finding the right model file, picking a quantisation and wiring it to other tools used to take an afternoon. LM Studio puts model search, download, chat and a local server in one app. It runs llama.cpp (GGUF) models on Mac, Windows and Linux, and Apple's MLX models on Apple Silicon (per https://lmstudio.ai/docs/app, checked 2026-12-24).

---

## What it does for a business

**Use it for.** One local model server on your computer. Coding agents, scripts and chat tools all point at the same address on `localhost:1234`. With local models, your prompts and files never leave the computer.

**What it saves.** The app is free, at home and at work, with no commercial licence to request (per https://lmstudio.ai/blog/free-for-work, checked 2026-12-24). The terms say some features may be paid, by subscription or credits (per https://lmstudio.ai/app-terms, checked 2026-12-24).

**Your files.** LM Studio can run fully offline once you have the model files (per https://lmstudio.ai/docs/app/system-requirements, checked 2026-12-24). The server listens on 127.0.0.1 only unless you change it.

---

## Stop here if…

- You want only open source software. The app is closed source; its terms call the source code a trade secret (per https://lmstudio.ai/app-terms, checked 2026-12-24). Use [[Ollama]] instead.
- You have an Intel Mac. LM Studio needs Apple Silicon and macOS 14.0 or newer (per https://lmstudio.ai/docs/app/system-requirements, checked 2026-12-24).
- You need to serve hundreds of users at once. Use vLLM for that.

---

## Try it in 60 seconds

1. Download the app from https://lmstudio.ai/download and open it.
2. In the terminal:

```bash
lms get google/gemma-4-e2b
lms chat
```

`lms get` downloads Google's small Gemma 4 E2B, 4.20 GB in LM Studio's catalogue (per https://lmstudio.ai/models/gemma-4, checked 2026-12-24). `lms chat` starts a chat in the terminal. You can do the same in the app's chat window with no commands at all.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

The current version is 0.4.32 (build 3), released 19 December 2026, for macOS (Apple Silicon), Windows (x64 and ARM64) and Linux (x64 and ARM64) (per https://lmstudio.ai/download and https://lmstudio.ai/changelog/lmstudio, checked 2026-12-24).

### macOS

Download the DMG from https://lmstudio.ai/download and drag LM Studio to Applications. Needs Apple Silicon (M1 or later) and macOS 14.0 or newer. 16GB of RAM is recommended; 8GB Macs work with smaller models and shorter context (per https://lmstudio.ai/docs/app/system-requirements, checked 2026-12-24).

### Windows

Download the installer from https://lmstudio.ai/download. x64 PCs need a CPU with AVX2; ARM (Snapdragon X Elite) is also supported. At least 16GB of RAM and 4GB of dedicated VRAM are recommended (per https://lmstudio.ai/docs/app/system-requirements, checked 2026-12-24).

### Linux

Download the AppImage from https://lmstudio.ai/download, make it executable (`chmod +x` on the file) and run it.

Ubuntu 20.04 or newer is required; versions newer than 22 are not well tested (per https://lmstudio.ai/docs/app/system-requirements, checked 2026-12-24).

### Headless server (no app window)

`llmster` is LM Studio's headless daemon for servers and CI (per https://lmstudio.ai/docs/developer/core/headless, checked 2026-12-24).

```bash
# macOS and Linux
curl -fsSL https://lmstudio.ai/install.sh | bash
```

```powershell
# Windows
irm https://lmstudio.ai/install.ps1 | iex
```

Then start it with `lms daemon up` and `lms server start`.

### The lms command

`lms` ships with the app. Run LM Studio once before you use it (per https://lmstudio.ai/docs/cli, checked 2026-12-24).

---

## First commands that prove it works

```bash
lms get google/gemma-4-e2b   # search for and download a model
lms ls                       # list the models on disk
lms load                     # pick a model to load into memory
lms ps                       # show what is loaded now
lms server start             # start the local API server
```

`lms load` with no name asks you to choose. You can also give it the model key that `lms ls` shows, and options such as `--context-length 4096` or `--gpu max` (per https://lmstudio.ai/docs/cli/local-models/load, checked 2026-12-24).

With the server running, any OpenAI client can use it by changing the base URL to `http://localhost:1234/v1` (per https://lmstudio.ai/docs/developer/openai-compat, checked 2026-12-24):

```bash
curl http://localhost:1234/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "the model identifier shown by lms ps",
    "messages": [{"role": "user", "content": "Write a haiku about the ocean."}]
  }'
```

The server also offers `/v1/responses`, `/v1/embeddings` and `/v1/models`, plus Anthropic-compatible endpoints and its own REST API (per https://lmstudio.ai/docs/developer/core/server, checked 2026-12-24).

---

## What you can build

- One local model server for coding agents such as [[Hermes Agent]], [[opencode]] and [[Pi]]
- Repeatable model measurements from a script that calls `localhost:1234`
- A private chat window for the team, with documents and MCP tools
- Your own apps on the SDKs: `lmstudio-js` (npm `@lmstudio/sdk`, MIT) and `lmstudio-python` (`pip install lmstudio`, MIT) (per https://github.com/lmstudio-ai/lmstudio-js and https://github.com/lmstudio-ai/lmstudio-python, checked 2026-12-24)

---

## Line of Ten verdict

`in-production`. Our pick for one local model server. Model search, download, chat and an OpenAI-compatible server sit in one app, and coding agents such as Hermes Agent, opencode and Pi connect to it by changing one base URL. It runs GGUF models everywhere and MLX models on Apple Silicon, so you can try both formats without changing tools.

Practical advice: set the context length when you load a model (`lms load` with `--context-length`), because agents need a long one. Keep the server on 127.0.0.1 unless you turn on authentication first.

We are honest about the licence. The app is free, including for work, but it is not open source. The `lms` CLI and the two SDKs are MIT. It is still our pick for a local server. If you want everything open source, use [[Ollama]], which we also rate.

---

## Pairs with

- [[Hermes Agent]] - points at LM Studio's server for a local model
- [[opencode]] - coding agent that can point at LM Studio's server
- [[Pi]] - its docs list LM Studio as a compatible local endpoint (per https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md, checked 2026-12-24)
- [[MLX]] - the Apple engine LM Studio runs on Apple Silicon

---

## Closest alternatives

- **[[Ollama]]** - open source (MIT), command line first, similar ease of use.
- **[[02 LLM Chat UIs/Jan|Jan]]** - open source desktop app with its own runtime.
- **llama.cpp** - the engine under LM Studio's GGUF support. More control, more work. [Homepage](https://github.com/ggml-org/llama.cpp)
- **[[MLX]]** - run MLX models directly from Python on Apple Silicon.

---

## Gotchas

- **Not open source.** The terms license the app "solely for Your personal and / or internal business purposes" (per https://lmstudio.ai/app-terms, version 23 August 2026, checked 2026-12-24).
- **Network exposure.** `lms server start --bind 0.0.0.0` opens the server to your whole network. The docs advise turning on authentication first (per https://lmstudio.ai/docs/cli/serve/server-start, checked 2026-12-24).
- **Models load on demand.** With just-in-time loading on, a request for a model that is not loaded will load it, and it unloads again after a period of no use (per https://lmstudio.ai/docs/developer/core/headless, checked 2026-12-24). The first request can be slow.
- **Bionic is a different app.** The download page now leads with Bionic, LM Studio's separate agent app. LM Studio itself is the second download on that page.
- **MLX is Apple Silicon only.** On Windows and Linux you get the llama.cpp (GGUF) engine.

---

## Resources

- **Homepage:** https://lmstudio.ai
- **Download:** https://lmstudio.ai/download
- **Docs:** https://lmstudio.ai/docs/app
- **CLI docs:** https://lmstudio.ai/docs/cli
- **Developer docs:** https://lmstudio.ai/docs/developer
- **Changelog:** https://lmstudio.ai/changelog/lmstudio
- **Terms:** https://lmstudio.ai/app-terms
- **lms repo (MIT):** https://github.com/lmstudio-ai/lms
- **Model catalogue:** https://lmstudio.ai/models
