---
id: ATL041
type: Tool
title: "OpenHands"
description: "An autonomous AI software engineer. Runs in a sandboxed Docker environment, can write code, run terminals, use a browser, and complete multi-step tasks end-to-end."
resource: https://www.openhands.dev
name: OpenHands
homepage: https://www.openhands.dev
repo: https://github.com/OpenHands/OpenHands
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: 8GB minimum for Docker + agent overhead (plus LLM)
difficulty: 4
interface: Web (Agent Canvas, via Docker or npm)
status: tested
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [agent, coding, autonomous, docker, demo-wow, sandbox]
---

# OpenHands

> **What it is.** An autonomous AI software engineer. Runs in a sandboxed Docker environment, can write code, run terminals, use a browser, and complete multi-step tasks end-to-end.

> **Why it exists.** Formerly OpenDevin (the open answer to Cognition's Devin), OpenHands is the most autonomous coding agent in open source. While [[Aider]] and [[Cline]] are collaborative - "propose, then approve" - OpenHands runs in a sandbox and can complete entire tasks with minimal supervision. For demos where the wow factor of "watch the AI build a working app" matters most, this is the tool. It's also the heaviest setup of any coding agent.

---

## What it does for a business

**Use it for.** An agent that builds a small working prototype, or fixes bugs in an unfamiliar codebase, from one prompt, working inside a sealed Docker container.

**What it saves.** Free (MIT). A prototype in minutes from a description can replace a first day of setup. The model you choose is the real cost.

**Your files.** It works inside a container, so it only sees what you give it. With a local model nothing leaves your computer. With a cloud model, the code it works on goes to that provider.

---

## Stop here if…

- You haven't installed Docker and aren't willing to - OpenHands requires it
- You want lightweight in-editor assistance - use [[Cline]]
- You want simple terminal pair programming - use [[Aider]] (Aider: not tested by Line of Ten yet)
- You're on a constrained machine - OpenHands runs a full sandbox container

---

## Try it in 60 seconds

> **Note (checked 2026-11-10).** The `docker.all-hands.dev/...:0.55` commands this card used to show belong to the old local GUI, which the OpenHands docs now list as deprecated (the `docker.all-hands.dev` registry host no longer resolves). The maintained local install is **Agent Canvas** (latest v1.38.0, 2026-11-10). Commands below are from the repo README: https://github.com/OpenHands/OpenHands

```bash
export PROJECTS_PATH="$HOME/projects"   # folder holding your projects
mkdir -p "$PROJECTS_PATH"
docker run -it --rm \
  -p 127.0.0.1:8000:8000 \
  -e AGENT_CANVAS_ALLOW_LAN_SESSION_KEY=true \
  -v openhands-state:/home/openhands/.openhands \
  -v "${PROJECTS_PATH}:/projects" \
  ghcr.io/openhands/agent-canvas:1.38.0
```

Open http://localhost:8000/canvas. Configure your LLM (Claude, GPT, or local). Give it a task.

(Note: check the OpenHands README for the current version tag - they update frequently.)

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# Option A: Docker sandbox (requires Docker Desktop)
# https://docker.com/products/docker-desktop
# run the docker command from "Try it in 60 seconds" above

# Option B: no sandbox (needs Node.js 24+ and uv; the agent gets full access to your filesystem)
npm install -g @openhands/agent-canvas
agent-canvas
```

### Windows

Follow the PowerShell quickstart in the repo: https://github.com/OpenHands/OpenHands/blob/main/README.windows.md

Requires Docker Desktop with WSL2 backend for the sandboxed route.

### Linux

```bash
# same docker command as above, or the npm route
npm install -g @openhands/agent-canvas
agent-canvas
```

On Linux Docker Engine, uid 10001 inside the container must be able to read and write your `PROJECTS_PATH` (see the README for ownership or ACL options).

---

## First commands that prove it works

After the container starts:

1. Open http://localhost:8000/canvas (Docker) or http://localhost:8000 (npm)
2. **Configure LLM** - pick a provider:
   - **Anthropic** (a current Claude model recommended)
   - **OpenAI** (GPT-5 or similar)
   - **Ollama** (local - point to `http://host.docker.internal:11434` and pick a strong coding model)
3. **Start a new conversation**
4. **Give a task:** *"Build a simple Flask app with a single endpoint that returns the current time. Run it on port 8000."*
5. Watch the agent: it creates files, runs commands, starts the server. The terminal pane and file pane show everything.
6. Visit http://localhost:8000 - see the working app.

---

## What you can build

- A complete small project from a single prompt
- A working prototype of an idea in minutes
- Bug fixes across an unfamiliar codebase
- Research tasks involving code execution (data analysis, scraping, computation)
- Multi-step infrastructure tasks (set up a database, write the schema, build the API)
- The "wow demo" for people who haven't seen autonomous AI before

---

## Line of Ten verdict

The top "wow demo" tool in our entire Stack Library. When you want to *see* what autonomous AI looks like, OpenHands is the answer. Nothing else comes close to "watch the AI build a working app from scratch."

For day-to-day work, [[Cline]] (more supervised) or [[Pi]] / [[opencode]] fit better. OpenHands is the demo tool, the exploration tool, and the "what if" tool - not the daily driver.

The Docker requirement is the major drawback. It rules out a chunk of less-technical users who can't or won't install Docker Desktop. For them, a screen-shared demo from a machine that has it works.

Model choice matters enormously. With a current Claude model, OpenHands is impressive. With weaker models, it gets confused on complex tasks. For demos: cloud Claude. For experiments: local Qwen 2.5 Coder 32B+ if you have the hardware.

The All Hands team is shipping fast; pin a specific version for production use to avoid breaking changes mid-demo.

---

## Pairs with

- [[Ollama]] - for fully local agent operation (with a strong model)
- [[Pi]] or [[opencode]] - for terminal-first daily work
- [[Cline]] - for in-editor agent work

---

## Closest alternatives

- **[[Aider]]** - Terminal, less autonomous, more precise.
- **[[Cline]]** - VS Code, supervised, less autonomous.
- **Devin (cloud)** - Cognition's closed-source original; OpenHands is the open alternative. [Homepage](https://devin.ai)
- **SWE-agent** - Princeton's research project, focused on GitHub issues. [Homepage](https://github.com/SWE-agent/SWE-agent)
- **Codel** - Browser-based agent. [Homepage](https://github.com/semanser/codel)
- **Goose (by Block)** - Open agent runtime with extension architecture. [Homepage](https://block.github.io/goose/)

---

## Gotchas

- **Docker socket mount (`/var/run/docker.sock`)** was a security consideration in the old local GUI command. The current Agent Canvas Docker command does not mount it, but the agent can reach every project under `PROJECTS_PATH`, and the npm route has no sandbox at all. Don't run untrusted prompts.
- **Sandbox container** was a separate image from the main app in the old local GUI; Agent Canvas ships as one image (`ghcr.io/openhands/agent-canvas`).
- **API costs** add up fast with strong cloud models on complex tasks. A single demo can be a few dollars.
- **Long tasks fail silently sometimes.** Watch the agent. If it loops on a problem, intervene.
- **State persistence** - the Docker route keeps settings, secrets and conversations in the named volume `openhands-state` (the old GUI used `~/.openhands-state`). Useful, occasionally surprising.
- **Updates frequent.** OpenHands is in active heavy development. Version pin for stable demos.

---

## Resources

- **Homepage:** https://www.openhands.dev
- **Docs:** https://docs.openhands.dev
- **Repo:** https://github.com/OpenHands/OpenHands
- **Slack:** check the homepage for current invite
- **Quickstart:** https://docs.openhands.dev/openhands/usage/agent-canvas/setup
