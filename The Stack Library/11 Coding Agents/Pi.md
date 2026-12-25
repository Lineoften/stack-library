---
id: ATL042
type: Tool
title: "Pi"
description: "Pi is a minimal terminal tool for coding agents, with mid-session model switching, tree-structured session history, RPC + SDK modes, and optional sandboxing (Docker, OpenShell or a micro-VM)."
status: in-production
tags: [coding, agent, open-source, terminal, sdk]
discovered: prior to 2026-05-17
first-added: 2026-06-09
last-reviewed: 2026-12-24
homepage: https://pi.dev
repo: https://github.com/earendil-works/pi
license: MIT
platforms: [macOS, Linux, Windows]
needs-gpu: false (uses your model)
ram: Light for Pi itself. Depends on the model you connect.
difficulty: 2
interface: Terminal
---

# Pi

> **What it is.** A minimal terminal tool for coding agents. It switches models in the middle of a session, keeps a tree of past sessions you can branch from, and can run inside a sandbox.

> **Why it exists.** Most coding agents are polished apps with one fixed way of working. Pi is built to be changed and built on: you pick the model, the tools and the sandbox, and other tools build on it. [[OpenClaw]] uses its `pi-tui` package.

---

## What it does for a business

**Use it for.** A coding agent in the terminal that can switch models mid-session and run inside a sandbox.

**What it saves.** Free (MIT), so no seat fee. You pay only for the model, and nothing if it is local.

**Your files.** The sandbox option limits the agent to one folder. With a local model nothing leaves your computer; with a hosted one your code goes to its provider.

---

## Stop here if…

- You want a desktop app with buttons and panels. Use [[opencode]] or [[Cline]].
- You do not want to work in a terminal.
- You want something with no choices to make. Pi expects you to connect a model.

---

## Try it in 60 seconds

```bash
curl -fsSL https://pi.dev/install.sh | sh
pi --version
cd /path/to/your/project
pi
```

Pi shows your conversation, an editor for prompts, and a footer with the folder, the model and the session. Choose a model when it asks: a hosted provider, or a local one.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS and Linux

```bash
curl -fsSL https://pi.dev/install.sh | sh
```

The installer pins its dependencies. Update later with `pi update`. The latest release is v1.11.0, 21 December 2026 (per https://github.com/earendil-works/pi/releases, checked 2026-12-24).

### Windows

```powershell
powershell -c "irm https://pi.dev/install.ps1 | iex"
```

### With npm instead

This needs Node.js 22.19 or newer and does not pin transitive dependencies (per https://github.com/earendil-works/pi, checked 2026-12-24).

```bash
npm install -g --ignore-scripts @earendil-works/pi-coding-agent
```

### A local model

Pi works with any OpenAI-compatible address, set in `models.json`. Its docs name Ollama, LM Studio, vLLM and SGLang (per https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md, checked 2026-12-24). For Ollama on the same machine that is `http://localhost:11434/v1`; for [[LM Studio]] it is `http://localhost:1234/v1`. From inside Docker use `host.docker.internal` in place of `localhost`.

---

## First commands that prove it works

```bash
pi --version        # prints a version number
cd /path/to/folder
pi                  # starts a session in that folder
```

In the session, ask it to explain one of your files. A real answer about your file shows the model is connected.

---

## What you can build

- Coding work in the terminal with the model you choose, local or hosted
- Two approaches from the same point in a session, keeping the better one
- Your own tools on Pi's SDK
- Coding inside a sandbox, so the agent only sees what you give it. The README lists three ways: plain Docker, OpenShell, and the Gondolin extension, which keeps Pi on your computer and runs its tools in a local Linux micro-VM (per https://github.com/earendil-works/pi, checked 2026-12-24)

---

## Line of Ten verdict

We tested Pi and we recommend it. On the June 2026 Hugging Face coding-agent leaderboard it was the top open source agent, at 56.5 on Qwen3.6-35B-A3B, ahead of OpenClaw, Qwen Code and [[opencode]] on the same model. Its strength is control: any model, switched mid-session, and a sandbox when you want one. Its weakness is polish, because it is built for extending and embedding more than for a finished desktop feel. For an easier start in an ordinary app window, try [[opencode]].

---

## Pairs with

- [[OpenClaw]] - credits Pi and uses its `pi-tui` package; Pi's README points to it as a real-world integration (per https://github.com/openclaw/openclaw, checked 2026-12-24)
- [[opencode]] - a similar coding agent as a desktop app
- [[LM Studio]] - a local model server for Pi
- [[Ollama]] - a local model for Pi to use
- [[Docker]] - the sandbox option

---

## Closest alternatives

- **[[opencode]]** - native desktop app, easier start.
- **[[Aider]]** - terminal pair programmer that commits as it goes.
- **[[Cline]]** - the same idea inside VS Code.
- **[[Claude Code]]** - the closed source quality reference.

---

## Gotchas

- **Node version coupling.** Pi installs under the active Node version's bin folder. Switching Node with `nvm use` can make `pi` disappear from the PATH until you switch back or reinstall.
- **Terminal redraw.** It works in the usual terminals. After resizing mid-session, press Ctrl+L to redraw.
- **The installer uses npm underneath.** Installing from the vendor and from npm land in the same place. This is only an honest detail.

---

## Resources

- Homepage: https://pi.dev
- Docs: https://docs.earendil.com/pi/latest (pi.dev/docs/latest now redirects here)
- Quickstart: https://docs.earendil.com/pi/latest/quickstart
- Repo (MIT): https://github.com/earendil-works/pi
- Pi, opencode and Hermes on the same local model, measured by Onticpost: https://onticpost.com/pi-vs-opencode-vs-hermes-same-local-model/
