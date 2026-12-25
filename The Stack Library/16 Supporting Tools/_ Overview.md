---
id: ATL063
type: Category Overview
title: "Supporting Tools - Overview"
description: "The dependency infrastructure every other Stack Library category quietly assumes - Obsidian, Git, Docker, Python, ffmpeg."
category: Supporting Tools
tier: Foundation
last-reviewed: 2026-12-24
tags: [overview, infrastructure, dependencies, foundation]
---

# 16 Supporting Tools - overview

The dependency infrastructure. Tools you install *before* (or alongside) the AI tools - they're what makes the rest of the Stack Library possible.

These aren't AI tools themselves. But almost every category assumes some of these are already installed. `git clone` ComfyUI, `docker run` Open WebUI, `pip install` Aider, `brew install` Ollama - every one of those commands depends on tools in this category.

---

## The problem this category solves

You read [[01 Local LLM Runtimes/Ollama|Ollama]]'s install instructions and the first command is `brew install ollama`. What's `brew`? You read [[02 LLM Chat UIs/Open WebUI|Open WebUI]] and the recommended path is Docker. What's Docker? You read [[11 Coding Agents/Aider|Aider]] and it expects a git repo. What's git?

Without this category, every AI tool's install assumes knowledge the reader may not have. With this category, there's one place to learn the foundation tools - and then every AI tool's "Install" section makes sense.

---

## A note on open source strictness

The rest of the Stack Library is strict: open source tools only get "Line of Ten pick" status. This category has to bend a little:

- **Obsidian** is proprietary (free for all uses, including commercial), but it's what *this Stack Library* runs on
- **Docker Desktop** is proprietary, but Docker Engine (the actual container runtime) is Apache 2.0
- **VS Code** is technically open source (MIT) but the Microsoft-branded build adds telemetry; **VSCodium** is the clean OSS build

Each card calls out the OSS status honestly and links to fully-open alternatives where they exist.

---

## Start here

By install order - what to set up first:

1. **[[Package Managers]]** - install Homebrew (Mac), or learn winget (Windows), or know your distro's package manager (Linux)
2. **[[Git]]** - needed for cloning AI tool repos
3. **[[Python with uv]]** - needed for many AI tools
4. **[[Docker]]** - needed for Open WebUI, OpenHands, AnythingLLM server
5. **[[Obsidian]]** - for reading this Stack Library
6. **[[VS Code]]** - if you'll use Cline or Kilo Code
7. **[[ffmpeg]]** - if you'll work with audio or video
8. **[[Playwright MCP]]** - if your agent needs a browser
9. **[[comfyui-mcp]]** - if your agent should make images in ComfyUI
10. **[[LuLu]]** - Mac only, to see and block what your AI tools connect to
11. **[[Caddy]]** - if you put a self-hosted tool on a web address with HTTPS

If you already have these, skip ahead.

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Obsidian]] | 1 | All | Proprietary (free) | **Yes - in-production** | Runs the Stack Library. The pick despite not being OSS. |
| [[Git]] | 1 | All | GPL v2 | **Yes - in-production** | Universal version control. |
| [[Docker]] | 2 | All | Engine: Apache 2.0; Desktop: proprietary | **Yes - in-production** | Container runtime. Many AI tools depend on it. |
| [[Package Managers]] | 1 | All | Various (mostly OSS) | **Yes - in-production** | Homebrew, winget, apt. The "how you install everything." |
| [[Python with uv]] | 1 | All | Python: PSF; uv: MIT | **Yes - in-production** | Runtime for most AI tools. |
| [[VS Code]] | 1 | All | MIT (build is proprietary) | **Yes - in-production** | Editor of choice. VSCodium is the clean OSS version. |
| [[ffmpeg]] | 1 | All | LGPL / GPL | **Yes - in-production** | Audio/video processing. Used everywhere downstream. |
| [[Playwright MCP]] | 2 | All (Node.js 20+) | Apache 2.0 | **Yes - in-production** | Gives any MCP agent a real browser. |
| [[comfyui-mcp]] | 2 | All (Node.js 22.14+ or 24+) | MIT | **Yes - tested** | Lets an agent drive ComfyUI. |
| [[LuLu]] | 1 | macOS only | GPL 3.0 | **Yes - in-production** | Outgoing firewall. See what your AI tools send out. |
| [[Caddy]] | 2 | All | Apache 2.0 | **Yes - in-production** | Web server and reverse proxy with automatic HTTPS. |
| **Node.js** | 1 | All | MIT | On-radar | Required by Promptfoo, OpenUI frontend. [Homepage](https://nodejs.org) |
| **HuggingFace CLI** | 1 | All | Apache 2.0 | On-radar | Download models from HuggingFace. [Docs](https://huggingface.co/docs/huggingface_hub/main/en/guides/cli) |
| **iTerm2 (Mac)** | 1 | macOS | GPL | On-radar | Better terminal than the default. [Homepage](https://iterm2.com) |
| **Windows Terminal** | 1 | Windows | MIT | On-radar | Modern multi-tab Windows terminal. [Microsoft Store] |
| **Tailscale** | 2 | All | Client: BSD; service: proprietary | On-radar | Secure remote access to your local AI. [Homepage](https://tailscale.com) |
| **WSL2** | 2 | Windows | Microsoft (free) | On-radar (Windows users) | Linux on Windows. Needed for many Linux-first AI tools. |

---

## Field watch - emerging

- **OrbStack** (Mac) - Docker Desktop alternative, faster, slicker UX; paid for business. [Homepage](https://orbstack.dev)
- **Podman** - fully OSS Docker alternative, daemon-less. [Homepage](https://podman.io)
- **Colima** - minimal container runtime for Mac, fully OSS. [Homepage](https://github.com/abiosoft/colima)
- **Bun** - Node.js alternative, much faster. [Homepage](https://bun.sh)

---

## Last reviewed

2026-12-24 (Playwright MCP, comfyui-mcp, LuLu and Caddy added).
