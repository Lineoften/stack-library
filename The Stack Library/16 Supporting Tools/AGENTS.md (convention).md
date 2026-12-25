---
id: ATL056
type: Tool
title: "AGENTS.md (convention)"
description: "A \"README for AI agents.\" Predictable, project-root markdown file that tells AI coding agents how to work in your project - conventions, build commands, style rules, what NOT to touch."
status: in-production
tier: standard / convention
tags: [convention, documentation, ai-agents, standard, linux-foundation]
discovered: 2026-06-09
last-reviewed: 2026-11-10
---

# AGENTS.md (the convention)


> A "README for AI agents." Predictable, project-root markdown file that tells AI coding agents how to work in your project - conventions, build commands, style rules, what NOT to touch. Stewarded by the Linux Foundation's Agentic AI Foundation.

## What it does for a business

**Use it for.** A plain file in a project that tells AI coding tools your house rules, such as how to write, which folders to leave alone and what never to touch.

**What it saves.** It saves repeating instructions every session and reduces rework from an agent that ignored your standards. It is a convention, free to adopt.

**Your files.** It is a text file in your project and sends nothing anywhere. It is a good place to list the files an agent must not read or change.

---

## What it is

A simple convention: drop a file called `AGENTS.md` at the root of your project, write plain markdown that tells an AI agent the things it needs to know to work usefully. No strict schema, no enforced sections, no plugin to install. Any agent that supports the convention reads the file on entry.

Adoption is broad: **60k+ open-source projects** use it as of mid-2026, and the agent-side support list includes:

- Anthropic Claude Code
- OpenAI Codex
- Google Jules
- Cursor
- Aider
- GitHub Copilot
- VS Code
- 25+ other tools

If you ship a project AI agents are going to touch, you want this file.

## Why it's in the Stack Library

It's not a tool the user installs and runs - it's a convention the user *adopts*. It is in the Stack Library because:

1. **It's foundational** for any project that wants to be AI-agent-friendly (which is increasingly all projects).
2. **It cuts across categories** - every coding agent in [[11 Coding Agents/_ Overview|Coding Agents]] either supports AGENTS.md natively or via a `--instructions-file` flag. Knowing this convention exists lets the reader make any of those agents 10x more useful in their projects.

## Stop here if

- Your project will never be touched by an AI agent. (Unlikely in 2026, but if so, skip.)
- You already have a `CLAUDE.md` or `.cursorrules` or `.aider-instructions` and want to keep it that way. AGENTS.md is the convergence convention; the agent-specific ones still work too.

## Try in 60 seconds

```bash
cd /path/to/your/project
touch AGENTS.md
$EDITOR AGENTS.md
```

Write three sections:
1. **What this project is** - one paragraph.
2. **How to build / test / run** - the exact commands.
3. **Conventions** - code style, naming, what NOT to touch.

Save. Done. Any agents.md-aware AI agent that opens your project will read this.

## What you can build / use it for

- Telling Claude Code / Cursor / Aider where the secrets live (and to never commit them).
- Telling agents the exact lint, test, and build commands so they don't guess.
- Encoding house style (sentence case, no em dashes, banned vocabulary, etc.).
- Pointing agents at the canonical CHANGELOG / PLAN / decision-log files so they understand history.
- Listing files / folders that are off-limits.

## Line of Ten verdict

Adopt it. It costs one text file and pays back the first time an agent follows your build commands instead of guessing. Keep it short and concrete: the folder layout, the exact build and test commands, the house style, and the files and folders that are off-limits. An agent that reads that first makes far fewer wrong-direction edits. Review it when your project changes, because a stale AGENTS.md misleads every agent that reads it.

## Pairs with

- Every coding agent in [[11 Coding Agents/_ Overview|Coding Agents]] - they all read AGENTS.md on entry.
- [[16 Supporting Tools/Git|Git]] - versioned alongside your code; the agent reads the latest committed version.
- [[16 Supporting Tools/VS Code|VS Code]] - Copilot reads it; so does any extension-based agent.
- Project-specific `CLAUDE.md` / `.cursorrules` / `.aider.conf` - all three still work; AGENTS.md is the convergence layer.

## Closest alternatives

- **Agent-specific files**: `CLAUDE.md` (Anthropic), `.cursorrules` (Cursor), `AIDER.md` (Aider). These still work and each agent will pick up its own. The trade-off is each agent only reads its own file by default.
- **CONTRIBUTING.md**: still the right place for human-contributor process docs. AGENTS.md complements rather than replaces.
- **README.md**: stays human-focused. AGENTS.md takes the agent-only details out of the README so the README can stay short.

## Gotchas

- **Free-form is a blessing and a curse.** No schema means you can omit things agents need. Mirror an existing high-quality AGENTS.md (e.g. the agents.md homepage examples) when starting.
- **Nested AGENTS.md files**: for monorepos, each subproject can have its own; closest-to-the-file wins. Easy to forget when refactoring directory structure.
- **The convention is governance-young** (Linux Foundation took stewardship in 2026). Wording / recommendations may evolve. Expect minor refinements rather than breaking changes.

## Resources

- Homepage: https://agents.md
- Steward: Agentic AI Foundation under the Linux Foundation
- Examples: https://agents.md (the homepage itself includes inline examples)

## Why it sits in 16 Supporting Tools

AGENTS.md is project-side infrastructure that makes AI tools work better. It belongs in the same conceptual space as Git, Docker, VS Code, and package managers - foundational tooling/conventions that support every AI workflow without being the AI itself.
