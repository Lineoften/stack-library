---
id: ATL048
type: Tool
title: "Promptfoo"
description: "A test framework for prompts and LLMs. Run a prompt against many inputs and many models, compare outputs, score with assertions, get a web UI showing the matrix."
resource: https://www.promptfoo.dev
name: Promptfoo
homepage: https://www.promptfoo.dev
repo: https://github.com/promptfoo/promptfoo
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: minimal for Promptfoo itself
difficulty: 2
interface: CLI + web UI
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [evaluation, testing, prompt-engineering, comparison]
---

# Promptfoo

> **What it is.** A test framework for prompts and LLMs. Run a prompt against many inputs and many models, compare outputs, score with assertions, get a web UI showing the matrix.

> **Why it exists.** "Did my prompt change make things better or worse?" "Is Claude better than Llama for this specific task?" "Will my prompt still work if the user asks weird things?" These are testing questions, and software has always answered testing questions with test frameworks. Promptfoo brings that discipline to LLM work: YAML configs define your test cases, the CLI runs them, the web UI shows the comparison matrix. Line of Ten's pick for a *defensible* choice between prompts or models.

> **Ownership note (2026-11-10).** Promptfoo agreed to be acquired by OpenAI (announced 2026-03-09, https://www.promptfoo.dev/blog/promptfoo-joining-openai/). The README says it remains open source and MIT licensed.

---

## What it does for a business

**Use it for.** Testing a prompt against many examples and models before you rely on it, so you can show why you chose one prompt or model over another.

**What it saves.** It catches a bad prompt or a model switch before customers see it, and shows whether a cheaper model is good enough. Free (MIT).

**Your files.** The test runs and results stay on your computer. If you test a cloud model, the test inputs go to that provider, so use sample data, not real records.

---

## Stop here if…

- You only run one prompt against one model and never change them - Promptfoo is for comparison
- You can't write basic YAML - the test definitions are YAML files
- You're looking for runtime production monitoring - that's Langfuse, not Promptfoo (different layer)

---

## Try it in 60 seconds

```bash
npx promptfoo@latest init
cd promptfoo-init
# edit promptfooconfig.yaml with your test
npx promptfoo eval
npx promptfoo view  # opens the results web UI
```

The init creates a working example. Run `eval`, then `view`, and you see the comparison matrix in your browser.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# global install (recommended)
npm install -g promptfoo

# or per-project via npx (zero install)
npx promptfoo@latest init

# also available: brew install promptfoo, or pip install promptfoo

# verify
promptfoo --version
```

### Windows

```powershell
npm install -g promptfoo
# or
npx promptfoo@latest init
```

Make sure you have Node.js installed: `winget install OpenJS.NodeJS`

### Linux

```bash
npm install -g promptfoo
# or
npx promptfoo@latest init
```

Node.js: `sudo apt install nodejs npm` (or via nvm for newer versions).

---

## First commands that prove it works

```bash
# create a new project
promptfoo init my-eval
cd my-eval

# look at the generated config
cat promptfooconfig.yaml
```

A minimal config:

```yaml
prompts:
  - "Translate this to French: {{text}}"
  - "Provide a French translation of: {{text}}"

providers:
  - ollama:chat:llama3.2
  - anthropic:messages:claude-sonnet-5-5

tests:
  - vars:
      text: "Hello, how are you?"
    assert:
      - type: contains
        value: "Bonjour"

  - vars:
      text: "I love programming."
    assert:
      - type: llm-rubric
        value: "is a natural French translation"
```

Run:
```bash
promptfoo eval

# view the matrix in browser
promptfoo view
```

Output: a side-by-side matrix showing each prompt × each model × each test case, with pass/fail and outputs.

---

## What you can build

- Prompt regression tests (lock in current behavior, fail loudly if it changes)
- Model comparisons (Llama vs Claude vs GPT for the same task - defensible "which is best")
- Adversarial test suites (edge cases, weird inputs, prompt injection attempts)
- Cost/latency benchmarks across models
- Quality benchmarks against ground-truth datasets
- A/B test prompt variations before deploying changes
- A test setup for work you hand over (prove your prompt works on real cases)

---

## Line of Ten verdict

The pick whenever you need a defensible choice between prompts or models. For work you hand over, it lets you ship prompts with test results attached: "here's why this prompt beat these alternatives."

It also catches prompt regressions when you update models. Run the suite before you switch, and a prompt the new model breaks shows up as failed tests before it reaches users.

The CLI + YAML + web UI combination is the right shape: configs are version-controllable, runs are scriptable in CI, results are inspectable in a browser. Best of all worlds.

Trade-offs: the YAML config has a learning curve. The `llm-rubric` assertion type (using an LLM to grade outputs) introduces an additional LLM dependency and cost. For deterministic assertions (contains, regex, JSON schema), it's free and fast.

For production *monitoring* (live LLM usage logs, traces), use Langfuse instead. Promptfoo is pre-production; Langfuse is post-production.

---

## Pairs with

- [[Ollama]] - for local model evaluation
- LiteLLM - to swap models without rewriting code (Promptfoo can use LiteLLM as a provider)
- Langfuse - for the production-monitoring side of the same toolchain

---

## Closest alternatives

- **DeepEval** - Python-first, RAG-focused. [Homepage](https://github.com/confident-ai/deepeval)
- **Trulens** - RAG triad evaluation. [Homepage](https://github.com/truera/trulens)
- **Inspect (AISI UK)** - Frontier model evaluation. Sophisticated, academic. [Homepage](https://inspect.aisi.org.uk)
- **Langfuse** - Production observability (different layer). [Homepage](https://langfuse.com)
- **OpenAI Evals** - OpenAI's own eval framework, Python-based. [Homepage](https://github.com/openai/evals)
- **PromptLayer (cloud)** - Hosted observability + eval.

---

## Gotchas

- **Provider strings are case-sensitive and format-specific.** `ollama:chat:llama3.2` is different from `ollama:llama3.2`. Read the docs for each provider.
- **`llm-rubric` adds cost and latency.** Every test case spawns an extra LLM call to grade. For large suites, the bills add up.
- **CI integration takes setup.** Possible but not push-button. Plan an afternoon.
- **Web UI is local-only by default.** For team sharing, host the results (Promptfoo has a sharing flow).
- **Test case design is the hardest part.** Bad tests = bad signal. Spend time on the test suite, not just the prompts.
- **Model rate limits** can throw off runs. Watch for retry behavior with cloud providers.

---

## Resources

- **Homepage:** https://www.promptfoo.dev
- **Docs:** https://www.promptfoo.dev/docs
- **Repo:** https://github.com/promptfoo/promptfoo
- **Discord:** check the homepage for current invite
- **Examples:** https://github.com/promptfoo/promptfoo/tree/main/examples
