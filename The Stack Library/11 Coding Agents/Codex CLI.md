---
id: ATL093
type: Tool
title: "Codex CLI"
description: "OpenAI's open-source coding agent for the terminal: it reads your project, edits files and runs commands inside a sandbox, with OpenAI's hosted models or a local model through Ollama or LM Studio."
resource: https://github.com/openai/codex
name: Codex CLI
homepage: https://developers.openai.com/codex
repo: https://github.com/openai/codex
license: Apache-2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false (hosted models); for local models, whatever your Ollama or LM Studio model needs
ram: light on its own; a local model needs whatever that model needs in Ollama or LM Studio
difficulty: 2
interface: CLI (terminal UI) + non-interactive `codex exec`
status: on-radar
first-added: 2026-11-11
last-reviewed: 2026-11-11
tags: [coding-agent, terminal, cli, openai, sandbox, local-models, ollama, lm-studio]
---

# Codex CLI

> **What it is.** OpenAI's open-source coding agent for the terminal: it reads your project, edits files and runs commands inside a sandbox, with OpenAI's hosted models or a local model through Ollama or LM Studio.

> **Why it exists.** Coding agents need to touch your files and your shell, which means you want to see the code that does it and control what it may run. OpenAI publishes Codex CLI under Apache-2.0, written in Rust, as the terminal side of its Codex product. It is for developers who want an agent in the terminal with a clear sandbox model, and who may want to switch between a hosted model and a local open-weights one with a single flag.

---

## What it does for a business

**Use it for.** A coding agent in the terminal that works inside a sandbox and shows each edit. We have not tested it.

**What it saves.** Free to run (Apache 2.0). By default you pay for the hosted model it uses, or nothing if you point it at a local one.

**Your files.** By default your code goes to OpenAI. With its local mode and a local model, nothing leaves your computer.

---

## Stop here if…

- You want a fully local setup and nothing else. Local models work through `--oss`, but the default path, the docs and most features assume an OpenAI model and an account.
- You have no ChatGPT plan and no OpenAI API key, and no machine that can run a capable local model. One of the three is required.
- You are not comfortable reading what an agent proposes before approving it. Start in the `read-only` sandbox until you are.
- You only want inline code completion in an editor. See [[Kilo Code]], which adds inline autocomplete (not tested by Line of Ten yet).

---

## Try it in 60 seconds

Install with the official script, open a project folder and run `codex`. On first run, choose "Sign in with ChatGPT" (or another sign-in method), then ask it about the project.

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh
cd my-project
codex
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# standalone installer
curl -fsSL https://chatgpt.com/codex/install.sh | sh

# or Homebrew
brew install --cask codex

# or npm
npm install -g @openai/codex
```

Native builds exist for Apple Silicon (arm64) and Intel (x86_64). The CLI itself needs no GPU. If you run a local model through `--oss`, Apple Silicon is where that is practical on a Mac, since the model runs in Ollama or LM Studio on Metal.

### Windows

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

Or `npm install -g @openai/codex`. The official docs have separate pages for the Windows sandbox and for running under WSL.

### Linux

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh

# or
npm install -g @openai/codex
```

Prebuilt musl binaries cover x86_64 and arm64, and are also on the GitHub releases page.

### Using a local model

Install Ollama or LM Studio, pull a model there, then start Codex with `--oss`. `--local-provider` picks the provider for one run (`ollama` or `lmstudio`); without it, Codex uses `oss_provider` from your config or asks you to choose.

```bash
codex --oss --local-provider ollama
```

To make a local provider the default, set it in the user-level `~/.codex/config.toml` (project-level config files cannot set provider keys):

```toml
oss_provider = "ollama" # or "lmstudio"
```

The docs also show defining a custom provider that points at Ollama's OpenAI-compatible endpoint:

```toml
[model_providers.local_ollama]
name = "Ollama"
base_url = "http://localhost:11434/v1"
```

---

## First commands that prove it works

```bash
# interactive session in the current project
codex

# safe first run: the agent may read but not write
codex --sandbox read-only

# the docs' suggested setting for low-friction local work
codex --sandbox workspace-write --ask-for-approval on-request

# one non-interactive task, for scripts and CI
codex exec "explain what this repository does"

# pick up a previous session
codex resume

# sign in with an API key instead of a ChatGPT plan
printenv OPENAI_API_KEY | codex login --with-api-key
```

Success looks like a full-screen terminal interface that answers about your project. When the agent wants to run a command or edit a file outside what the sandbox allows, it stops and asks you to approve it.

---

## What you can build

- Small features and fixes in an existing repo, with every edit shown as a diff before it lands
- A scripted code review or test-fixing step using `codex exec` in CI
- An offline coding agent on a capable machine, using `--oss` with a local model
- A side-by-side test of a hosted model and a local model on the same task, by switching one flag

---

## Line of Ten verdict

Not tested by Line of Ten yet. Codex CLI is for developers who want a terminal coding agent with a clear sandbox, on a hosted OpenAI model or on a local one through `--oss`.

What to watch: the repo shows an Apache-2.0 project under very active development, with stable and alpha releases landing several times a week (rust-v0.167.1 on 2026-11-10). Its official docs document local providers through `--oss`, `--local-provider` and `oss_provider`.

---

## Pairs with

- [[01 Local LLM Runtimes/Ollama|Ollama]] - the local provider behind `--oss --local-provider ollama`
- [[16 Supporting Tools/Git|Git]] - commit before each agent session so any change can be rolled back
- [[16 Supporting Tools/AGENTS.md (convention)|AGENTS.md (convention)]] - project instructions the agent reads
- [[19 AI Platforms/OpenRouter|OpenRouter]] - one route to other hosted models through a custom provider

---

## Closest alternatives

- **Claude Code** - Anthropic's terminal agent. See [[11 Coding Agents/Claude Code|Claude Code]].
- **opencode** - open-source terminal agent that works with many providers. See [[11 Coding Agents/opencode|opencode]].
- **Aider** - mature, git-aware terminal agent, model-agnostic. See [[11 Coding Agents/Aider|Aider]].

---

## Gotchas

- **It moves fast.** Releases land almost daily, alpha builds included. Flags and config keys change; check the docs for your version rather than an old blog post.
- **Docs have moved.** Links under developers.openai.com now redirect to a new docs site. Follow the redirect rather than trusting an old copy.
- **Provider keys belong in the user config.** `oss_provider` and `model_providers` set in a project's `.codex/config.toml` are ignored.
- **Local models vary a great deal at agent work.** A model that chats well may still fail at tool calls and file edits.
- **`danger-full-access` means exactly that.** Keep it for throwaway containers.

---

## Resources

- **Homepage:** https://developers.openai.com/codex
- **Docs:** https://developers.openai.com/codex/cli
- **CLI reference:** https://learn.chatgpt.com/docs/cli/reference
- **Advanced config (local providers):** https://developers.openai.com/codex/config-advanced
- **Repo:** https://github.com/openai/codex
- **Releases:** https://github.com/openai/codex/releases
- **Community:** GitHub issues and discussions on the repo
