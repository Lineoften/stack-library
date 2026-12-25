---
id: ATL071
type: Tool
title: "Local Deep Research"
description: "A deep-research agent built to run completely offline. Paired with Ollama and SearXNG, nothing leaves your computer: it searches, reads, and writes a cited report entirely on local infrastructure."
resource: https://github.com/LearningCircuit/local-deep-research
name: Local Deep Research
homepage: https://github.com/LearningCircuit/local-deep-research
repo: https://github.com/LearningCircuit/local-deep-research
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (for the local LLM; the agent itself is light)
ram: model-dependent (8GB+ for a small local model)
difficulty: 2
interface: Web UI + REST API + Python client
status: on-radar
first-added: 2026-05-20
last-reviewed: 2026-11-10
tags: [deep-research, agent, fully-local, searxng, ollama, privacy]
---

# Local Deep Research

> **What it is.** A deep-research agent built to run completely offline. Paired with Ollama and SearXNG, nothing leaves your computer: it searches, reads, and writes a cited report entirely on local infrastructure.

> **Why it exists.** Most deep-research tools assume a cloud LLM, a cloud search API, or both. Local Deep Research is the one designed from the start for "nothing ever leaves your computer." It reaches academic sources (arXiv, PubMed, Semantic Scholar) and the web through SearXNG, runs synthesis on a local model via Ollama, and still hits roughly 95 percent accuracy on the SimpleQA benchmark on a single consumer GPU. For privacy-sensitive research, or for anyone who already runs SearXNG, it is the natural pick.

---

## What it does for a business

**Use it for.** Research reports where no question or document leaves your computer, including over your own private documents.

**What it saves.** Free (MIT). Replaces a cloud research subscription.

**Your files.** Designed to run fully offline with a local model and a self-hosted search, so nothing leaves your computer. That is its reason to exist.

---

## Stop here if...

- You have no local LLM set up. Install [[01 Local LLM Runtimes/Ollama|Ollama]] first.
- You want a broad agent that also writes code. Use [[DeerFlow]]. (DeerFlow: not tested by Line of Ten yet)
- You are fine with cloud search and want the most proven tool. Use [[GPT-Researcher]]. (GPT-Researcher: not tested by Line of Ten yet)

---

## Try it in 60 seconds

```bash
pip install local-deep-research
```

Then point it at your Ollama instance and a search engine. With a self-hosted SearXNG, the search side is local too. See full install for the wiring.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
python3 -m venv ldr-env
source ldr-env/bin/activate
pip install local-deep-research
```

### Windows

```powershell
python -m venv ldr-env
ldr-env\Scripts\activate
pip install local-deep-research
```

### Linux

```bash
python3 -m venv ldr-env
source ldr-env/bin/activate
pip install local-deep-research
```

### Docker (any platform)

```bash
git clone https://github.com/LearningCircuit/local-deep-research
cd local-deep-research
docker compose up -d
```

A GPU override compose file is available for accelerated local inference.

### Wiring it fully local

The whole point of this tool. Two pieces:
- **LLM:** point it at [[01 Local LLM Runtimes/Ollama|Ollama]] (`http://localhost:11434`)
- **Search:** point it at your local SearXNG instance (for example `http://localhost:8888`)

With both configured, the research loop is entirely on your computer. It can also reach arXiv, PubMed, Semantic Scholar, Wikipedia, and GitHub directly.

---

## First commands that prove it works

After install, start the web UI:

```bash
# the web UI serves on http://localhost:5000
python -m local_deep_research.web.app
```

Open `http://localhost:5000`, submit a research question, and watch it search and synthesize. There is also a REST API and a Python client for embedding it in scripts.

A good first question:

```
Compare the leading open source local LLM runtimes in 2026
on speed, ease of use, and platform support. Cite sources.
```

---

## What you can build

- Fully-private research reports where no query or document leaves your network
- Research over academic literature (arXiv, PubMed, Semantic Scholar) plus the web
- Research over your own private documents (via LangChain retrievers)
- A local research API for your own internal tools
- Documentary and article research that stays entirely on your computer

---

## Line of Ten verdict

Not tested by Line of Ten yet. It is the fully local option of the three: with a local model through [[01 Local LLM Runtimes/Ollama|Ollama]] and a self-hosted SearXNG for search, it becomes a complete, private, zero-cost research engine. No API keys, no cloud, no per-report fee.

What to watch: a fully-local research loop is only as good as the local model driving it. With a strong local model the reports should be solid; with a weak one they are shallow. And it is a community project, younger than [[GPT-Researcher]].

---

## Pairs with

- [[01 Local LLM Runtimes/Ollama|Ollama]] - local model backend (required for the fully-local setup)
- SearXNG - self-hosted search backend
- [[12 Document & OCR/Marker|Marker]] - prepare local PDFs for research over private documents

---

## Closest alternatives

- **[[GPT-Researcher]]** - more proven, but its default search is cloud (Tavily).
- **[[DeerFlow]]** - broader framework, also codes and creates.
- **local-deep-researcher** (LangChain) - similar fully-local idea, LangChain-backed. [Repo](https://github.com/langchain-ai/local-deep-researcher)
- **STORM** - writes long articles. [Repo](https://github.com/stanford-oval/storm)

---

## Gotchas

- **Two endpoints to configure.** LLM (Ollama) and search (SearXNG). Both must be reachable.
- **Local model quality is the ceiling.** A fully-local loop with a small model gives shallow reports. Use a strong local model.
- **A SearXNG on localhost is refused by default since v2.** The README says a private or loopback SearXNG URL needs an opt-in, for example pinning it with `LDR_SEARCH_ENGINE_WEB_SEARXNG_DEFAULT_PARAMS_INSTANCE_URL` or `LDR_SEARCH_ALLOW_PRIVATE_ENGINE_URLS=true` (checked 2026-11-10; latest release v2.0.0, 2026-11-07).
- **SearXNG must allow programmatic access.** A stock SearXNG may need JSON output enabled in its settings.
- **Younger project.** Less battle-tested than GPT-Researcher. Pin a version for important workflows.
- **Academic sources have rate limits.** Heavy use of arXiv or PubMed can hit limits; pace large research runs.

---

## Resources

- **Repo:** https://github.com/LearningCircuit/local-deep-research
- **Docs:** see the repo README and `docs/` folder
- **PyPI:** https://pypi.org/project/local-deep-research/
