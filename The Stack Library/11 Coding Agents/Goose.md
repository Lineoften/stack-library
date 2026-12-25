---
id: ATL127
type: Tool
title: "Goose"
description: "An open-source general agent for coding, research and automation, with a desktop app and a CLI, that works with local models and MCP tools."
resource: https://goose-docs.ai
name: Goose
homepage: https://goose-docs.ai
repo: https://github.com/aaif-goose/goose
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your model backend)
ram: depends on the model you run; the agent itself is light
difficulty: 2
interface: Desktop app + CLI + ACP (Agent Client Protocol)
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [coding-agent, agent, mcp, desktop-app, cli, local-models, linux-foundation]
---

# Goose

> **What it is.** An open-source general agent for coding, research and automation, with a desktop app and a CLI, that works with local models and MCP tools.

> **Why it exists.** Goose started at Block as an agent that does the work, not one that only suggests code: it edits files, runs commands and tests, and reaches other tools through the Model Context Protocol. It now sits in the Agentic AI Foundation (AAIF) at the Linux Foundation, and the repo moved from `block/goose` to `aaif-goose/goose` (per https://github.com/aaif-goose/goose, checked 2026-12-24). The same repo holds oi-kit, the Rust parts Goose is built from, for people who want to build their own agent.

---

## What it does for a business

**Use it for.** An assistant on your own computer that can act: fix a bug across several files, write and run a script that tidies a folder of spreadsheets, research a topic and write up notes, or drive other tools through MCP extensions. Point it at a local model and your code and files stay on your computer.

**What it saves.** Free and open source. With a local model there are no per-token fees.

**Your files.** With a local model, prompts go only to your model server. Goose asks on first run whether to share anonymous usage data, and **Yes is pre-selected** (see Gotchas).

---

## Stop here if…

- You want an agent inside VS Code. Use [[Cline]], or [[Kilo Code]] (not tested by Line of Ten yet).
- You will not read the first-run question. Pressing Enter opts you in to usage data.
- Your local model has no tool calling. Goose's docs say it relies on tool calling, so pick a model that supports it.

---

## Try it in 60 seconds

```bash
# macOS and Linux: the CLI
curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash
goose configure      # pick a provider, for example LM Studio or Ollama
goose session
```

Or download the desktop app for macOS, Windows or Linux from https://goose-docs.ai/docs/getting-started/installation. Commands per that page, checked 2026-12-24. The latest release is v1.64.0, 17 December 2026 (per https://github.com/aaif-goose/goose/releases, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# desktop app
brew install --cask block-goose

# CLI
brew install block-goose-cli
```

The desktop app is also a direct download for Apple Silicon and Intel. If the app shows no window on launch, the docs say to check that `~/.config` is readable and writable.

### Windows

Download `Goose-win32-x64-setup.exe` from the install page. It installs for the current user, with no administrator rights. For the CLI, run the same `download_cli.sh` script from Git Bash or MSYS2, or use the PowerShell script:

```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/aaif-goose/goose/main/download_cli.ps1" -OutFile "download_cli.ps1"
.\download_cli.ps1
```

### Linux

DEB, RPM, Flatpak and Snap packages for the desktop app are on the install page. The CLI:

```bash
curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash
```

Add `CONFIGURE=false` before `bash` to skip the interactive setup.

---

## First commands that prove it works

```bash
goose --version
goose configure          # choose LM Studio (localhost:1234) or Ollama
goose session            # start a chat in the terminal
```

Then ask it for a small job, such as "create hello.py that prints the date, then run it". Success looks like a new file and its output in the session. `goose update` updates the CLI.

Goose's provider list includes LM Studio (connects to `localhost:1234` by default) and Ollama (set by `OLLAMA_HOST`), and it can also load some local models directly with no separate server (per https://goose-docs.ai/docs/getting-started/providers and the README, checked 2026-12-24).

---

## What you can build

- A local coding agent in a desktop window, with no IDE needed
- Automations that combine files, shell commands and MCP tools such as a browser ([[Playwright MCP]])
- Your own app with Goose as its agent, started as `goose acp` and spoken to over the Agent Client Protocol
- A custom Goose build with your own default provider, extensions and branding (see `CUSTOM_DISTROS.md` in the repo)

---

## Line of Ten verdict

We tested it and we recommend it. Goose ran a file-writing task with a local model through LM Studio, and the prompt went only to the local server. It is a good fit for people who want one agent for coding and general tasks, in a desktop app or a terminal.

The one thing to know is usage data. On first run Goose asks to share anonymous usage data and lists what it collects: OS, version, provider and model, extension and tool names with counts, session length and token totals, and error types. It says it never collects conversations, code or tool arguments. Yes is pre-selected. In testing, answering Yes sent a connection to PostHog. Answering No meant a whole session made no outside requests at all: no update check and no catalogue download.

So answer **No** at the prompt, or set `GOOSE_TELEMETRY_OFF` before the first run, if you want nothing to leave your computer. Then give it a local model with good tool calling.

---

## Pairs with

- [[LM Studio]] or [[Ollama]] - the local model server
- [[Gemma 4]] - a local model with tool use
- [[Playwright MCP]] - gives Goose a browser
- [[Claude Code]] and [[opencode]] - other agents to compare on the same task

---

## Closest alternatives

- **[[opencode]]** - desktop app and CLI coding agent, MIT
- **[[Hermes Agent]]** - general agent with skills and memory it builds itself
- **[[ZeroClaw]]** - a single Rust binary agent that sent nothing outside in testing
- **[[Pi]]** - minimal terminal agent built for extensions

---

## Gotchas

- **Yes is the default for usage data.** The answer is saved as `GOOSE_TELEMETRY_ENABLED` in `~/.config/goose/config.yaml`. Change it with `goose configure`, or override it with `GOOSE_TELEMETRY_OFF`.
- **The payload could not be read in testing.** Goose uses the system certificate store, so a test proxy could not decrypt it. The list above is Goose's own disclosure, and the names found in the binary matched it.
- **Homebrew names still say "block".** The cask is `block-goose` and the formula `block-goose-cli`, from the project's earlier home.
- **Tool calling is required.** Models without it will not work well; the docs note that some OpenAI reasoning models are unsupported for that reason.
- **Fast release pace.** Releases come about weekly. Read the release notes before updating a setup you depend on.

---

## Resources

- **Docs:** https://goose-docs.ai
- **Install:** https://goose-docs.ai/docs/getting-started/installation
- **Providers:** https://goose-docs.ai/docs/getting-started/providers
- **Repo:** https://github.com/aaif-goose/goose
- **Releases:** https://github.com/aaif-goose/goose/releases
- **Discord:** https://discord.gg/n8R5VaWDAn
