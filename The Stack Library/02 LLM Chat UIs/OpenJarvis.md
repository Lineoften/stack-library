---
id: ATL106
type: Tool
title: "OpenJarvis"
description: "Stanford's open-source, local-first personal AI: a chat app, a command line and built-in agents that run on models on your own computer."
resource: https://github.com/open-jarvis/OpenJarvis
name: OpenJarvis
homepage: https://openjarvis.stanford.edu/
repo: https://github.com/open-jarvis/OpenJarvis
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: depends on the model; the starter model, qwen3.5:2b, is about 1.5 GB
difficulty: 2
interface: Desktop app + CLI (jarvis) + OpenAI-compatible API
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [chat-ui, agents, local-first, research, energy-tracking, ollama]
---

# OpenJarvis

> **What it is.** Stanford's open-source, local-first personal AI: a chat app, a command line and built-in agents that run on models on your own computer.

> **Why it exists.** Most "personal" AI assistants send every question to a cloud server. The OpenJarvis team, at Stanford's Hazy Research and Scaling Intelligence Lab, argues that local models already handle most everyday chat and reasoning, and that what was missing was the software. OpenJarvis is that software: shared parts for building on-device agents, and tests that count energy, time and cost alongside accuracy (per https://github.com/open-jarvis/OpenJarvis, checked 2026-12-24).

---

## What it does for a business

**Use it for.** A private chat assistant and simple agents on your own computer: daily briefings from email and calendar, research across your own documents with citations, and a code assistant. Its dashboard shows how much power each answer used and what the same work would have cost on a cloud model. Nothing leaves your computer unless you choose a cloud engine.

**What it saves.** Free and Apache 2.0. The local-against-cloud cost panel helps you see what moving work off paid cloud models would save.

**Your files.** Models run locally through Ollama by default. Connectors such as Google Drive, Gmail and Calendar need you to sign in with OAuth. Usage analytics are off until you agree to them (see Gotchas).

---

## Stop here if…

- You only want a chat window for a model you already run. [[Jan]] or [[Open WebUI]] is simpler.
- You do not want an installer that adds Ollama, uv, Rust and extra models to your computer.
- You want a polished, settled product. OpenJarvis is a research project and changes often.

---

## Try it in 60 seconds

```bash
# macOS / Linux / WSL2
curl -fsSL https://open-jarvis.github.io/OpenJarvis/install.sh | bash
jarvis
```

The installer sets up uv, a Python environment, Ollama and a starter model, which the README puts at about 3 minutes on broadband. `jarvis` starts a chat. Or download the desktop app (`.dmg`, `.exe`, `.deb`, `.rpm` or `.AppImage`) from https://github.com/open-jarvis/OpenJarvis/releases/latest. The latest desktop release is 1.0.5, 11 November 2026 (per https://github.com/open-jarvis/OpenJarvis/releases, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
curl -fsSL https://open-jarvis.github.io/OpenJarvis/install.sh | bash
```

Works on Intel and Apple Silicon. On Apple Silicon the installer recommends the `mlx` engine but keeps Ollama as the default; switch with `jarvis init --force` after installing `mlx-lm` (per https://github.com/open-jarvis/OpenJarvis/blob/main/docs/getting-started/macos.md, checked 2026-12-24). The desktop app is `OpenJarvis_1.0.5_universal.dmg` on the releases page.

### Windows

```powershell
irm https://open-jarvis.github.io/OpenJarvis/install.ps1 | iex
```

Or use the `x64-setup.exe`, `.msi` or `arm64-setup.exe` desktop installer from the releases page. WSL2 is also supported.

### Linux

```bash
curl -fsSL https://open-jarvis.github.io/OpenJarvis/install.sh | bash
```

Desktop builds come as `.deb`, `.rpm` and `.AppImage`.

To read the installer before it runs, see https://open-jarvis.github.io/OpenJarvis/getting-started/install/#review-before-you-run.

---

## First commands that prove it works

```bash
jarvis                 # chat (default preset: chat-simple)
jarvis doctor          # shows what is installed and what is still downloading
jarvis init --preset deep-research --force   # switch to a starter preset
```

Other presets include `morning-digest-mac`, `code-assistant` and `scheduled-monitor`. `jarvis gui` opens a browser interface from a source checkout and needs Node.js 22 or newer.

---

## What you can build

- A private daily briefing from your email, calendar and news, read aloud
- Research across your own documents, with citations
- A code assistant with file and shell access, on a local model
- Energy and cost comparisons between local and cloud models for your own work

---

## Line of Ten verdict

We tested it, and both the desktop app and the command line worked. `jarvis ask` answered on a local model in about 6 seconds, and the desktop app's OpenAI-compatible endpoint answered in about 4. The desktop app is more than a chat window: a dashboard, data sources, agents, a live power readout and a local-against-cloud cost panel.

It suits people who want to try local agents and see what they cost in power and money. For a plain chat window on a model you already run, [[Jan]] or [[Open WebUI]] is less to install. Read the installer options before you run it, and watch your disk: it downloads more models in the background after the first one.

---

## Pairs with

- [[Ollama]] - its default local engine, installed for you
- [[MLX]] - the engine it recommends on Apple Silicon
- [[LM Studio]] and [[llama.cpp]] - also listed as engines it can use
- [[Hermes Agent]] - OpenJarvis can import Hermes Agent skills

---

## Closest alternatives

- **[[Jan]]** - open-source desktop chat app with its own runtime. Simpler.
- **[[Open WebUI]]** - the full-featured browser chat UI.
- **[[Hermes Agent]]** - a local agent with scheduling and messaging.
- **[[AnythingLLM]]** - chat with your documents.

---

## Gotchas

- **Background downloads.** After the first model, the installer keeps pulling larger "hardware-tier and tier+1" models in the background (per https://github.com/open-jarvis/OpenJarvis/blob/main/docs/getting-started/install.md, checked 2026-12-24). In testing this filled several GB of disk without asking. `jarvis doctor` shows what is downloading.
- **Analytics: Enter means yes.** Usage analytics (PostHog) are off until you agree, but at the install prompt pressing Enter agrees. Press N to decline, or install with `--no-analytics`. Turn it off later with `jarvis config set analytics.enabled false`. The project says no chat content is ever sent, and in testing the analytics events held counts and timings only (per https://github.com/open-jarvis/OpenJarvis/blob/main/docs/telemetry.md, checked 2026-12-24).
- **Cloud by default if a key is set.** If `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` or a similar key is in your environment when you install or run `jarvis init`, it proposes a cloud model as the default. Without a key, local stays the default (per the install docs, checked 2026-12-24). Check `~/.openjarvis/config.toml` if you want everything local.
- **Port clash.** Its API server uses port 8000 by default (per https://github.com/open-jarvis/OpenJarvis/blob/main/docs/getting-started/configuration.md, checked 2026-12-24), which other tools also like. In testing, the desktop app sat on "Starting server" with no error while another program held that port. Freeing the port fixed it.
- **Uninstall leaves Ollama.** The uninstall script removes `~/.openjarvis` and the `jarvis` command but leaves Ollama, uv and Rust in place. Remove their models yourself if you want the disk back.

---

## Resources

- **Repo:** https://github.com/open-jarvis/OpenJarvis
- **Docs:** https://open-jarvis.github.io/OpenJarvis/
- **Project site:** https://openjarvis.stanford.edu/
- **Paper:** https://arxiv.org/abs/2605.17172
- **Releases:** https://github.com/open-jarvis/OpenJarvis/releases
- **Telemetry notes:** https://github.com/open-jarvis/OpenJarvis/blob/main/docs/telemetry.md
