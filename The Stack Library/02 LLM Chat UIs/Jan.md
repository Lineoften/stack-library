---
id: ATL013
type: Tool
title: "Jan"
description: "A desktop ChatGPT alternative that runs entirely on your computer. Double-click and chat - no terminal, no Docker, no Python."
resource: https://jan.ai
name: Jan
homepage: https://jan.ai
repo: https://github.com/janhq/jan
license: Apache-2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 8GB recommended (plus what your model needs)
difficulty: 1
interface: Desktop app (Tauri)
status: tested
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [ui, chat, desktop, beginner-friendly, tauri]
---

# Jan

> **What it is.** A desktop ChatGPT alternative that runs entirely on your computer. Double-click and chat - no terminal, no Docker, no Python.

> **Why it exists.** Most local AI tools assume you're comfortable in a terminal. Jan doesn't. It bundles its own runtime (a llama.cpp engine; Cortex was retired), comes as a regular desktop app, and gets you chatting with a local LLM in about three clicks. For non-technical users and for "I just want to see what this is about" moments, Jan is the lowest-friction path.

---

## What it does for a business

**Use it for.** A chat app anyone on staff can use without a terminal: private drafting, summarising and rewriting, on a laptop.

**What it saves.** Free (Apache 2.0) with no subscription or per-seat fee, so a team can start without a budget.

**Your files.** Chats and models stay on your computer, and it works offline. Nothing is uploaded unless you add a cloud model yourself.

---

## Stop here if…

- You're already happy with [[Open WebUI]] - both are great, you don't need both
- You want a web-based UI accessible from multiple devices - use [[Open WebUI]]
- You need advanced features (multi-user, custom RAG configurations, admin controls) - use [[Open WebUI]]

---

## Try it in 60 seconds

1. Download from https://jan.ai
2. Install (drag to Applications on Mac, run installer on Windows/Linux)
3. Open Jan
4. Click "Hub" in the sidebar, pick a small model (e.g., Llama 3.2 3B), click Download
5. Click "Threads", start a chat, pick your downloaded model, type

The whole flow is GUI-driven. No terminal.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

1. Download the universal `.dmg` (v0.8.8 on 2026-11-10: `Jan_0.8.8_universal.dmg`) from https://jan.ai. Local models need Apple Silicon: since v0.8.5 the bundled engine does not load models on Intel Macs, and macOS 13.6+ is required (per https://docs.jan.ai/desktop/install/mac).
2. Open the .dmg, drag Jan to Applications
3. Launch from Applications

On first run, macOS may warn about an unidentified developer. Right-click, then Open the first time to bypass.

### Windows

1. Download the installer (v0.8.8: `Jan_0.8.8_x64-setup.exe`, or `Jan_0.8.8_arm64-setup.exe` for Arm) from https://jan.ai, or get it from the Microsoft Store
2. Run the installer
3. Launch from Start menu

### Linux

Flatpak is now the recommended route (per https://docs.jan.ai/desktop/install/linux):

```bash
flatpak install flathub ai.jan.Jan
flatpak run ai.jan.Jan
```

Or download the AppImage (v0.8.8: `Jan_0.8.8_amd64.AppImage`), `chmod +x` it and run it. A `.deb` is also on the releases page; no rpm is listed for v0.8.8.

---

## First commands that prove it works

There are no commands. Everything is GUI.

1. Open Jan
2. Click **Hub** in the left sidebar
3. Browse available models (Llama 3.2, Qwen 2.5, Mistral, Phi-4, etc.)
4. Click **Download** on a small model first (3B parameters = ~2GB)
5. When download completes, click **Threads**, then **New Thread**
6. Select your model in the dropdown
7. Type and send

Settings, then Advanced, lets you point Jan at a remote API (Ollama, OpenAI, Anthropic, etc.) if you want.

---

## What you can build

- A daily-use local chat for someone who'd never use a terminal
- A teaching-grade "install local AI in 5 minutes" demo for non-developers
- A backup chat interface when [[Open WebUI]] isn't running
- An offline chat for travel or low-connectivity environments

---

## Line of Ten verdict

Our pick for people who would otherwise never try local AI. The barrier is real - most people don't want to open a terminal. Jan removes that barrier entirely.

For daily work with more features, [[Open WebUI]] (web-based) is the stronger choice. For teaching sessions and "first taste of local AI" moments with newcomers, Jan wins by being a normal-looking app.

Trade-offs: less feature-rich than [[Open WebUI]] for power users. As a desktop app it uses more memory than the same web app in a tab.

---

## Pairs with

- [[Ollama]] - Jan can use Ollama as a remote backend if you'd rather centralize models
- Standalone use - Jan ships its own runtime (a llama.cpp engine), so it works on its own

---

## Closest alternatives

- **[[Open WebUI]]** - Web-based, more features. Different feel.
- **LM Studio** - Closer in feel to Jan, more mature, but proprietary. [Homepage](https://lmstudio.ai)
- **MSTY** - Polished, proprietary. [Homepage](https://msty.ai)
- **GPT4All** - Desktop app, less actively developed (last release v3.10.0, 2025-02-25). [Homepage](https://www.nomic.ai/gpt4all)

---

## Gotchas

- **Bundled runtime (llama.cpp engine) vs Ollama** - Jan's bundled runtime is a separate model store from your Ollama models. They don't share. Models you download in Jan don't appear in Ollama, and vice versa, unless you configure Jan to use Ollama as a remote.
- **Desktop app memory overhead** - Jan is now a Tauri app. It uses a few hundred MB just for the UI. On a 16GB computer running a 7B model, it's tight.
- **First-launch macOS Gatekeeper** - Unsigned binary, may need right-click, then Open the first time.
- **Licence changed: now Apache 2.0, not AGPL v3** (LICENSE in https://github.com/janhq/jan, checked 2026-11-10). Jan was earlier under AGPL v3; the copyleft concern no longer applies.
- **Some advanced features are mobile-app-only.** The desktop is the primary experience, but Jan also has companion mobile apps.

---

## Resources

- **Homepage:** https://jan.ai
- **Docs:** https://docs.jan.ai
- **Repo:** https://github.com/janhq/jan
- **Discord:** https://discord.gg/FTk2MvZwJH
- **Model hub:** built into the app - Hub tab in the sidebar
