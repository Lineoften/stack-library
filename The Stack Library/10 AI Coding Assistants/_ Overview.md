---
id: ATL033
type: Category Overview
title: "AI Coding Assistants - Overview"
description: "In-editor AI: completions, inline chat, \"explain this function.\" The category Microsoft made famous with GitHub Copilot."
category: AI Coding Assistants
tier: Frequent
last-reviewed: 2026-12-24
tags: [overview, coding, assistant, editor]
---

# 10 AI Coding Assistants - overview

In-editor AI: completions, inline chat, "explain this function." The category Microsoft made famous with GitHub Copilot.

This is different from [[11 Coding Agents/_ Overview|Coding Agents]] (#11). Assistants help you while *you* drive. Agents drive while you supervise.

---

## The problem this category solves

You're writing code. You want help - autocompletion smarter than IntelliSense, a chat panel that knows your codebase, refactoring suggestions, inline explanations. You don't want to leave your editor.

GitHub Copilot is the household name. It's also cloud-only and paid. Open alternatives let you get the same workflow with a local LLM, no subscription, no code leaving your computer.

---

## The field in 2026

**Continue.dev, the open Copilot this category was built around, is now read-only.** Its own README says it is no longer maintained, after a final 2.0.0 release in June 2026, so its card has been removed. The field is thinner than it was.

**[[Tabby]], the self-hosted option, is now archived.** TabbyML archived its repository on 9 December 2026 (per https://api.github.com/repos/TabbyML/tabby, checked 2026-12-24). It is read-only, gets no fixes and is no longer a pick. Its card is kept for reference.

**Twinny** is a VS Code-native open Copilot - light and simple. Still active (v4.0.20, 2026-09-22) and now also describes itself as a coding agent.

**llama-vscode** rounds out the open field. Sourcegraph's Cody is now closed source: its public snapshot repo (`sourcegraph/cody-public-snapshot`) is archived.

**Quality-wise:** with a strong local model (Qwen 2.5 Coder 32B or larger) on capable hardware, the experience is genuinely competitive with Copilot. With smaller models, completions are noticeably worse than Copilot but still useful for many languages.

**For teaching:** this is the category to show developers. The install is in their editor, the model is local, the workflow is familiar. Easy "aha."

---

## Start here

**This category currently has no tested pick.** With Continue.dev read-only and Tabby archived, most local AI help for code now comes from coding agents, and some, such as Kilo Code, also offer inline completion. Start with [[11 Coding Agents/_ Overview|11 Coding Agents]].

- **Want AI help with code in VS Code, with a local model?** See [[Cline]] in Coding Agents, or [[Kilo Code]], which adds inline autocomplete (Kilo Code: not tested by Line of Ten yet)
- **Want only Copilot-style completion in VS Code?** Try Twinny (homepage below; not tested by Line of Ten yet)
- **In JetBrains IDEs?** Use [[Kilo Code]] (it has a JetBrains plugin; not tested by Line of Ten yet)
- **Setting up a shared server for a team?** There is no maintained open pick here now. Do not start new work on [[Tabby]].

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Tabby]] | 3 | Self-hosted; VS Code, JetBrains, Vim | Apache 2.0 (except `ee/` folder, paid licence) | No (archived 2026-12-09) | Was the self-hosted team option. Read-only now; card kept for reference. |
| **Continue.dev** | 2 | VS Code, JetBrains | Apache 2.0 | No (read-only since June 2026; card removed) | Was the open Copilot. [Homepage](https://github.com/continuedev/continue) |
| **Twinny** | 1 | VS Code | MIT | On-radar | Lightest install. [Homepage](https://github.com/twinnydotdev/twinny) |
| **llama-vscode** | 2 | VS Code | MIT | No (less polished) | Bare-bones llama.cpp connection. [Homepage](https://github.com/ggml-org/llama.vscode) |
| **Cody** | 2 | VS Code, JetBrains | Proprietary now (old public snapshot Apache 2.0, archived) | No (closed, cloud) | Sourcegraph's tool. [Homepage](https://sourcegraph.com/docs/cody) |
| **GitHub Copilot** | 1 | VS Code, JetBrains, more | Proprietary | Excluded (closed, cloud) | The original, paid, cloud. |
| **Cursor** | 1 | Cursor (VS Code fork) | Proprietary | Excluded | Excellent but closed. [Homepage](https://cursor.com) |

---

## Field watch - emerging

- **Aider with VS Code integration** - Aider is primarily a [[11 Coding Agents/Aider|coding agent]] but has growing editor integration
- **Roo Code** - shut down on 2026-05-15 per its own README; the community fork is Zoo Code (https://github.com/Zoo-Code-Org/Zoo-Code)
- **Kilo Code** - VS Code and JetBrains agent with inline autocomplete, MIT (https://github.com/Kilo-Org/kilocode); see [[Kilo Code]]
- **gptme** in editor mode - terminal-first but evolving

---

## Last reviewed

2026-12-24 (Tabby archived; Start here rewritten).
