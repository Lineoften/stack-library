---
id: ATL038
type: Tool
title: "Hermes Agent"
description: "Hermes Agent is an open-source, self-improving agent."
status: in-production
tags: [coding, agent, open-source, self-improving]
discovered: 2026-06-09
first-added: 2026-06-09
last-reviewed: 2026-12-24
homepage: https://hermesagent.com
repo: https://github.com/NousResearch/hermes-agent
license: MIT
platforms: [macOS, Linux, Windows]
needs-gpu: false (uses your model)
ram: Light for Hermes itself. Depends on the model you connect.
difficulty: 2
interface: Terminal, desktop app, mobile apps and chat gateway
---

# Hermes Agent

> **What it is.** An open source general agent from Nous Research. It works in a terminal, in a desktop app, in iPhone and Android apps, and from chat apps through one gateway (per https://github.com/NousResearch/hermes-agent, checked 2026-12-24). It keeps memory, builds its own skills after complex tasks, and refines them as you use it.

> **Why it exists.** Most agents forget everything when a session ends. Hermes keeps curated memory and skills, and can search your past sessions, so it gets better at the jobs you repeat. It is not only for code.

---

## What it does for a business

**Use it for.** An agent for jobs you repeat, reached from the terminal or from Slack, Telegram, WhatsApp, Discord or Signal. It keeps memory and builds skills from past work. We tested it and recommend it.

**What it saves.** Free (MIT), so no seat fee. You pay only for the model you choose, and nothing if it is local.

**Your files.** With a local model, your work stays on your computer. Its chat gateway sends messages through whichever chat service you connect, so keep private material out of those chats.

---

## Stop here if…

- You only want a coding tool. [[Pi]] or [[Aider]] (not tested by Line of Ten yet) are simpler.
- You do not want an agent connected to chat services. The gateway talks to Telegram, Discord, Slack, WhatsApp and Signal, so messages pass through whichever you connect.
- You want no setup. Hermes asks you to choose a model and which tools are on.

---

## Try it in 60 seconds

```bash
curl -fsSL https://hermesagent.com/install.sh | bash
hermes
```

That starts a conversation in the terminal. Run `hermes model` first if you want to choose the model.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

The latest release is v1.1.0, 23 December 2026 (per https://github.com/NousResearch/hermes-agent/releases, checked 2026-12-24). The project moved its site from hermes-agent.nousresearch.com to hermesagent.com; the old address now redirects.

### Desktop and mobile apps

Download Hermes Desktop from https://hermesagent.com/desktop. The iPhone and Android apps are linked from https://hermesagent.com/mobile (per https://github.com/NousResearch/hermes-agent, checked 2026-12-24).

### macOS, Linux and WSL2

```bash
curl -fsSL https://hermesagent.com/install.sh | bash
```

### Windows

In PowerShell:

```powershell
iex (irm https://hermesagent.com/install.ps1)
```

The installer sets up the tools Hermes needs in Hermes' own folder, such as Python 3.14, Node.js, ripgrep and FFmpeg, and does not replace your system Git (per https://github.com/NousResearch/hermes-agent, checked 2026-12-24). The project README lists them. On Windows, antivirus can quarantine `uv.exe` in `%LOCALAPPDATA%\hermes\bin`. The README says to exclude that `bin` folder.

### Choose a model and tools

```bash
hermes model     # choose your provider and model
hermes tools     # choose which tools are on
```

It works with Nous Portal, OpenRouter, OpenAI, or your own endpoint, so a model on your own computer works too.

---

## First commands that prove it works

```bash
hermes           # start chatting
hermes model     # shows or changes the model
hermes tools     # shows which tools are enabled
```

Ask a question and read the answer. A reply from the model you chose shows it is connected.

---

## What you can build

- An assistant you reach from Slack, Telegram or WhatsApp for jobs you hand over
- Skills it saves after a complex task, so the next one goes faster
- Search across your past sessions
- A terminal agent that runs on a local model

---

## Line of Ten verdict

We tested Hermes Agent and we recommend it. It works with any model, including one on your own computer, so you can keep it local. Its memory and skills are what set it apart. In the README's own terms, "self-improving" means curated memory and skills it creates and refines, with no claim of training a model on your data. Onticpost compared it with [[Pi]] and [[opencode]] on the same local model (https://onticpost.com/pi-vs-opencode-vs-hermes-same-local-model/).

---

## Pairs with

- [[Pi]] - a minimal terminal agent for comparison
- [[opencode]] - the desktop app alternative
- [[LM Studio]] - a local model server for Hermes
- [[Ollama]] - a local model for Hermes to use
- [[OpenRouter]] - one route to many hosted models

---

## Closest alternatives

- **[[OpenClaw]]** - a personal assistant across chat apps. It credits Pi and uses Pi's `pi-tui` package (per https://github.com/openclaw/openclaw, checked 2026-12-24). Not tested by Line of Ten yet.
- **[[Pi]]** - more minimal and more extensible.
- **[[Aider]]** - coding only, commits as it goes.

---

## Gotchas

- **The gateway sends messages through chat services.** Anything you say in Telegram, Slack or the others passes through that service.
- **It installs its own tools.** Hermes sets up what it needs in its own folder, not across your system.
- **On Windows, antivirus can flag `uv.exe`.** The README says to exclude the `%LOCALAPPDATA%\hermes\bin` folder, not the file, because the tool updates itself.
- **Model choice matters.** Weaker models give weaker agents, whatever the tool.

---

## Resources

- Homepage: https://hermesagent.com
- Docs: https://hermesagent.com/docs
- Repo (MIT): https://github.com/NousResearch/hermes-agent
- Pi, opencode and Hermes on the same local model, measured by Onticpost: https://onticpost.com/pi-vs-opencode-vs-hermes-same-local-model/
