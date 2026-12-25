---
id: ATL040
type: Tool
title: "OpenClaw"
description: "OpenClaw is an open-source personal AI assistant. It credits Pi and uses Pi's pi-tui package."
difficulty: 2
status: on-radar
tier: explore-later
tags: [coding, agent, open-source, pi]
discovered: prior to 2026-06-09
last-reviewed: 2026-11-10
---

# OpenClaw

**Status: on-radar. Not yet evaluated by Line of Ten.**

> OpenClaw is an open-source personal AI assistant. It credits Pi and uses Pi's `pi-tui` package. Pi's docs cite it as the canonical "real-world integration" example.

## What it does for a business

**Use it for.** A personal AI assistant that you reach from chat apps such as Slack, Teams and WhatsApp, with one gateway running on your own computer. We have not evaluated it.

**What it saves.** Free (MIT), run by an independent foundation with no paid tier or hosted service, so there is nothing to subscribe to.

**Your files.** The gateway runs on your computer. What the assistant sends out depends on the model and the chat apps you connect.

---

## Why it's on the radar

Two independent reasons:

1. **Documented in Pi's own materials** as the SDK reference integration (pi.dev cites `https://github.com/OpenClaw/OpenClaw`).
2. **#3 by token usage** on the OpenRouter "Apps using Nex-N2-Pro (free)" leaderboard in June 2026 - real adoption, not just a demo.

## What we know

- Open source
- Active enough to be a top-5 app by OpenRouter token usage

Checked 2026-11-10 from the repo (https://github.com/openclaw/openclaw):
- Licence: MIT, (c) OpenClaw Foundation, which the README describes as an independent 501(c)(3) with no paid tier, hosted service or token. Latest release 2026.11.3 (2026-11-10).
- It is a personal AI assistant rather than a coding-only agent: one local Gateway connects it to Discord, iMessage, Slack, Teams, Telegram, WhatsApp and 20+ more channels, with native apps for macOS, iOS, Android, Windows and Linux.
- Install: `curl -fsSL https://openclaw.ai/install.sh | bash` (macOS/Linux/WSL2) or `npm install -g openclaw@latest`; then `openclaw onboard --install-daemon`. Needs Node 24.16+ or 26.1+.
- Pi link: the README thanks Mario Zechner for pi, and `package.json` depends on `@earendil-works/pi-tui`. Whether it still uses Pi's agent SDK was not confirmed on this check.
- Homepage: https://openclaw.ai, docs: https://docs.openclaw.ai

## Not yet confirmed

- How it differs from running Pi natively in a terminal
- Whether it still uses Pi's agent SDK, and whether that version matches current Pi

## Line of Ten verdict

Not tested by Line of Ten yet. OpenClaw is for people who want one personal AI assistant they can reach from the chat apps they already use, with the gateway running on their own computer. What to watch: every chat app you connect carries your messages through that service, and the model you choose decides what else leaves your computer. It is a general assistant, not a coding-only agent, so for code alone [[Pi]] or [[opencode]] are simpler.

## Pairs with

- [[Pi]] (OpenClaw credits Pi and uses its `pi-tui` package)
