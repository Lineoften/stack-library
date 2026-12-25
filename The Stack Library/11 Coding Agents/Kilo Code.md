---
id: ATL039
type: Tool
title: "Kilo Code"
description: "Kilo Code is an open-source AI coding agent."
status: on-radar
tier: explore-later
tags: [coding, agent, open-source, vscode]
discovered: 2026-06-09
last-reviewed: 2026-11-10
---

# Kilo Code

**Status: on-radar. Not yet evaluated by Line of Ten.**

> Kilo Code is an open-source AI coding agent.

## What it does for a business

**Use it for.** A coding agent for VS Code, JetBrains and the terminal, with a hosted cloud agent and review service as an option. We have not tested it.

**What it saves.** Open source to run yourself. Its hosted services have their own charges, so decide which side you are on before adopting it.

**Your files.** Run locally with a local model and code stays with you. Use its hosted agent or an account and your code goes to that service and its model provider.

---

## Why it's on the radar

Surfaced as the **#1 app by token usage** on the OpenRouter "Apps using Nex-N2-Pro (free)" leaderboard in June 2026 (1.88B tokens in the month). That makes it the most-used app currently consuming the Nex-N2-Pro free model, which is a real signal of community adoption regardless of marketing.

## What we know

- Open source
- Coding agent (multi-step, autonomous, not just autocomplete)
- Heavy real-world usage per the OpenRouter signal

Checked 2026-11-10 from the repo README (https://github.com/Kilo-Org/kilocode):
- Licence: MIT. Latest release v7.8.27 (2026-11-05).
- Interfaces: VS Code extension, JetBrains plugin, CLI, plus a hosted cloud agent and code-review service at app.kilo.ai.
- CLI install: `npm install -g @kilocode/cli` (or `curl -fsSL https://kilo.ai/cli/install | bash`, or `brew install Kilo-Org/tap/kilo`), then run `kilo`.
- The README's FAQ says the Kilo CLI is a fork of OpenCode ([[opencode]]).
- Built-in agents: Code, Plan, Ask, Debug; also inline autocomplete. Models via a Kilo account (provider pricing, no markup per the README) or your own providers.
- Homepage: https://kilo.ai

## Not yet confirmed

- How well it works with a local model (Ollama, llama.cpp, etc.). The README says you can bring your own providers.
- How it compares to [[Cline]], [[opencode]], or [[Aider]]

## Line of Ten verdict

Not tested by Line of Ten yet. Kilo Code is for developers who want one coding agent across VS Code, JetBrains and the terminal, with Code, Plan, Ask and Debug modes and inline autocomplete. What to watch: its hosted agent and Kilo account send your code to a service, so for private work use your own providers, ideally a local model. Its CLI is a fork of [[opencode]], so compare the two before you pick.
