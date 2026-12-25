---
id: ATL036
type: Tool
title: "Cline"
description: "A VS Code-integrated coding agent. Watch the AI read your files, edit code, and run commands - all inside your editor."
resource: https://cline.bot
name: Cline
homepage: https://cline.bot
repo: https://github.com/cline/cline
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: minimal for the extension itself
difficulty: 2
interface: VS Code extension
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [agent, coding, vscode, visual, demo-ready]
---

# Cline

> **What it is.** A VS Code-integrated coding agent. Watch the AI read your files, edit code, and run commands - all inside your editor.

> **Why it exists.** [[Aider]] is great in a terminal but invisible to people who don't live there. Cline puts the same agentic workflow into VS Code with a side panel - every action the agent takes is visible (file opened, edit proposed, command run), and you approve each step. The visibility is the value. For demos, for developers who want to *see* what the AI is doing, Cline is the better tool.

---

## What it does for a business

**Use it for.** A coding agent inside VS Code that shows every file it opens and every change it proposes, and waits for approval.

**What it saves.** Free (Apache 2.0), so no per-seat fee. You pay only for the model, and nothing if it is local.

**Your files.** With a local model, code stays on your computer. If you paste a cloud key, the code it works on is sent to that provider. Nothing changes without your approval.

---

## Stop here if…

- You're not a VS Code user - use [[Aider]] (terminal) or another editor's agent (Aider: not tested by Line of Ten yet)
- You want full autonomy without supervision - use [[OpenHands]]
- You haven't configured a model backend yet (Ollama, Claude, OpenAI, etc.)

---

> **Checked 2026-11-10.** Cline is no longer only a VS Code extension. The README now lists a CLI (`npm i -g cline`, 3.0.74 on npm), a desktop app for macOS and Windows, a JetBrains plugin (the README says the JetBrains plugin is not open-sourced), and an SDK (`npm install @cline/sdk`). Latest tagged release: v4.1.26 (2026-10-26). Licence still Apache 2.0. Source: https://github.com/cline/cline

## Try it in 60 seconds

In VS Code:
1. Cmd/Ctrl+Shift+X opens Extensions
2. Search "Cline"
3. Install (by "Cline")
4. Click the Cline icon in the activity bar
5. Configure a model (Ollama auto-detects; or paste a Claude/OpenAI API key)
6. Type a task

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

1. Open VS Code
2. Cmd+Shift+X
3. Search "Cline" - install the extension by "Cline"
4. Click the Cline icon in the activity bar (left sidebar)
5. Configure your model provider in the settings panel that appears

### Windows

Same - Cline is a VS Code extension. Install via Extensions panel.

### Linux

Same. Install via the VS Code Extensions panel.

---

## First commands that prove it works

After install:

1. Open a project folder in VS Code
2. Click the Cline icon in the activity bar
3. Choose a provider in the dropdown - **Ollama** for local, or configure Claude/OpenAI keys
4. Choose a model
5. Type a task in the prompt: *"Add a function to utils.py that takes a list and returns the sum, with a test in test_utils.py."*
6. Cline asks for confirmation, then reads files, proposes edits, asks before running commands
7. Approve each step (or use "auto-approve" toggles for tasks you trust)

Built-in tools Cline can use:
- Read/write/edit files in your workspace
- Run terminal commands (with your approval)
- Use the file search across your codebase
- Run the integrated terminal
- Open files in tabs for you to review

---

## What you can build

- Refactors that span multiple files (with full visibility into each change)
- New features end-to-end: scaffold, implement, test, commit
- Bug fixes: paste error, then Cline traces and fixes
- Code reviews and refactors with audit trail (every step in the side panel)
- Documentation generation across a codebase
- Migrations: framework version bumps, dependency updates
- Project bootstrapping (clone-style "build me a starter X" workflows)

---

## Line of Ten verdict

Our pick for visible, supervised coding agent work - especially for demos. The visual nature (watching file opens, watching diffs, watching commands) makes Cline far more impressive than [[Aider]] in a demo context.

A practical split: [[Pi]] or [[opencode]] for terminal-comfortable repo-wide changes, an in-editor assistant (see [[10 AI Coding Assistants/_ Overview|AI Coding Assistants]]) for completions, and Cline when you want to *watch* an agent work or when a less terminal-comfortable team member wants to take part.

Trade-offs: Cline shines with a strong model. With weaker local models, the agent loop ("read, propose, edit") can fail multiple times before succeeding. For demos, splurge on a current Claude model for the session.

The "auto-approve" toggles are critical. Don't run Cline on a trusted-but-not-fully-trusted task without approving each step - agents sometimes do unexpected things.

---

## Pairs with

- [[Ollama]] - local backend for everyday work
- [[Aider]] - for terminal-first work; Cline is the visual counterpart

---

## Closest alternatives

- **[[Aider]]** - Terminal-first, same idea different interface.
- **[[OpenHands]]** - More autonomous, browser-capable, separate environment.
- **Roo Code** - Cline fork with extra modes. Shut down on 2026-05-15 and the repo is archived; its README points to the community fork Zoo Code. [Homepage](https://github.com/Zoo-Code-Org/Zoo-Code)
- **Claude Code (cloud)** - Anthropic's terminal-first agent. Closed source.
- **Cursor Composer** - Closed source, agent features in Cursor editor.

---

## Gotchas

- **Permission prompts can be exhausting.** Use auto-approve toggles for trusted action types (reading, file edits) and keep approval mandatory for risky actions (terminal commands).
- **Cline reads a lot of files.** Watch your model's token usage if you're paying API fees.
- **Local models struggle on complex tasks.** Cline's loop-of-actions exposes model weakness fast. Use 32B+ coder models locally, or cloud models for demos.
- **The "ask for input" UX** breaks demos if Cline asks for clarification mid-task. Pre-think your prompt before showing.
- **`.clinerules`** file in repo lets you set instructions. Useful for team adoption; sometimes surprising.
- **Cline forks (Roo Code, etc.) diverge over time.** Stay on Cline proper unless you specifically need a fork's feature.

---

## Resources

- **Homepage:** https://cline.bot
- **Repo:** https://github.com/cline/cline
- **Docs:** https://docs.cline.bot/cline-overview
- **Discord:** check the homepage for current invite
