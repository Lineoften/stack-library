---
id: ATL069
type: Tool
title: "DeerFlow"
description: "ByteDance's open source long-horizon \"SuperAgent\" framework. It researches, codes, and creates: give it a complex multi-step goal and it plans, searches, executes, and produces a result."
resource: https://github.com/bytedance/deer-flow
name: DeerFlow
homepage: https://github.com/bytedance/deer-flow
repo: https://github.com/bytedance/deer-flow
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: 8GB+ for the framework; model-dependent
difficulty: 3
interface: Web UI + CLI (Docker or local dev)
status: on-radar
first-added: 2026-05-20
last-reviewed: 2026-11-10
tags: [deep-research, agent, framework, bytedance, mcp]
---

# DeerFlow

> **What it is.** ByteDance's open source long-horizon "SuperAgent" framework. It researches, codes, and creates: give it a complex multi-step goal and it plans, searches, executes, and produces a result.

> **Why it exists.** A single LLM call answers a question. It does not run a research project. DeerFlow is built for long-horizon work: tasks with many steps, sub-goals, and tool use that would otherwise need a human to drive. It started as a deep-research framework and v2.0 (a full rewrite, February 2026) broadened it into a general agent framework with sub-agents, sandboxed execution, persistent memory, and a skill system. Model-agnostic and local-first by default.

---

## What it does for a business

**Use it for.** Longer research jobs that search, read, write and produce a sourced report or a draft.

**What it saves.** Free (MIT). Replaces a cloud research subscription. A cloud model on a long job costs per step, so check usage.

**Your files.** What leaves depends on the model and search tools you connect. A local model keeps the thinking on your computer, but web searches still go out.

---

## Stop here if...

- You want a quick one-shot answer, not a multi-step research project. Use an answer engine instead.
- You are not comfortable with Docker or a Node plus Python toolchain.
- You only ever need to chat with documents you already have. That is RAG, see [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]].

---

## Try it in 60 seconds

There is no 60-second path. DeerFlow is a framework with a real setup. Budget 15 to 30 minutes. The fastest route is Docker (below).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

DeerFlow needs Node.js 22+ and Python 3.12+. Docker is the recommended path on every platform.

### macOS

```bash
git clone https://github.com/bytedance/deer-flow
cd deer-flow
make setup        # interactive wizard: writes config.yaml and .env
# Docker (recommended):
make docker-init  # pull the sandbox image (once, or when it updates)
make docker-start # start services
# or local dev:
make check        # verifies Node.js 22+, pnpm, uv, nginx
make install
make dev
```

Then open http://localhost:2026 (per the README, checked 2026-11-10; latest release v2.2.0, 2026-11-04).

For a fully-local setup, point DeerFlow's model config at your Ollama instance (any OpenAI-compatible endpoint works) at `http://localhost:11434/v1`.

### Windows

Use Git Bash for the `make` commands.

```bash
git clone https://github.com/bytedance/deer-flow
cd deer-flow
make setup
make docker-init
make docker-start
```

Requires Node.js 22+, Python 3.12+, and Docker Desktop with the WSL2 backend.

### Linux

```bash
git clone https://github.com/bytedance/deer-flow
cd deer-flow
make setup
make docker-init
make docker-start   # or: make install && make dev
```

---

## First commands that prove it works

After `make docker-start` (or `make dev`), DeerFlow serves a web UI at http://localhost:2026. Open it in your browser, give it a research goal, and watch it plan and execute.

A good first task:

```
Research the current state of open source local video generation models.
Compare the top three on quality, speed, and hardware requirements.
Produce a short sourced report.
```

DeerFlow decomposes this into sub-tasks, searches, reads, and writes up findings.

---

## What you can build

- Sourced research reports on technical or market topics
- Multi-step "research then produce" workflows (research a topic, then draft a report or slides)
- Long-horizon agent tasks that need sub-agents and persistent memory
- Background research for documentary scripts and articles
- Internal research assistants that run on your own hardware

---

## Line of Ten verdict

Not tested by Line of Ten yet. From its own sources it is promising: MIT, model-agnostic, local-first, and broad enough to cover research, report generation and slide drafting in one tool. Compare it with [[GPT-Researcher]] (more focused) and [[Local Deep Research]] (fully local) before you choose.

What to watch: it is a ByteDance project and the v2.0 rewrite is recent. Pin a version for any workflow that matters, and check for changes every few months.

---

## Pairs with

- [[01 Local LLM Runtimes/Ollama|Ollama]] - local model backend (OpenAI-compatible endpoint)
- [[18 Deep Research/Local Deep Research|Local Deep Research]] - the more local-pure alternative

---

## Closest alternatives

- **[[GPT-Researcher]]** - more focused purely on deep research, less of a general framework.
- **[[Local Deep Research]]** - built specifically for fully-local operation.
- **STORM** - Stanford's tool, writes long articles rather than analyst reports. [Repo](https://github.com/stanford-oval/storm)
- **OpenAI / Gemini Deep Research** - the closed cloud leaders.

---

## Gotchas

- **Two runtimes.** Node.js 22+ and Python 3.12+ both required. Version mismatches are the most common setup failure.
- **`make setup` does a lot.** Read what it prompts for before answering.
- **v2.0 is recent.** Documentation and behaviour may shift. Pin a version for stable use.
- **Quality depends on the model.** With a weak local model, the research loop produces weak reports. Use a strong model for real work.
- **Sandboxed execution** means DeerFlow can run code. Understand what that implies before pointing it at sensitive environments.

---

## Resources

- **Repo:** https://github.com/bytedance/deer-flow
- **Issues and docs:** https://github.com/bytedance/deer-flow (see the repo README and docs folder)
