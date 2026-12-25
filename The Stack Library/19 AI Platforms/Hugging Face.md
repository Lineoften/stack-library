---
id: ATL073
type: Tool
title: "Hugging Face"
description: "The default home for open AI model weights, datasets, and community demos."
status: in-production
tags: [platform, hub, hosting, registry, models, datasets, spaces]
discovered: 2026-06-09
last-reviewed: 2026-11-13
license: Platform; each model and dataset has its own licence
platforms: [macOS, Linux, Windows]
needs-gpu: false
ram: None for the website and the command line tool
difficulty: 1
interface: Website and the hf command line tool
---

# Hugging Face

> **What it is.** The default home for open AI model weights, datasets and community demos. Where models live, as OpenRouter is how apps call them.

> **Why it exists.** Almost every open model and tool in this library downloads its weights from Hugging Face. It gives them one place to be published, found, versioned and downloaded, with a model card for each.

---

## What it does for a business

**Use it for.** Finding open models and datasets and downloading them to run on your own computer.

**What it saves.** Browsing and downloading open models is free, so it replaces paying for hosted access to models you can run yourself. Each model has its own licence. Its hosted inference is paid.

**Your files.** Downloading a model sends nothing of yours. A hosted Space or inference service receives whatever you type, so keep private material out of them.

---

## Stop here if…

- You only use hosted models through an API. [[OpenRouter]] is the route for that (not tested by Line of Ten yet).
- Your computer must never download from a public hub. You would need a private mirror.
- You want a finished app, not a place to find models. Start with [[Ollama]] or [[Jan]], which fetch models for you.

---

## Try it in 60 seconds

Open https://huggingface.co and search for a model. To download one from the terminal:

```bash
curl -LsSf https://hf.co/cli/install.sh | bash
hf --help
hf download <user>/<repo>
```

Replace `<user>/<repo>` with the name on the model's page.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

The command line tool is called `hf`.

### Standalone installer

```bash
curl -LsSf https://hf.co/cli/install.sh | bash
```

On Windows, in PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://hf.co/cli/install.ps1 | iex"
```

The installer also adds a skill for coding agents. To skip that, add `--exclude-skill` (macOS and Linux) or `-ExcludeSkill` (Windows).

### Other ways

```bash
pip install -U huggingface_hub
brew install hf
```

### Signing in

You need an account and an access token for gated or private models, and to publish.

```bash
hf auth login
```

---

## First commands that prove it works

```bash
hf --help                  # prints the usage and the list of commands
hf download <user>/<repo>  # downloads to ~/.cache/huggingface/
```

A downloaded model can then be used by [[Ollama]], llama.cpp, [[ComfyUI]] and others.

---

## What you can build

- A local library of the open models you actually use
- A model for [[Ollama]] straight from a Hub repository, with `ollama pull hf.co/...` for compatible GGUF files
- A trial of a paper or a model in a hosted Space before installing anything
- A shortlist of what is new, from the Trending tab and the leaderboards

---

## Line of Ten verdict

Recommended. It is the most dependable place to find and download open models, including quantized builds such as QAT and GGUF files for local runtimes, and the image models used in [[ComfyUI]]. Read the model card and licence before you download. Keep private material out of its hosted Spaces and inference, because they receive whatever you type.

---

## Pairs with

- [[OpenRouter]] - the other side: it routes calls, Hugging Face hosts the weights
- [[Ollama]] - the consumer of downloaded models
- [[ComfyUI]] - image models are pulled from it
- [[Pi]] - its coding-agent leaderboard is a useful way to compare agents such as Pi

---

## Closest alternatives

- **ModelScope** - a similar hub from Alibaba.
- **Kaggle Models** - models on Kaggle, beside its datasets and notebooks.

---

## Gotchas

- **Large downloads.** Weights run from a few gigabytes to tens. Check the size on the model page first.
- **Gated models.** Some need an account, an access token and acceptance of terms before you can download.
- **Spaces fall asleep.** A community Space that has been idle takes about 30 seconds to wake.
- **Hosted inference is paid and not private.** Prompts go to Hugging Face.
- **The installer adds a skill** for coding agents unless you pass the exclude flag.

---

## Resources

- Homepage: https://huggingface.co
- Docs: https://huggingface.co/docs
- Command line guide: https://huggingface.co/docs/huggingface_hub/guides/cli
- Coding-agent leaderboard: https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard
