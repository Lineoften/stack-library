---
id: ATL034
type: Tool
title: "Aider"
description: "A terminal-based AI pair programmer that edits your code, runs commands, and commits changes - all from a chat prompt."
resource: https://aider.chat
name: Aider
homepage: https://aider.chat
repo: https://github.com/Aider-AI/aider
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: minimal for Aider itself
difficulty: 2
interface: CLI
status: on-radar
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [agent, coding, terminal, git-aware, model-agnostic]
---

# Aider

> **What it is.** A terminal-based AI pair programmer that edits your code, runs commands, and commits changes - all from a chat prompt.

> **Why it exists.** Aider is the mature, terminal-first answer to "I want an AI to actually edit my code, not just suggest changes." Open it in a git repository, tell it what you want, and it reads files, makes edits, runs tests, and commits with descriptive messages. Model-agnostic - works with [[Ollama]], OpenAI, Anthropic, DeepSeek, anything. The most production-ready coding agent in open source.

---

## What it does for a business

**Use it for.** Fixing bugs, adding features and refactoring across several files from a chat prompt, with every change saved in version control so it can be reviewed or undone.

**What it saves.** Free (Apache 2.0), so you pay only for the model you choose, and nothing if it is local.

**Your files.** With a local model, code stays on your computer. If you set a cloud key, the code it edits is sent to that provider.

---

## Stop here if…

- You're not comfortable in a terminal - use [[Cline]] instead (VS Code-integrated)
- You haven't worked with git before - Aider expects a git repo
- You want fully autonomous agent behavior - Aider is collaborative ("propose, then approve") by default

---

## Try it in 60 seconds

> **Checked 2026-11-10.** The docs now recommend `python -m pip install aider-install` then `aider-install` (it sets up its own Python 3.12 environment); plain `pip install aider-chat` is still documented as an alternative. Latest release on PyPI is 0.86.2 (2026-02-12) and the last commit to `main` was 2026-05-22, so development has slowed. Sources: https://aider.chat/docs/install.html, https://pypi.org/project/aider-chat/

```bash
pip install aider-chat
cd path/to/your/git/repo
aider
```

Aider opens a chat prompt. Tell it what to do. It reads files, proposes changes, asks for approval, and commits.

For local LLMs:
```bash
aider --model ollama_chat/qwen2.5-coder:32b
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# install via pip (recommended in a venv)
python3 -m venv aider-env
source aider-env/bin/activate
pip install aider-chat

# alternative: install via pipx for global access
brew install pipx
pipx install aider-chat
```

Then in any git repo:
```bash
aider
```

### Windows

```powershell
python -m venv aider-env
aider-env\Scripts\activate
pip install aider-chat

# or globally via pipx
winget install pipx
pipx install aider-chat
```

### Linux

```bash
python3 -m venv aider-env
source aider-env/bin/activate
pip install aider-chat
```

Configure environment variables for cloud models (or use local via [[Ollama]]):

```bash
# for cloud models
export OPENAI_API_KEY=sk-...
export ANTHROPIC_API_KEY=sk-ant-...

# for local Ollama (no env var needed; just use the right --model flag)
```

---

## First commands that prove it works

```bash
# enter a git repo
cd ~/my-project

# launch aider (uses GPT-4-class default if no model specified)
aider

# specify a local model
aider --model ollama_chat/qwen2.5-coder:32b

# specify Claude (requires ANTHROPIC_API_KEY)
# 'sonnet' is Aider's alias for its current Claude Sonnet model
aider --model sonnet

# specify DeepSeek (good cheap option, requires DEEPSEEK_API_KEY)
aider --model deepseek/deepseek-chat
```

At the Aider prompt:

```
> Add a function to utils.py that takes a list and returns the sum.
```

Aider reads the file, proposes a change, asks for confirmation, applies it, and commits to git.

Other prompts:
- `/add path/to/file.py` - explicitly add a file to the context
- `/drop path/to/file.py` - remove a file from context
- `/architect` - switch to architect mode (plans without editing)
- `/code` - switch back to code mode (executes the plan)
- `/run pytest` - run a shell command
- `/git status` - git operations
- `/help` - full command list

---

## What you can build

- Refactor a function across multiple files
- Add a new feature: route, endpoint, component, test suite
- Fix a bug: paste the error, Aider finds and fixes the cause
- Convert code between languages or frameworks
- Generate tests for existing code
- Document an undocumented module
- Migrate dependencies (update for new version of a library)
- Build small projects from scratch in a few prompts

---

## Line of Ten verdict

Not tested by Line of Ten yet. By its own docs it suits refactoring, scripting and building custom tools from the terminal. Being model-agnostic, git-aware and mature makes it a fit between in-editor completion and full autonomy like [[OpenHands]].

The `/architect` + `/code` split is the feature to try: architect mode plans the change; code mode executes it.

For people who prefer a visual, in-editor agent, [[Cline]] is the closer fit. Watch Aider's release pace before relying on it.

Cost note: even with cloud models, Aider's careful approach (sending only relevant files in context) keeps API costs reasonable. For sustained heavy use, point at a strong local model and pay no API fees at all.

---

## Pairs with

- [[Ollama]] - when you want fully local agent work
- [[MLX]] - alternative local backend
- [[OpenHands]] - for more autonomous, less-supervised tasks

---

## Closest alternatives

- **[[Cline]]** - VS Code-integrated, visual. Same idea, different interface.
- **[[OpenHands]]** - More autonomous, browser-capable, heavier setup.
- **Roo Code** - Cline fork with extra modes. [Homepage](https://github.com/RooCodeInc/Roo-Code)
- **gptme** - Minimalist terminal agent. [Homepage](https://github.com/gptme/gptme)
- **SWE-agent** - GitHub-issue-to-PR specialist. [Homepage](https://github.com/SWE-agent/SWE-agent)
- **Claude Code (cloud)** - Anthropic's terminal agent, closed source.

---

## Gotchas

- **Aider expects a git repo.** It will offer to init one if you're not in one, but the experience is designed around git.
- **Model choice matters a lot.** Weak models produce bad edits. Use Qwen 2.5 Coder 32B+ locally, or a current Claude model for cloud.
- **Context window can fill fast.** Aider sends only files it thinks are relevant, but large codebases hit limits. Use `/drop` to manage context.
- **Commits happen automatically by default.** Useful for review (`git log`), occasionally surprising. Disable with `--no-auto-commits` if needed.
- **Watch the diff before confirming.** Aider proposes; you accept. Don't blindly approve large changes.
- **API costs add up** if using cloud models for extensive work. Switch to local models for batch refactors or maintenance.

---

## Resources

- **Homepage:** https://aider.chat
- **Docs:** https://aider.chat/docs/
- **Repo:** https://github.com/Aider-AI/aider
- **Discord:** https://discord.gg/Y7X7bhMQFV (the invite the README links; the old one has expired)
- **LLM leaderboard (which models work best with Aider):** https://aider.chat/docs/leaderboards/
