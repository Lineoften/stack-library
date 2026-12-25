---
id: ATL070
type: Tool
title: "GPT-Researcher"
description: "An autonomous deep-research agent. Give it a question, it generates research sub-questions, gathers information from many sources, and writes a detailed cited report."
resource: https://github.com/assafelovic/gpt-researcher
name: GPT-Researcher
homepage: https://github.com/assafelovic/gpt-researcher
repo: https://github.com/assafelovic/gpt-researcher
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: 4GB+ for the agent; model-dependent
difficulty: 2
interface: Web UI + Python library + CLI
status: on-radar
first-added: 2026-05-20
last-reviewed: 2026-11-10
tags: [deep-research, agent, reports, citations]
---

# GPT-Researcher

> **What it is.** An autonomous deep-research agent. Give it a question, it generates research sub-questions, gathers information from many sources, and writes a detailed cited report.

> **Why it exists.** GPT-Researcher is the established, focused answer to deep research. Where [[DeerFlow]] is a broad framework that also codes and creates, GPT-Researcher does one thing: research, thoroughly, with citations. It uses a planner agent to break the question down and execution agents to gather and synthesize. The output is a structured report, often 2,000-plus words, exportable to PDF or Word. It has been around long enough to be battle-tested.

---

## What it does for a business

**Use it for.** Sourced research reports of 2,000 words or more, such as competitor comparisons and market or topic briefings.

**What it saves.** Free (Apache 2.0). It could replace some manual desk research and a cloud research subscription.

**Your files.** Its default search sends queries to Tavily, a cloud service, and a hosted model sees your question. Switch both to local options to keep everything private.

---

## Stop here if...

- You need a quick answer, not a long report. Use an answer engine.
- You need the agent to also write code or build things. Use [[DeerFlow]]. (DeerFlow: not tested by Line of Ten yet)
- You need a polished desktop app. GPT-Researcher is a developer-oriented tool with a web UI, not a consumer product.

---

## Try it in 60 seconds

```bash
pip install gpt-researcher
```

Then set an LLM key (or point it at a local model) and a search provider, and call it from Python or run the web UI. See the full install for the local-model path.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# create a venv
python3 -m venv gptr-env
source gptr-env/bin/activate

# install
pip install gpt-researcher

# or clone for the full web UI:
git clone https://github.com/assafelovic/gpt-researcher
cd gpt-researcher
pip install -r requirements.txt
python -m uvicorn main:app --reload   # then open http://localhost:8000
```

The README asks for Python 3.12 or later (checked 2026-11-10; latest release v3.8.0, 2026-11-09).

### Windows

```powershell
python -m venv gptr-env
gptr-env\Scripts\activate
pip install gpt-researcher
```

### Linux

```bash
python3 -m venv gptr-env
source gptr-env/bin/activate
pip install gpt-researcher
```

### Docker (any platform)

```bash
git clone https://github.com/assafelovic/gpt-researcher
cd gpt-researcher
docker compose up --build   # React app on http://localhost:3000, server on :8000
```

### Pointing it at local models

GPT-Researcher works with any OpenAI-compatible API. To run against your local [[01 Local LLM Runtimes/Ollama|Ollama]], set the model config to your Ollama endpoint (`http://localhost:11434/v1`). Note: the default web search uses Tavily (a cloud search API). For a fully-local setup you also need a local search option, which is more involved. If fully-local is the priority, [[Local Deep Research]] is the cleaner pick.

---

## First commands that prove it works

Minimal Python usage:

```python
from gpt_researcher import GPTResearcher
import asyncio

async def run():
    researcher = GPTResearcher(
        query="What are the leading open source local video generation models in 2026?",
        report_type="research_report",
    )
    await researcher.conduct_research()
    report = await researcher.write_report()
    print(report)

asyncio.run(run())
```

Or run the web UI (after the git-clone install) and submit a query through the browser.

---

## What you can build

- Detailed, cited research reports (2,000-plus words) on technical or market topics
- Comparative analyses (vendor X vs Y vs Z)
- Background research dossiers for documentary scripts and articles
- A research API for your own internal tools (GPT-Researcher is importable as a Python library)
- Literature-style reviews that pull from many sources at once

---

## Line of Ten verdict

Not tested by Line of Ten yet. From its own sources, GPT-Researcher is the most proven tool in this category and the easiest to embed (it is a Python library, not just an app). A strong use is research dossiers for articles and documentary scripts.

What to watch: the default search is Tavily, a cloud API. GPT-Researcher can be configured otherwise, but if "nothing leaves the computer" is the requirement, [[Local Deep Research]] is built for that and GPT-Researcher needs more wiring. Where a cloud search query is acceptable (the query goes out, the documents and synthesis can stay local), it looks like a strong choice. Compare its reports with [[DeerFlow]]'s before you choose.

---

## Pairs with

- [[01 Local LLM Runtimes/Ollama|Ollama]] - local model backend
- [[12 Document & OCR/Marker|Marker]] - GPT-Researcher can also research over local documents; Marker prepares clean PDFs

---

## Closest alternatives

- **[[DeerFlow]]** - broader framework, also codes and creates.
- **[[Local Deep Research]]** - built for fully-local operation, cleaner if no cloud search is allowed.
- **STORM** - writes long articles rather than analyst reports. [Repo](https://github.com/stanford-oval/storm)
- **OpenAI / Gemini Deep Research** - closed cloud leaders, higher quality on hard questions.

---

## Gotchas

- **Default search is Tavily (cloud).** Free tier exists but needs a key. Swap it for a local option if full privacy is required.
- **Report quality scales with the model.** Weak models produce shallow reports.
- **Long reports cost tokens.** With cloud models, a single deep report can be a real API spend. Local models remove that cost.
- **Async API.** The Python interface is async; wrap calls in `asyncio` as shown above.
- **Research depth is configurable.** Deeper research means more searches, more time, more tokens. Tune `report_type` and depth settings to the task.

---

## Resources

- **Repo:** https://github.com/assafelovic/gpt-researcher
- **Docs:** see the `docs/` folder in the repo
- **PyPI:** https://pypi.org/project/gpt-researcher/
