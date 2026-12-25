---
id: ATL030
type: Tool
title: "OpenUI"
description: "An open source alternative to Vercel's v0 - describe a UI in plain English, get working HTML/React/Svelte code."
resource: https://github.com/wandb/openui
name: OpenUI
homepage: https://github.com/wandb/openui
repo: https://github.com/wandb/openui
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: 4GB for the UI itself
difficulty: 3
interface: Web
status: tested
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [ui-gen, design, prototyping, llm-frontend]
---

# OpenUI

> **What it is.** An open source alternative to Vercel's v0 - describe a UI in plain English, get working HTML/React/Svelte code.

> **Why it exists.** v0 and Claude artifacts produce great UIs from text descriptions, but they're cloud, closed source, and rate-limited. OpenUI from Weights & Biases brings the same workflow to local models. You can point it at [[Ollama]] and generate UI code without anything leaving your computer. The output isn't always pixel-perfect, but it's a starting point that's miles ahead of "blank canvas."

---

## What it does for a business

**Use it for.** A first working draft of a page or app screen from a plain description: landing pages, pricing pages and layouts, as real code a developer can use.

**What it saves.** A first draft in minutes lets designers and developers spend their time on the final version. Free (Apache 2.0) and not rate-limited like hosted tools.

**Your files.** With a local model, your briefs and brand copy stay on your computer. With a cloud model, they go to that provider.

---

## Stop here if…

- You haven't set up a local LLM yet - install [[Ollama]] first
- You need pixel-perfect output for production - OpenUI gives you starting code, not finished UI
- You need a hosted, polished service - use v0 (cloud, paid)

---

## Try it in 60 seconds

```bash
# Docker (easiest)
docker run --rm -p 7878:7878 \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  ghcr.io/wandb/openui
```

Open http://localhost:7878. Pick an Ollama model from the settings. Type a description. Generate.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

**Docker (recommended):**
```bash
docker run -d --rm -p 7878:7878 \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  --name openui \
  ghcr.io/wandb/openui
```

**From source (more control):**
```bash
# as given in the README (checked 2026-11-10); needs git and uv
git clone https://github.com/wandb/openui
cd openui/backend
uv sync --frozen --extra litellm
source .venv/bin/activate
# if Ollama is not on http://127.0.0.1:11434, set OLLAMA_HOST
python -m openui
```

### Windows

**Docker:**
```powershell
docker run -d --rm -p 7878:7878 `
  -e OLLAMA_HOST=http://host.docker.internal:11434 `
  --name openui `
  ghcr.io/wandb/openui
```

**From source:** same as macOS, with PowerShell venv activation:
```powershell
.venv\Scripts\activate
```

### Linux

**Docker:**
```bash
docker run -d --rm -p 7878:7878 \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  --add-host=host.docker.internal:host-gateway \
  --name openui \
  ghcr.io/wandb/openui
```

The `--add-host` flag is needed for the Linux container to reach Ollama on the host.

---

## First commands that prove it works

After install:

1. Open http://localhost:7878
2. Go to Settings (gear icon)
3. Set "Provider" to **Ollama**, set "Model" to a model you have (qwen2.5-coder, llama3.2, codestral all work)
4. Back in the main view, type a prompt: *"A pricing page with three tiers (Free, Pro, Enterprise), a hero, and a FAQ section. Use Tailwind. Make it look modern."*
5. Click Generate
6. The generated HTML renders live on the right side
7. Iterate: *"Make it dark mode."* *"Add a testimonials section."*
8. Export the HTML (or export as React/Vue/Svelte)

---

## What you can build

- Quick HTML/React prototypes from product briefs
- Landing page mockups for pitches (working code, not just images)
- UI variations for A/B-style explorations
- Starting code for a designer's handoff to a developer
- Internal admin interfaces (fast iteration, low polish needed)
- "Make a demo of what this would look like" responses in meetings

---

## Line of Ten verdict

Our pick for the UI/UX generation category, with the caveat that this category itself is young. OpenUI is the right open alternative to v0 in 2026 - it works, it's actively maintained, it integrates cleanly with local LLMs.

For pixel-perfect production UI, Figma and a designer are still the right route. For rapid prototyping, mockups, and "what if it looked like this" moments, OpenUI saves hours.

Quality is highly dependent on the underlying model. With a strong coding model (Qwen 2.5 Coder 32B+, or DeepSeek Coder V2), output is genuinely good. With smaller models, expect rough drafts that still beat blank.

The Weights & Biases team built this as a research project, not a product - release cadence is slower than commercial v0. Watch the repo for updates.

---

## Pairs with

- [[Ollama]] - the LLM backend that powers generation
- [[ComfyUI]] / [[Fooocus]] - for image assets that feed into the generated UI
- [[Segment Anything]] - for cleaning up image assets used in UI mockups

---

## Closest alternatives

- **screenshot-to-code** - Image to HTML clone. [Homepage](https://github.com/abi/screenshot-to-code)
- **Draw-a-UI** - Sketch to HTML, fun but limited. [Homepage](https://github.com/SawyerHood/draw-a-ui)
- **v0 by Vercel** - Cloud leader, paid, closed source. [Homepage](https://v0.app)
- **Claude artifacts** - Cloud, requires Anthropic API. Excellent quality.
- **Penpot** - Open Figma alternative, not AI itself but pairs well. [Homepage](https://penpot.app)

---

## Gotchas

- **Quality depends almost entirely on the underlying model.** Don't blame OpenUI if a 3B model produces sloppy UI. Try a stronger model first.
- **Docker + Ollama on Linux** needs the `--add-host` flag (or `--network host`) to reach Ollama on the host.
- **Long contexts.** UI generation prompts get long fast (especially with iteration). Watch your model's context window.
- **Export to React/Vue/Svelte** is convenient but adds another transformation step that can introduce bugs. Inspect the output.
- **Less polished than v0.** Editing experience, version history, and team features are minimal.

---

## Resources

- **Repo:** https://github.com/wandb/openui
- **Live demo:** https://openui.fly.dev (still linked from the README, but did not load on 2026-11-10)
- **Issues / discussions:** https://github.com/wandb/openui/issues
