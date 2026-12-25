---
id: ATL104
type: Tool
title: "llama.cpp"
description: "The open-source C and C++ engine that runs GGUF language models on almost any computer, with a command line and an OpenAI-compatible server."
resource: https://github.com/ggml-org/llama.cpp
name: llama.cpp
homepage: https://llama.app
repo: https://github.com/ggml-org/llama.cpp
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: "Depends on the model: the GGUF file size plus room for the context"
difficulty: 3
interface: CLI + REST API (OpenAI-compatible) + built-in chat page
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [foundation, engine, gguf, openai-compatible, cpu, metal, cuda]
---

# llama.cpp

> **What it is.** The open-source C and C++ engine that runs GGUF language models on almost any computer, with a command line and an OpenAI-compatible server.

> **Why it exists.** Large language models were built to run on data-centre GPUs. llama.cpp was written to run them with minimal setup on ordinary hardware: a laptop CPU, an Apple Silicon GPU through Metal, NVIDIA, AMD, Intel and more. It also created the GGUF file format that most local models now ship in. Many desktop apps, including [[LM Studio]] and [[Jan]], run their GGUF models on it.

---

## What it does for a business

**Use it for.** A private model server on your own computer or a small office machine, with no app and no account. Run a model from the command line, serve it to your scripts and tools over an OpenAI-compatible API, or measure how fast a model runs on your hardware before you commit to it. Nothing leaves your computer.

**What it saves.** Free and MIT licensed. No per-message fees, no seat licences, and no app between you and the model.

**Your files.** Prompts, documents and answers stay on your computer. The only network use is downloading a model, for example with `-hf` from Hugging Face.

---

## Stop here if…

- You want a window to click in, not a terminal. Use [[LM Studio]] (free, not open source) or [[Jan]] (open source); both run llama.cpp underneath.
- You want one command that picks and pulls models for you. Use [[Ollama]].
- You need to serve many users at once on NVIDIA servers. vLLM is built for that.

---

## Try it in 60 seconds

```bash
# macOS / Linux
curl -LsSf https://llama.app/install.sh | sh

# download a small model from Hugging Face and chat with it
llama cli -hf ggml-org/Qwen3.5-0.8B-GGUF
```

The install line and the `llama cli` command are from the project README (per https://github.com/ggml-org/llama.cpp, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
curl -LsSf https://llama.app/install.sh | sh
# or with Homebrew
brew install llama.cpp
```

On macOS, Metal (the Apple GPU) is switched on by default (per https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md, checked 2026-12-24). The Homebrew formula is at version 1.2.0 and is MIT (per https://formulae.brew.sh/api/formula/llama.cpp.json, checked 2026-12-24). The latest release build is b13706, 24 December 2026, with ready-made files for macOS arm64, Windows and Linux (per https://github.com/ggml-org/llama.cpp/releases, checked 2026-12-24).

### Windows

```powershell
irm https://llama.app/install.ps1 | iex
```

Or download a ready-made zip from the releases page. There are builds for CPU, CUDA, Vulkan, ROCm, SYCL and OpenVINO, so pick the one that matches your graphics card.

### Linux

```bash
curl -LsSf https://llama.app/install.sh | sh
```

The releases page also has Ubuntu builds for CPU, CUDA, Vulkan, SYCL and OpenVINO. Docker images are documented in the repo (`docs/docker.md`).

### From source

```bash
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -B build
cmake --build build --config Release
```

Add `-DGGML_METAL=OFF` for a CPU-only build on a Mac (per `docs/build.md`).

---

## First commands that prove it works

```bash
# chat in the terminal
llama cli -hf ggml-org/Qwen3.5-0.8B-GGUF

# start the OpenAI-compatible server
llama serve -hf ggml-org/Qwen3.5-0.8B-GGUF

# measure speed: prompt reading (pp) and writing (tg), 10 CPU threads
llama-bench -m model.gguf -p 512 -n 128 -t 10
```

The server's default port is 9931 (per https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md, checked 2026-12-24). Change it with `--port`. Any tool that speaks the OpenAI API can point at `http://localhost:9931/v1`.

---

## What you can build

- A private model server for your own scripts and agents, with no app running
- Speed tests of a model on your hardware before you buy more memory
- Offline AI on a machine with no GPU at all
- A local engine for coding agents such as [[opencode]] or [[Pi]], through the OpenAI-compatible API
- Custom builds: llama.cpp forks add support for new model formats before the main project does

---

## Line of Ten verdict

We tested it and we recommend it for people who want control. It is the engine under much of the local model world, and running it directly gives you every setting: threads, context, GPU layers, batch sizes. `llama-bench` is the quickest honest way to see how fast a model runs on your computer.

In testing we built a llama.cpp fork from source to run a 1-bit model ([[Bonsai]]) on the CPU. On an Apple M4 Pro with 48 GB, `llama-bench` read prompts at about 39 tokens a second and wrote at about 10.6, CPU only. Speed peaked at 10 threads, the M4 Pro's performance-core count, and fell by about 13% when the efficiency cores were added. Set `-t` to your performance-core count.

For everyday use, most people are better served by an app built on it. [[LM Studio]] gives you the same engine with a window and a model catalogue. Reach for llama.cpp itself when you want a server with nothing else running, a benchmark, or a model the apps do not support yet.

---

## Pairs with

- [[Bonsai]] - a 1-bit model that runs from GGUF
- [[Open WebUI]] - a chat window in front of the llama.cpp server
- [[opencode]] and [[Pi]] - coding agents that can use its OpenAI-compatible API
- [[Hermes Agent]] - an agent that can use a local OpenAI-compatible server

---

## Closest alternatives

- **[[LM Studio]]** - the same engine with a desktop app and model catalogue. Free, not open source.
- **[[Ollama]]** - one command to pull and run models, fully open source.
- **[[MLX]]** - Apple's framework, often faster on Apple Silicon.
- **[[Strata]]** - runs models larger than your memory by streaming parts from the SSD.
- **vLLM** - production serving on NVIDIA. [Homepage](https://github.com/vllm-project/vllm)

---

## Gotchas

- **The commands changed.** The README now uses one `llama` command (`llama cli`, `llama serve`). Older guides use `llama-cli` and `llama-server`. Check which your install has with `llama --version`.
- **Thinking models need a big token budget.** A reasoning model can spend its whole `max_tokens` allowance thinking and return an empty answer. In testing, a simple sum used 1,005 of 1,011 tokens on thinking. Allow 1,500 or more.
- **Forks can need full Xcode.** A fork we built needed full Xcode to build with Metal. The Command Line Tools were not enough. A CPU-only build (`-DGGML_METAL=OFF`) worked without it.
- **Long output can look like a hang.** Piping the CLI into `tail` buffers the text. Write to a file instead.
- **Pick the right Windows zip.** A CPU build on a computer with an NVIDIA card runs much slower than the CUDA build.

---

## Resources

- **Homepage:** https://llama.app
- **Repo:** https://github.com/ggml-org/llama.cpp
- **Releases:** https://github.com/ggml-org/llama.cpp/releases
- **Build guide:** https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- **Server docs:** https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- **GGUF models on Hugging Face:** https://huggingface.co/models?library=gguf
