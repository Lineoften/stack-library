---
id: ATL105
type: Tool
title: "Strata"
description: "An open-source engine and desktop app that runs large mixture-of-experts models on computers with less memory than the model needs, by streaming parts of it from the SSD."
resource: https://github.com/Niko1221/Strata
name: Strata
homepage: https://github.com/Niko1221/Strata
repo: https://github.com/Niko1221/Strata
license: MIT (the app and engine; each model keeps its own licence)
platforms: [macOS, Windows, Linux]
needs-gpu: true (Apple Silicon M1 or newer, or a supported NVIDIA, AMD or Intel graphics card)
ram: 32GB+ on a Mac to stream the large models from the SSD; the Mac guide recommends 96GB to hold Qwen3.8-Flash-Next Q2_0 in memory
difficulty: 2
interface: Desktop app + terminal app + OpenAI- and Anthropic-compatible API
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [runtime, moe, ssd-streaming, big-models, openai-compatible, desktop-app]
---

# Strata

> **What it is.** An open-source engine and desktop app that runs large mixture-of-experts models on computers with less memory than the model needs, by streaming parts of it from the SSD.

> **Why it exists.** The strongest open models are now mixture-of-experts models: only a few "experts" inside the model work on each word. Strata uses that. It keeps the most-used experts in memory and reads the rest from the SSD as each word needs them. So a model larger than your computer's memory still runs, more slowly, instead of not running at all. It ships as one installer with its own engine, chat window and agent.

---

## What it does for a business

**Use it for.** Private drafting and summarising with a model bigger than your computer could normally hold. Client documents, contracts and internal notes stay on your computer, and you get a stronger model than the small ones that fit in memory. It also serves the model to coding tools through its OpenAI- and Anthropic-compatible API.

**What it saves.** Free and MIT licensed, with no account. It can put off buying a computer with more memory, or paying for a cloud model for private work.

**Your files.** The model runs on your computer and prompts stay local. The app downloads its engine and model files on first start. Its privacy notes are at https://github.com/Niko1221/Strata/blob/main/docs/SAFETY.md.

---

## Stop here if…

- The model you need already fits in your computer's memory. A normal runtime such as [[LM Studio]] or [[Ollama]] is simpler and faster.
- You need the computer for other heavy work while the model runs. Strata decides how much of the model to keep in memory when it loads, so a busy computer makes it much slower.
- You send long documents and need answers fast. Reading a long prompt from a model held mostly on disk takes time.
- You have an Intel Mac. The Mac engine needs Apple Silicon (M1 or newer) and macOS 15 or newer (per https://github.com/Niko1221/Strata/blob/main/docs/MAC.md, checked 2026-12-24).

---

## Try it in 60 seconds

Download the installer for your system from https://github.com/Niko1221/Strata/releases/latest (`.dmg` for Mac, `-setup.exe` for Windows, `.AppImage` for Linux), open it, choose a model and start chatting. On first start the app downloads the engine for your graphics card (per https://github.com/Niko1221/Strata, checked 2026-12-24).

The model download is large: the Qwen3.8-Flash-Next packs are roughly 66 to 84 GB, so check your free disk space first (per the Mac guide, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Use the `.dmg` from the releases page, or the terminal app:

```bash
curl -fsSL --connect-timeout 15 --max-time 120 https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh && sh install.sh
strata launch
```

The Mac engine comes ready-made in both, so nothing is built on your Mac. If macOS says the app is "damaged", the project's troubleshooting page covers it. The latest release is 0.2.42, 24 December 2026 (per https://github.com/Niko1221/Strata/releases, checked 2026-12-24).

### Windows

```powershell
irm -TimeoutSec 120 https://github.com/Niko1221/Strata/releases/latest/download/install.ps1 | iex
```

Open a new terminal afterwards, then run `strata launch`. Or use the `-setup.exe` installer from the releases page. The README lists NVIDIA GeForce RTX 20 to 50 series, recent AMD Radeon cards and Intel Arc as supported.

### Linux

```bash
curl -fsSL --connect-timeout 15 --max-time 120 https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh && sh install.sh
strata launch
```

Or use the `.AppImage`. Docker and source builds are documented in the repo (`docs/DOCKER.md`, `docs/SOURCE_INSTALL.md`).

---

## First commands that prove it works

```bash
strata launch     # follow the prompts to download and start a model
strata connect    # shows how to point your coding tool at Strata
```

The README lists Claude Code, Codex CLI, OpenCode, pi.dev, Hermes Agent and OpenClaw among the tools that can connect through its OpenAI- and Anthropic-compatible APIs.

---

## What you can build

- Private drafting and summarising with a model bigger than your memory
- A local back end for coding agents such as [[opencode]], [[Pi]] or [[Hermes Agent]]
- A test of whether a big model is worth buying more memory for, before you buy it

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB, with Strata 0.2.9 (engine 0.1.56), Qwen3.8-Flash-Next GSQ-RCO Q2_0 (66.4 GB in two files), 131,072 tokens of context and the Full performance setting. Five tasks, three times each, 600-token answers (per https://onticpost.com/strata-review-qwen3-8-flash-next-mac/).

| Computer when the model loaded | Memory free | Model kept in memory | Writing speed |
|---|---|---|---|
| Browser and chat apps closed | 16.7 GB | 8.51 GB | 13.0 tokens a second |
| Everyday apps open | 12.6 GB | 4.35 GB | 10.4 tokens a second |
| Another model loaded first | 8.7 GB | 0.8 GB | 4.9 tokens a second |

On the quiet computer, the first word after a short prompt came in a median 3.2 seconds. A 3,843-token prompt was read at 199.8 tokens a second (19 seconds) and a 15,361-token prompt at 146.3 tokens a second (105 seconds). These figures are from version 0.2.9; newer versions may differ.

---

## Line of Ten verdict

We tested it, and it does what it claims. It ran a 66.4 GB model on a computer with 48 GB of memory at a speed you can read along with, from one download and without a terminal. Onticpost scored it three out of five for that job.

Two things hold it back. Speed depends on how much memory is free at the moment the model loads, and later changes do not count. Close the browser and other heavy apps first, and load the model again after you free a lot of memory. The built-in agent can read a folder and run commands, but it needs a person checking each result. It asks before any command that might change a file, which is the right default but means waiting for clicks.

It suits someone who wants a larger model than will fit, for private drafting and summarising, and can give the computer to it. If a model that fits in memory does the job, use that instead: it is simpler and faster.

---

## Pairs with

- [[opencode]], [[Pi]] and [[Hermes Agent]] - agents that can use Strata as their local model
- [[Claude Code]] and [[Codex CLI]] - listed by Strata as tools that can connect to its API

---

## Closest alternatives

- **[[LM Studio]]** - for models that fit in memory, with a GUI. Free, not open source.
- **[[llama.cpp]]** - the general GGUF engine; it can also map a model from disk, but is not built around expert streaming.
- **[[exo]]** - pools several Apple Silicon Macs so a big model fits across them.
- **[[MLX]]** - Apple's framework, for models that fit in memory.

---

## Gotchas

- **Load on a quiet computer.** Strata sizes its memory use at load time. In testing, a second model already loaded cut the speed from 13.0 to 4.9 tokens a second.
- **Long prompts are slow to read.** A 15,361-token document took 105 seconds before the first word on an Apple M4 Pro with 48 GB.
- **Big downloads and disk use.** Model packs run to tens of GB, and a streaming Mac can also write a separate experts file of 34 to 40 GB. Check free disk space.
- **Keep the model on the internal SSD.** The Mac guide says an external disk is untested and likely much slower.
- **macOS 15 reads prompts more slowly.** The Mac guide says prompt reading is about ten times slower on macOS 15 than on macOS 26, because a Metal feature it uses ships only with macOS 26.
- **Models have their own licences.** Strata is MIT, but each model it runs keeps its maker's licence. The README links them under "Credits and model licenses".
- **It moves fast.** Releases come out almost daily. Our figures are from 0.2.9.

---

## Resources

- **Repo:** https://github.com/Niko1221/Strata
- **Releases:** https://github.com/Niko1221/Strata/releases
- **Mac guide:** https://github.com/Niko1221/Strata/blob/main/docs/MAC.md
- **Models and memory:** https://github.com/Niko1221/Strata/blob/main/docs/MODELS.md
- **Onticpost review:** https://onticpost.com/strata-review-qwen3-8-flash-next-mac/
- **Why Strata slows down (Onticpost):** https://onticpost.com/why-is-strata-slow/
