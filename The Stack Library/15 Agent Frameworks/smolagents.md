---
id: ATL055
type: Tool
title: "smolagents"
description: "HuggingFace's minimalist agent framework. Code-execution-based agents in ~1000 lines of Python."
resource: https://huggingface.co/docs/smolagents
name: smolagents
homepage: https://huggingface.co/docs/smolagents
repo: https://github.com/huggingface/smolagents
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: minimal for the framework itself
difficulty: 2
interface: Python library
status: tested
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [agent, framework, python, minimal, code-execution]
---

# smolagents

> **What it is.** HuggingFace's minimalist agent framework. Code-execution-based agents in ~1000 lines of Python.

> **Why it exists.** Most agent frameworks (LangChain, CrewAI, AutoGen) bury you in abstractions. Tools, memory stores, multi-agent coordinators, runners, schedulers - by the time you've learned the framework, you could have written the agent yourself. smolagents takes the opposite approach: minimal, code-first, no ceremony. Define a function, mark it as a tool, give the agent a goal, watch it write Python code to call your tools. The framework you reach for when you want an agent without a framework headache.

---

## What it does for a business

**Use it for.** A small toolkit for building your own agents: a research assistant that searches and summarises, or a script that loads a spreadsheet and writes the report.

**What it saves.** Free (Apache 2.0). Each step is a model call, so a cloud model gets expensive on long jobs. A local model is slower but free.

**Your files.** With a local model, data stays on your computer. With a hosted one, each step sends data to that provider.

---

## Stop here if…

- You don't write Python - smolagents is a Python library
- You need heavy multi-agent coordination - CrewAI may be a better fit
- You need a graph-based execution model - LangGraph is the tool, but think about whether you really need that
- You're building a one-off prompt-in-a-loop - don't use a framework. Write the loop.

---

## Try it in 60 seconds

```bash
pip install smolagents
```

```python
from smolagents import CodeAgent, InferenceClientModel

agent = CodeAgent(tools=[], model=InferenceClientModel())
result = agent.run("Calculate the 10th Fibonacci number.")
print(result)
```

Watch the agent write and execute Python code to compute the answer.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
python3 -m venv smolagents-env
source smolagents-env/bin/activate
pip install smolagents

# for local model use via Ollama or LiteLLM:
pip install "smolagents[litellm]"
```

### Windows

```powershell
python -m venv smolagents-env
smolagents-env\Scripts\activate
pip install smolagents
pip install "smolagents[litellm]"
```

### Linux

```bash
python3 -m venv smolagents-env
source smolagents-env/bin/activate
pip install smolagents
pip install "smolagents[litellm]"
```

---

## First commands that prove it works

**Hello world (uses HuggingFace's free inference API):**

```python
from smolagents import CodeAgent, InferenceClientModel

agent = CodeAgent(tools=[], model=InferenceClientModel())
agent.run("How many seconds are there in a week?")
```

**Using a local Ollama model via LiteLLM:**

```python
from smolagents import CodeAgent, LiteLLMModel

model = LiteLLMModel(model_id="ollama/qwen2.5-coder:32b", api_base="http://localhost:11434")
agent = CodeAgent(tools=[], model=model)
agent.run("Write a function that returns the nth prime number, then use it to find the 100th prime.")
```

**Defining a custom tool:**

```python
from smolagents import CodeAgent, tool, InferenceClientModel

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city.

    Args:
        city: The city name.
    """
    # in real life, call an API
    return f"It's sunny and 22°C in {city}."

agent = CodeAgent(tools=[get_weather], model=InferenceClientModel())
agent.run("What's the weather in Paris?")
```

The agent writes Python that calls `get_weather('Paris')`, gets the result, and reports back.

---

## What you can build

- A research assistant that searches the web, reads results, summarizes
- A data analyst that loads a CSV, runs analysis, generates a report
- A workflow runner: chain multiple tools to accomplish a multi-step task
- A custom coding agent for a niche domain
- A "smart wrapper" around your existing scripts (let an LLM decide when to call which)
- Quick agent prototypes for experimentation (the iteration speed is excellent)

---

## Line of Ten verdict

The right framework when you need one at all, which is less often than you might think. For most work, a direct LLM call with structured outputs and a simple loop is enough. When that breaks down - multiple tools, branching logic, code-execution-driven workflows - smolagents is the right step up.

Strengths:
- Code-first: agents write Python rather than choosing from menus of tool calls. More flexible.
- Tiny: ~1000 LOC means you can read the source. No black boxes.
- Honest documentation: HuggingFace's docs are clear about when to use this vs. write your own.
- Active development: regular updates, responsive maintainers.

Weaknesses:
- Code execution is powerful and risky. Sandboxing (E2B, Docker) is essential for untrusted prompts.
- The "agent writes code" model means weaker LLMs can produce nonsense more easily than with rigid tool-call schemas.

For everyday coding agent work (refactors, repo edits), use [[Cline]], [[Pi]] or [[opencode]] instead. Those are end-user products, not frameworks. smolagents is for *building* a custom agent that does something specific.

---

## Pairs with

- [[Ollama]] - local model backend (via LiteLLM integration)
- Hugging Face Hub - easy access to many models for experimentation
- E2B - sandbox for safer code execution (recommended for production)

---

## Closest alternatives

- **CrewAI** - Multi-agent coordination focus. Heavy abstractions. [Homepage](https://github.com/crewAIInc/crewAI)
- **AutoGen** - Microsoft's framework. More research-oriented. [Homepage](https://github.com/microsoft/autogen)
- **LangGraph** - Graph-based execution, powerful but complex. [Homepage](https://github.com/langchain-ai/langgraph)
- **Pydantic AI** - Type-safe agent framework. [Homepage](https://github.com/pydantic/pydantic-ai)
- **OpenAI Agents SDK** - OpenAI's official agent SDK. [Homepage](https://github.com/openai/openai-agents-python)
- **No framework** - Often the right answer. A direct LLM call + a Python loop is sufficient for most agent-like workflows.

---

## Gotchas

- **Code execution is dangerous by default.** The agent writes Python that runs on your computer. Use E2B sandboxing or Docker isolation for anything untrusted.
- **Weaker LLMs fail more visibly.** Code-based agents make model weakness obvious - broken Python, wrong logic. Use strong models.
- **`tool` decorator requires docstrings.** The agent reads docstrings to know what tools do. Bad docstrings = bad tool use.
- **Multi-step tasks can be expensive** (cloud) or slow (local). Each step is an LLM call.
- **Tool return values become Python objects.** The agent sees them as variables to use. Return strings or JSON for predictable behavior.
- **Don't over-engineer.** The framework's whole point is minimalism. If your code grows beyond ~100 lines, ask whether you actually need a framework or just a loop.

---

## Resources

- **Docs:** https://huggingface.co/docs/smolagents
- **Repo:** https://github.com/huggingface/smolagents
- **Blog post / intro:** https://huggingface.co/blog/smolagents
- **Examples:** in the repo's `examples/` directory
- **HuggingFace forums:** https://discuss.huggingface.co
