---
id: ATL035
type: Tool
title: "Claude Code"
description: "Anthropic's agentic coding tool."
status: in-production
tags: [coding, agent, closed-source, anthropic, cli]
discovered: prior to 2026-05-17
last-reviewed: 2026-11-13
license: Proprietary (all rights reserved), under Anthropic commercial terms
platforms: [macOS, Linux, Windows]
needs-gpu: false (runs on Anthropic's hosted models)
ram: Light
difficulty: 1
interface: Terminal
---

# Claude Code

> **What it is.** Anthropic's coding agent for the terminal. It reads your project, edits files and runs commands, and asks before it makes changes. It is closed source and paid.

> **Why it exists.** It is a coding agent from the maker of the model it uses. In this library it is also the quality reference that the open source coding agents are compared with.

---

## What it does for a business

**Use it for.** Handing a coding task to an agent in the terminal: bug fixes, new features with their tests, and explanations of an unfamiliar codebase, from a plain instruction. We tested it and recommend it.

**What it saves.** It is paid and closed source, so it adds a cost, billed by Anthropic. The saving is developer time, not licence fees. Use Pi, opencode or Aider if you need open source. (Aider: not tested by Line of Ten yet)

**Your files.** It runs on Anthropic's hosted models, so the code it reads is sent to Anthropic. Check that this fits your confidentiality terms before using it on private work.

---

## Stop here if…

- You must use only open source tools. Use [[Pi]], [[opencode]] or [[Aider]]. (Aider: not tested by Line of Ten yet)
- Your code must not leave your computer. Claude Code runs on Anthropic's hosted models, so what it reads is sent to Anthropic.
- You do not want a paid service. It uses Anthropic API credits or a plan.

---

## Try it in 60 seconds

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
cd /path/to/your/project
claude
```

The first time you run `claude` it asks you to sign in.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS, Linux and WSL

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

### Windows

In PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
```

In CMD:

```text
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

### With a package manager

```bash
brew install --cask claude-code
```

```powershell
winget install Anthropic.ClaudeCode
```

The old `npm install -g @anthropic-ai/claude-code` route is marked deprecated in the project README.

---

## First commands that prove it works

```bash
claude --version     # open a new terminal first; prints a version number
cd /path/to/project
claude               # starts a session; sign in the first time
```

If `claude` is not found after installing, the install folder is not on your PATH yet. Open a new terminal window. The Claude Code setup page explains how to fix the PATH.

---

## What you can build

- Bug fixes across a project from a plain instruction
- New features with the tests to go with them
- Explanations of an unfamiliar codebase
- Git work from the session, such as commits

---

## Line of Ten verdict

We tested Claude Code and we recommend it. It is closed source and billed by Anthropic, so it adds a cost, and what it reads goes to Anthropic. On the June 2026 Hugging Face coding-agent leaderboard it scored 64.8, about 8 points above the best open source agent, [[Pi]], at 56.5 on the same setup. If you cannot use a proprietary tool, [[Pi]], [[opencode]] and [[Aider]] (not tested by Line of Ten yet) are the open source choices. If you can, it is the benchmark the others are measured against.

---

## Pairs with

- [[Pi]] - the open source comparison
- [[opencode]] - the desktop app, which can use Claude Code's sign-in
- [[Aider]] - an open source terminal peer
- [[Git]] - sessions work through version control

---

## Closest alternatives

- **[[Pi]]** - open source terminal agent.
- **[[opencode]]** - open source desktop app.
- **[[Aider]]** - open source pair programmer.
- **[[Codex CLI]]** - OpenAI's open source coding agent. Not tested by Line of Ten yet.

---

## Gotchas

- **Usage is billed.** It runs on Anthropic API credits or a plan, so watch long sessions.
- **Your code goes to Anthropic.** Check this against your confidentiality terms before using it on private work.
- **The PATH.** A fresh install may need a new terminal window before `claude` is found.

---

## Resources

- Docs: https://code.claude.com/docs/en/overview
- Quickstart: https://code.claude.com/docs/en/quickstart
- Setup: https://code.claude.com/docs/en/setup
- Repo (issues and plugins; not open source): https://github.com/anthropics/claude-code
