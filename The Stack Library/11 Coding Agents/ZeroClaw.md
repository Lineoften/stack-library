---
id: ATL128
type: Tool
title: "ZeroClaw"
description: "A personal AI agent in one Rust binary: it talks to local or cloud models, reaches you through chat apps and the terminal, and asks before it writes files."
resource: https://www.zeroclaw.com
name: ZeroClaw
homepage: https://www.zeroclaw.com
repo: https://github.com/zeroclaw-labs/zeroclaw
license: MIT OR Apache 2.0 (your choice)
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your model backend)
ram: depends on the model you run; the agent itself is light
difficulty: 2
interface: CLI + web dashboard + chat channels + ACP
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [agent, coding-agent, rust, personal-assistant, local-models, privacy]
---

# ZeroClaw

> **What it is.** A personal AI agent in one Rust binary: it talks to local or cloud models, reaches you through chat apps and the terminal, and asks before it writes files.

> **Why it exists.** Agents like [[OpenClaw]] and [[Hermes Agent]] showed that people want one assistant across their chat apps and their computer. ZeroClaw takes the same idea and puts it in a single small program you configure with one TOML file. Its README puts it as "You own the agent. You own the data. You own the machine it runs on." Default autonomy is supervised: medium-risk actions need approval and high-risk ones are blocked (per https://github.com/zeroclaw-labs/zeroclaw, checked 2026-12-24).

---

## What it does for a business

**Use it for.** A private assistant on your own computer or a small server: write and edit files in a project folder, run commands, answer messages from Telegram, Discord, Matrix or email, and run scheduled jobs. With a local model, nothing leaves your machine.

**What it saves.** Free and open source. With a local model there are no per-token fees.

**Your files.** In testing, ZeroClaw sent nothing outside: no telemetry, no update check, only traffic to the local model server. Its runtime trace and memory database stay on your computer.

---

## Stop here if…

- You want a point-and-click app. ZeroClaw is set up in a terminal and a TOML file, with a web dashboard after that.
- You want an agent inside your editor. Use [[Cline]], or [[Kilo Code]] (not tested by Line of Ten yet).
- You need a config format that stays still. The config schema is versioned and has changed between releases; read the release notes before you update.

---

## Try it in 60 seconds

```bash
# macOS or Linux
curl -fsSL https://raw.githubusercontent.com/zeroclaw-labs/zeroclaw/master/install.sh | sh
"${CARGO_HOME:-$HOME/.cargo}/bin/zeroclaw" quickstart
```

`quickstart` asks for a provider and writes a working config. Then `zeroclaw agent -a <alias>` starts a chat with the agent you named. Commands per the README, checked 2026-12-24. The latest release is v0.9.1, 13 December 2026 (per https://github.com/zeroclaw-labs/zeroclaw/releases, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install zeroclaw
# or the install script above
```

Homebrew gives you `brew services` support. The macOS guide covers Intel and Apple Silicon (per https://github.com/zeroclaw-labs/zeroclaw/blob/master/docs/book/src/setup/macos.md, checked 2026-12-24).

### Windows

Use the prebuilt binary path in the Windows guide: a PowerShell script downloads the release zip, checks its `SHA256SUMS` entry, and puts `zeroclaw.exe` on your PATH. The guide says this is the only install that needs no Rust toolchain (per https://github.com/zeroclaw-labs/zeroclaw/blob/master/docs/book/src/setup/windows.md, checked 2026-12-24).

### Linux

```bash
curl -fsSL https://raw.githubusercontent.com/zeroclaw-labs/zeroclaw/master/install.sh | sh
zeroclaw service install     # register as a systemd service
zeroclaw service start
```

There are also guides for Docker, NixOS and FreeBSD in the repo.

---

## First commands that prove it works

```bash
zeroclaw quickstart
zeroclaw agent -a <alias>    # the agent name from your config, for example default
```

To use a local model, ZeroClaw has ready slots for LM Studio, llama.cpp, vLLM and others (per `docs/book/src/providers/custom.md`, checked 2026-12-24). A provider entry for LM Studio looks like this:

```toml
[providers.models.lmstudio.default]
uri = "http://127.0.0.1:1234/v1"
model = "google/gemma-4-31b-qat"
```

Keep the `/v1` on the address. Ask it to write a small file in its workspace. Success looks like an approval prompt (`[Y]es / [N]o / [A]lways for file_write`) and then the file.

---

## What you can build

- A private assistant that answers on Telegram or Matrix from a model on your own computer
- Scheduled jobs and event-triggered procedures with approval steps (its SOP engine)
- A small home or office server agent, run as a system service
- Hardware projects: it supports GPIO, I2C and SPI boards such as Raspberry Pi and ESP32

---

## Line of Ten verdict

We tested it and we recommend it for people who care most about what leaves their computer. With a local model through LM Studio, ZeroClaw finished a file-writing task and made no outside connections at all, across setup, launch and use. There are no analytics or crash-reporting libraries in the binary, and it only updates when you run `zeroclaw update`.

File writes need your approval by default, which is the right default. Answer `A` (always) only for a workspace you are happy for it to change.

Where it falls short: setup is a config file, not a window, and the config format moves between releases. It suits a technical user who wants a quiet, local agent across chat apps. For a coding agent in a desktop window, take [[opencode]].

---

## Pairs with

- [[LM Studio]] or [[Ollama]] - the local model server
- [[Gemma 4]] - a local model with tool use
- [[Docker]] - one of its sandbox options

---

## Closest alternatives

- **[[OpenClaw]]** - personal assistant across chat apps, Node.js
- **[[Hermes Agent]]** - general agent with skills and memory, many apps
- **[[Goose]]** - desktop and CLI agent; asks before sharing usage data

---

## Gotchas

- **The `/v1` matters.** An LM Studio or other OpenAI-compatible address without `/v1` fails.
- **The quickstart is an interactive checklist.** It is easy to stop halfway; run it again or edit `~/.zeroclaw/config.toml`.
- **YOLO mode exists.** The docs offer a mode that skips the safety gates on development machines. Keep it off anywhere with real files.
- **Beware look-alikes.** The README says the only official repo is `zeroclaw-labs/zeroclaw`, and other repos or packages using the name are not affiliated.
- **Trademark.** The code is MIT or Apache 2.0, but the ZeroClaw name and logo are trademarks of ZeroClaw Labs.

---

## Resources

- **Homepage:** https://www.zeroclaw.com
- **Docs:** https://docs.zeroclaw.com/master/en/introduction.html
- **Repo:** https://github.com/zeroclaw-labs/zeroclaw
- **Releases:** https://github.com/zeroclaw-labs/zeroclaw/releases
- **Discord:** https://www.zeroclaw.com/discord
