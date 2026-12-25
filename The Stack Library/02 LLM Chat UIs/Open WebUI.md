---
id: ATL014
type: Tool
title: "Open WebUI"
description: "A polished, ChatGPT-style web interface for local LLMs."
resource: https://openwebui.com
name: Open WebUI
homepage: https://openwebui.com
repo: https://github.com/open-webui/open-webui
license: Open WebUI License (BSD-3-Clause based, with a branding clause)
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 4GB for the UI itself (plus whatever your LLM needs)
difficulty: 2
interface: Web (browser-based)
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [ui, chat, web, docker, foundation]
---

# Open WebUI

> **What it is.** A polished, ChatGPT-style web interface for local LLMs.

> **Why it exists.** [[Ollama]] is great but its native interface is a terminal. Real work - and especially demos - needs something that looks like the chat apps people already know. Open WebUI is that: conversation history, model switching, file uploads, system prompts, RAG, multi-user accounts, and a polished design. All running locally, browser-based, pointed at your local Ollama (or any OpenAI-compatible backend).

---

## What it does for a business

**Use it for.** A shared AI workspace for a small team, with accounts, saved chats, document upload and custom assistants for jobs such as brand voice or customer replies.

**What it saves.** One server replaces a chat subscription per person. Note the licence: you must keep the "Open WebUI" branding unless you have 50 or fewer end users in 30 days, or written permission.

**Your files.** Pointed at local models, everything stays on your server. If you add a cloud key, what people type goes to that provider.

---

## Stop here if…

- You don't have a running LLM backend yet - install [[Ollama]] first
- You can't run Docker and aren't willing to use Python install (Docker is the recommended path)
- You want a desktop app, not a browser tab - use [[Jan]] instead

---

## Try it in 60 seconds

If you already have Ollama running:

```bash
# Docker (recommended)
docker run -d -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --name open-webui \
  --restart always \
  ghcr.io/open-webui/open-webui:main
```

Then open http://localhost:3000 and create an admin account. Open WebUI auto-detects your local Ollama.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

**Docker (recommended):**
```bash
# install Docker Desktop if you don't have it: https://docker.com/products/docker-desktop
docker run -d -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --name open-webui \
  --restart always \
  ghcr.io/open-webui/open-webui:main
```

**Python (alternative, Python 3.12):**
```bash
pip install open-webui
open-webui serve
# or, with uv: DATA_DIR=~/.open-webui uvx --python 3.12 open-webui@latest serve
```

Open http://localhost:3000 (Docker) or http://localhost:8080 (Python).

### Windows

**Docker (recommended):**
```powershell
docker run -d -p 3000:8080 `
  -v open-webui:/app/backend/data `
  --name open-webui `
  --restart always `
  ghcr.io/open-webui/open-webui:main
```

You'll need Docker Desktop with WSL2 backend.

**Python (alternative):**
```powershell
pip install open-webui
open-webui serve
```

### Linux

**Docker:**
```bash
docker run -d -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --name open-webui \
  --restart always \
  ghcr.io/open-webui/open-webui:main
```

For Ollama running on the host (not in Docker), add: `--add-host=host.docker.internal:host-gateway` (the README's own Docker command now includes this flag on every platform) and set the Ollama URL to `http://host.docker.internal:11434` in Open WebUI settings.

---

## First commands that prove it works

After install:

1. Open http://localhost:3000 in your browser
2. Create the first admin account (sign up form, no email verification needed)
3. Go to Settings, then Connections - verify Ollama URL is `http://host.docker.internal:11434` (Docker) or `http://localhost:11434` (Python)
4. Pick a model from the dropdown at the top of the chat
5. Send a message

If models don't appear, run `ollama list` in your terminal - Open WebUI only shows models you've already pulled.

---

## What you can build

- A polished local chat experience that looks and feels like ChatGPT
- A multi-user AI workspace for a small team - each user has their own account and chat history
- A document-chat tool (built-in RAG via file uploads)
- A custom AI assistant - set system prompts, choose models, save as a "model" preset
- A workspace for comparing models side-by-side (multi-model chat feature)

---

## Line of Ten verdict

Our default chat UI pick. The combination of polish, features, active development, and OpenAI-API compatibility makes it the obvious pick.

Trade-offs: Docker is the easy install path; if you avoid Docker, the Python install can fight you. Multi-user features mean a small amount of admin overhead even for single-user setups (creating that first account).

Best feature: the built-in RAG via file uploads is good enough for "chat with this PDF" without setting up [[AnythingLLM]] separately.

---

## Pairs with

- [[Ollama]] - the default backend, auto-detected
- [[MLX]] - can point at MLX's OpenAI-compatible server
- [[AnythingLLM]] - for more advanced RAG features when Open WebUI's built-in isn't enough

---

## Closest alternatives

- **[[Jan]]** - Desktop app, simpler, less feature-rich. Better for non-technical users.
- **LibreChat** - Power user, multi-model, complex. [Homepage](https://librechat.ai)
- **Big-AGI** - Power user, similar to LibreChat. [Homepage](https://big-agi.com)
- **AnythingLLM** - When RAG is the primary use case. See [[AnythingLLM]].
- **MSTY** - Slick GUI but proprietary. [Homepage](https://msty.ai)

---

## Gotchas

- **First-user creates an admin account.** That account has full server access. If others sign up after, they're regular users. Lock down sign-ups in admin settings if multi-user matters.
- **Docker + host Ollama** needs the `host.docker.internal` setting (Mac/Windows) or `--add-host` flag (Linux). Most-common stuck point.
- **Updates require pulling new images.** `docker pull ghcr.io/open-webui/open-webui:main` then restart the container.
- **Conversation history is in the Docker volume.** Don't delete the volume unless you mean it - your chats live there.
- **The built-in RAG is good but not [[AnythingLLM]]-level.** For complex document workflows, install AnythingLLM separately.
- **Licence is no longer plain MIT/BSD.** Since a relicence (see LICENSE and LICENSE_HISTORY in the repo, checked 2026-11-10) the Open WebUI License forbids removing or changing the "Open WebUI" branding unless the deployment has 50 or fewer end users in a rolling 30 days, or you have written permission or an enterprise licence. Fine for a studio or a small team; matters for white-label deployments. Code before the change keeps its BSD-3 terms.

---

## Resources

- **Homepage:** https://openwebui.com
- **Repo:** https://github.com/open-webui/open-webui
- **Docs:** https://docs.openwebui.com
- **Discord:** https://discord.gg/5rJgQTnV4s
