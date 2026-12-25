---
id: ATL043
type: Category Overview
title: "Coding Agents - Overview"
description: "Autonomous AI that takes a goal - \"build me X,\" \"fix bug Y,\" \"refactor Z\" - and drives a multi-step process: reading files, planning, editing, running commands, iterating."
category: Coding Agents
tier: Frequent
last-reviewed: 2026-12-24
tags: [overview, coding, agent, autonomous]
---

# 11 Coding Agents - overview

Autonomous AI that takes a goal - "build me X," "fix bug Y," "refactor Z" - and drives a multi-step process: reading files, planning, editing, running commands, iterating. The AI is the driver; you supervise.

Different from [[10 AI Coding Assistants/_ Overview|AI Coding Assistants]] (#10). Assistants help while you drive. Agents drive while you supervise.

**For demos, this is the highest-wow-factor category in the Stack Library.** Watching an agent build a working app in 5 minutes is the closest thing to magic in local AI.

---

## The problem this category solves

You want the LLM to *do* something, not just suggest it. Build a feature. Fix a bug across files. Refactor a module. Implement a spec. Set up a new project. The kind of work where you'd give a junior developer a ticket - and now you can give it to an agent.

The catch: agents need supervision. They get confused. They hallucinate. They run commands that don't do what they said. You stay in the loop - but the loop is much faster than coding it yourself.

---

## The field in 2026

**Three axes that matter:** *terminal vs editor-integrated*, *supervised vs autonomous*, and (new in 2026) *extensibility / embeddability*.

**Aider** is the terminal-first leader. Mature, model-agnostic, "/architect" mode for planning + "/code" mode for execution. Git-aware (commits its own changes). Worth a look for serious terminal work; not tested by Line of Ten yet.

**Cline** is the VS Code-integrated leader. Watching the agent work in your editor - opening files, making edits, running terminal commands - is the most demo-worthy version of this category. Line of Ten's pick for demos.

**Roo Code** was a Cline fork with extra modes (architect, ask, debug). Its README (checked 2026-11-10) says the extension was shut down on 2026-05-15 and the repo is archived; the community fork is Zoo Code (https://github.com/Zoo-Code-Org/Zoo-Code).

**OpenHands** (formerly OpenDevin) is the most autonomous option. Runs in a sandboxed environment (Docker), can use a browser, can complete more complex multi-step tasks. The "wow demo" tool. Heavier setup. As of 2026-11-10 the local product is **Agent Canvas** (npm or Docker), which can also drive Claude Code, Codex, Gemini CLI, Pi and opencode; the old local GUI is deprecated.

**[[opencode]]** is the desktop-app pick. Download from opencode.ai/download, double-click, type. It is the only entry in this category that ships a real native application - no terminal required, no VS Code required, no Docker required. Same MIT-licensed agent under the hood, with first-class LSP integration, 200+ LLM providers via Models.dev (per the homepage, 2026-11-10), and GitHub Copilot / ChatGPT Pro account passthrough. Also has CLI and IDE-extension modes for people who want them, but the desktop app is the headline. ~236K GitHub stars (2026-12-24; repo `anomalyco/opencode`, latest release v2.6.7 on 2026-12-22). **Line of Ten's pick for "I want a coding agent in a regular app window."**

**Pi** is the *other* new dimension - a minimal terminal agent built for **extensibility and embedding**. Mid-session model switching across 15+ providers, tree-structured session history with branching, TypeScript extensions, and SDK/RPC modes that let you embed the agent in other apps. Opens up workflows the older agents don't cleanly support: parallel exploration of solution paths, project-specific agent personalities, agent-as-backbone for internal tools.

**[[Goose]]** is the general agent from the Agentic AI Foundation at the Linux Foundation (repo `aaif-goose/goose`, Apache 2.0). Desktop app and CLI, LM Studio and Ollama support, MCP extensions. It asks before sharing usage data, with Yes pre-selected; answer No and it stays quiet.

**[[ZeroClaw]]** is a personal agent in one Rust binary (MIT or Apache 2.0). In testing it made no outside connections at all, and it asks before writing files.

**[[DeepSeek Harness]]** is DeepSeek's plugin-based agent with a web interface (MIT), still a developer preview. It works with a local model, but its session uploads can send the whole session log to DeepSeek; set `DSH_TELEMETRY_DISABLED=1` before every launch.

**SWE-agent** (Princeton) is the GitHub-issue-to-PR specialist. Less general, more focused.

**gptme** is the minimalist terminal agent - scriptable, fewer features, easy to extend.

**Quality-wise:** with a strong model (a current Claude or GPT model, or a local Qwen Coder 32B+), all of these work. With smaller local models, quality drops sharply. Agents are the category where model size matters most.

---

## Start here

- **First time, terminal-comfortable?** Use [[Pi]]
- **First time, want to watch it work?** Use [[Cline]]
- **Maximum autonomy, willing to set up Docker?** Use [[OpenHands]]
- **Want a coding agent in a real desktop app, no terminal, no VS Code, no Docker?** Use [[opencode]]
- **Want maximum customization, mid-session model switching, or embedding in your own tools?** Use [[Pi]]
- **Have a specific GitHub issue to solve?** Use SWE-agent (homepage below)
- **Want minimal, scriptable?** Use gptme (homepage below)
- **Want one agent for code and general tasks, in a desktop app or terminal?** Use [[Goose]] (answer No to usage data)
- **Want an agent that sends nothing outside, across chat apps and the terminal?** Use [[ZeroClaw]]

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Aider]] | 2 | All (Python) | Apache 2.0 | On-radar | Terminal, mature, model-agnostic. |
| [[Cline]] | 2 | VS Code | Apache 2.0 | **Yes - in-production** | VS Code-integrated. Most demo-worthy. |
| [[OpenHands]] | 4 | All (Docker) | MIT | **Yes - tested** | Most autonomous. "Wow demo" tool. |
| [[opencode]] | 1 | All - native desktop app + CLI + IDE | MIT | **Yes - in-production** | The desktop-app slot. Download from opencode.ai/download, double-click, type. Also CLI/IDE if you want them. ~236K stars, v2.6.7 (2026-12-22), LSP integration. Works well with a local model served by [[LM Studio]] or [[Ollama]]. |
| [[Pi]] | 2 | All (Node.js 22.19+) | MIT | **In production** | Terminal tool, extensible, mid-session model switching, embeddable via SDK/RPC. v1.11.0 (2026-12-21). Top FOSS coding agent on the June 2026 HF coding-agent leaderboard. Works well with a local model served by [[LM Studio]] or [[Ollama]]. |
| [[Kilo Code]] | TBD | VS Code, JetBrains, CLI | MIT | On-radar | Open-source coding agent. #1 by OpenRouter token usage in June 2026 (1.88B tokens). Not yet evaluated. |
| [[Hermes Agent]] | 2 | Linux, macOS, WSL2, Windows (TUI, messaging gateway, desktop); iPhone and Android apps | MIT | **In production** | Nous Research's "self-improving" general agent (skills and memory it builds itself). v1.1.0 (2026-12-23); site now hermesagent.com. Works well with a local model served by [[LM Studio]] or [[Ollama]]. #2 by OpenRouter token usage. |
| [[OpenClaw]] | 2 | All (Node.js; desktop and mobile apps) | MIT | On-radar | Personal assistant across chat apps; credits Pi and uses `pi-tui`. |
| [[Claude Code]] | 1 | All (CLI) | **Proprietary** ("All rights reserved") | **In production** | Anthropic's first-party agent. Top of HF coding-agent leaderboard. We tested it and recommend it; it is closed source and paid. |
| [[Codex CLI]] | 2 | All | Apache 2.0 | On-radar | OpenAI's open-source terminal agent; `--oss` runs it on a local model through Ollama or LM Studio. |
| [[Goose]] | 2 | Mac / Win / Linux (desktop app + CLI) | Apache 2.0 | **Yes - tested** | General agent from the Linux Foundation's AAIF. Local models, MCP. Usage data prompt defaults to Yes. v1.64.0 (2026-12-17). |
| [[ZeroClaw]] | 2 | Mac / Win / Linux (one Rust binary) | MIT or Apache 2.0 | **Yes - tested** | Personal agent across chat apps. Sent nothing outside in testing. v0.9.1 (2026-12-13). |
| [[DeepSeek Harness]] | 3 | All (Node.js 24+) | MIT | Tested (experiments only) | DeepSeek's plugin agent, developer preview. Switch its session uploads off before use. |
| **Gemini CLI** | 1 | All (Node.js) | Apache 2.0 | No (business plans only since 2026-06-18; card removed) | Google's terminal agent. [Homepage](https://github.com/google-gemini/gemini-cli) |
| **Roo Code** | 2 | VS Code | Apache 2.0 | No (shut down 2026-05-15, archived) | Cline fork; community successor is Zoo Code. [Homepage](https://github.com/RooCodeInc/Roo-Code) |
| **SWE-agent** | 4 | All | MIT | On-radar | Issue-to-PR specialist. [Homepage](https://github.com/SWE-agent/SWE-agent) |
| **gptme** | 2 | All (Python) | MIT | On-radar | Minimalist, scriptable. [Homepage](https://github.com/gptme/gptme) |
| **Codel** | 3 | All (Docker) | AGPL v3 | No | Browser-based agent. No commits since 2024-04-29. [Homepage](https://github.com/semanser/codel) |

---

## Field watch - emerging

- **Devin (cloud)** and **Claude Code (cloud)** are the closed-source quality leaders
- **OpenHands** continues to evolve rapidly - quarterly re-review recommended

---

## Last reviewed

2026-12-24 (Goose, ZeroClaw and DeepSeek Harness added; Tabby links removed). **Re-review quarterly** - this is the fastest-moving category in the Stack Library.
