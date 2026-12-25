---
id: ATL130
type: Tool
title: "Google ADK"
description: "Google's open-source Agent Development Kit: a code-first Python framework for building agents and agent workflows, tuned for Gemini but able to run local models."
resource: https://adk.dev
name: Google ADK
homepage: https://adk.dev
repo: https://github.com/google/adk-python
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your model backend)
ram: minimal for the framework itself
difficulty: 3
interface: Python library + CLI (adk run) + web dev UI (adk web)
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [agent, framework, python, google, gemini, workflow, evaluation]
---

# Google ADK

> **What it is.** Google's open-source Agent Development Kit: a code-first Python framework for building agents and agent workflows. It is tuned for Gemini but can run local models.

> **Why it exists.** Google wanted one toolkit to build, test and deploy agents in, from one agent with a few tools up to many agents in a graph. ADK 2.0 adds a graph-based workflow runtime, a task API for handing work between agents, tool confirmation, built-in evaluation and a web dev UI. The README calls it "model-agnostic" and "optimized for Gemini" (per https://github.com/google/adk-python, checked 2026-12-24). There are also Java, Kotlin, Go and TypeScript versions.

---

## What it does for a business

**Use it for.** Building your own agent when an off-the-shelf one does not fit: a support triage agent that reads a ticket, looks up the customer and drafts a reply for a person to approve, or a research flow that splits a question across several agents and merges the answers. With a local model, the data stays on your computer.

**What it saves.** Free and open source (Apache 2.0). It saves writing the plumbing for tools, sessions, approvals and evaluation yourself.

**Your files.** ADK itself sent nothing outside in testing. A Gemini or Vertex model sends your prompts to Google by design; a local model does not. See Gotchas for one request from LiteLLM.

---

## Stop here if…

- A model in a loop with a few tools would do. Write the loop yourself, or use [[smolagents]].
- You want a finished agent to use, not one to build. See [[11 Coding Agents/_ Overview|Coding Agents]].
- You are on Python older than 3.11. ADK needs 3.11 or newer (per https://pypi.org/project/google-adk/, checked 2026-12-24).

---

## Try it in 60 seconds

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install google-adk litellm
adk create my_agent
adk web
```

`adk create` asks which model to use and how to sign in, then writes `agent.py`, a `.env` for the key and a `.gitignore` that lists `.env`. `adk web` opens the dev UI. Commands per the README, checked 2026-12-24. The latest release on PyPI is 2.17.1 (checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install python@3.12      # or use uv
python3.12 -m venv .venv && source .venv/bin/activate
pip install google-adk litellm
```

### Windows

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install google-adk litellm
```

The ADK docs note a possible `UnicodeDecodeError` with LiteLLM on Windows and give a fix on the LiteLLM page.

### Linux

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install google-adk litellm
```

For safer dependency pins, the README offers constraints files for Python 3.11 to 3.15.

---

## First commands that prove it works

An agent on a local model through LiteLLM. With [[Ollama]], the ADK docs say to use the `ollama_chat` provider and set `OLLAMA_API_BASE` (per https://adk.dev/agents/models/ollama/, checked 2026-12-24):

```python
# my_agent/agent.py
from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm

def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

root_agent = Agent(
    name="calc_agent",
    model=LiteLlm(model="ollama_chat/gemma4:e4b-it-qat"),
    instruction="Use the add tool for sums.",
    tools=[add],
)
```

```bash
export OLLAMA_API_BASE="http://localhost:11434"
export LITELLM_LOCAL_MODEL_COST_MAP=True
adk run my_agent
```

For [[LM Studio]], use `LiteLlm(model="openai/<model id>", api_base="http://127.0.0.1:1234/v1")`. Success looks like the agent calling `add` and giving the sum.

---

## What you can build

- A workflow of agents as a graph, with routing, loops, retries and human approval steps
- Agents that hand tasks to each other, or to remote agents over the A2A protocol
- Voice and video agents with two-way streaming
- An evaluation set that checks both an agent's final answer and the steps it took

---

## Line of Ten verdict

We tested it and we recommend it for developers who need more than a simple loop. ADK ran a tool-using task on a local model through LiteLLM, and ADK itself sent nothing outside. Its tracing only exports to an exporter you configure, and none is set by default.

It is a larger framework than [[smolagents]]. That pays off when you need workflow graphs, approvals, evaluation or deployment. It is overkill for one agent with two tools.

The one outside request in testing came from LiteLLM, not ADK: on import it downloads its model price list from GitHub. Set `LITELLM_LOCAL_MODEL_COST_MAP=True` and that stops. With a Gemini model, your prompts go to Google, which is the design.

---

## Pairs with

- [[Ollama]] or [[LM Studio]] - local models through LiteLLM
- [[Gemma 4]] - a local model with tool use
- [[Python with uv]] - a clean Python environment
- [[Playwright MCP]] - ADK accepts MCP tools, so an agent can use a browser

---

## Closest alternatives

- **[[smolagents]]** - minimal, code-execution agents; the lighter choice
- **LangGraph** - graph-based agent runtime from LangChain. [Repo](https://github.com/langchain-ai/langgraph)
- **Pydantic AI** - type-safe agent framework. [Repo](https://github.com/pydantic/pydantic-ai)
- **Microsoft Agent Framework** - successor to AutoGen. [Repo](https://github.com/microsoft/agent-framework)

---

## Gotchas

- **Use `ollama_chat`, not `ollama`.** The ADK docs warn that `ollama` can cause endless tool-call loops and ignore earlier context.
- **Set `OLLAMA_API_BASE`.** The docs say LiteLLM uses the environment variable for some calls even when you pass `api_base`.
- **Pick a model with tool calling.** The docs say so for any agent that relies on tools.
- **LiteLLM fetches a price list on import.** `LITELLM_LOCAL_MODEL_COST_MAP=True` keeps it offline (documented by LiteLLM).
- **Two version lines.** GitHub shows both 2.x and 1.x releases. PyPI's `google-adk` installs 2.17.1; check which docs match your version.
- **Fast pace.** The README says releases come roughly every two weeks.

---

## Resources

- **Docs:** https://adk.dev
- **Repo:** https://github.com/google/adk-python
- **PyPI:** https://pypi.org/project/google-adk/
- **Samples:** https://github.com/google/adk-recipes
- **Local models:** https://adk.dev/agents/models/ollama/ and https://adk.dev/agents/models/litellm/
