---
id: ATL141
type: Model
title: "Flint"
description: "Recursive's 40B-A2.5B mixture-of-experts model for coding agents, Apache 2.0, fast on a computer with 32 GB or more."
resource: https://huggingface.co/RecursiveSI/flint-v1.1
name: Flint
homepage: https://docs.recursive.com/getting-started
repo: https://huggingface.co/RecursiveSI/flint-v1.1
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 32GB+ (25.3 GB in use in a measured run; LM Studio lists 22GB minimum for Flint 1.1 and 24GB for Flint)
difficulty: 1
interface: Model weights (GGUF, MLX), run in LM Studio, Ollama or MLX
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, recursive, moe, coding, agents, long-context]
capabilities: [tool-use, reasoning]
---

# Flint

> **What it is.** A mixture-of-experts language model from Recursive (Recursive Superintelligence, `RecursiveSI` on Hugging Face), built for coding agents. It reads and writes text. Recursive says it is designed to "investigate codebases, fix bugs, implement features, and write tests".

**The family.** One size, two versions: Flint and Flint 1.1, each 39.8B parameters in total with about 2.5B active per token. Flint 1.1 uses the same pretrained base and is newly post-trained. Recursive ships its own quantized builds: INT4 and NVFP4 for both versions, and INT4 and NVFP4 GGUF for the first Flint. Community builds include LM Studio community GGUF for both versions and MLX 4, 6 and 8-bit for Flint 1.1; ten mlx-community MLX builds of the first Flint; and GGUF from Unsloth, ggml-org and bartowski for both. Ollama has `flint` with a default tag plus q4_1, QAT int4 and nvfp4 tags (per https://huggingface.co/api/models?author=RecursiveSI&search=flint, https://huggingface.co/api/models?author=lmstudio-community&search=flint, https://huggingface.co/api/models?author=mlx-community&search=flint and https://ollama.com/library/flint/tags, checked 2026-12-24).

**Capabilities.** Tool use · Reasoning (per https://lmstudio.ai/models/recursivesi/flint-v1.1 and https://lmstudio.ai/models/recursivesi/flint, checked 2026-12-24). No vision: Recursive's card lists text in, text out.

> **Why it exists.** Recursive wants coding agents to run on your own computer, offline. With about 2.5B parameters active per token, a 40B model answers at the speed of a much smaller one.

---

## What it does for a business

**Use it for.** A local coding agent: reading a codebase, fixing bugs, writing features and tests, and long multi-step tool use, with a 262,144-token context. It also drafts well. Code and drafts stay on your computer, so private repos and client work stay private.

**What it saves.** No per-token fees for long agent runs, which use a lot of tokens. It answered at 71.47 tokens a second on an Apple M4 Pro with 48 GB, measured by Onticpost, the fastest model above 10B parameters measured on that computer.

**Your files.** The weights run on your computer. Prompts stay local unless the tool you run it in sends them out.

---

## The facts

From Recursive's model card and the Hugging Face API (per https://huggingface.co/RecursiveSI/flint-v1.1 and https://huggingface.co/api/models/RecursiveSI/flint-v1.1, checked 2026-12-24):

| Model | Parameters | Context | Input |
|---|---|---|---|
| Flint 1.1 (MoE) | 39.8B total, about 2.5B active | 262,144 tokens, prompt and output together | Text |
| Flint (MoE) | 39.8B total, about 2.5B active | 262,144 tokens | Text |

- **Layers:** 49, 2 dense then 47 mixture-of-experts layers, with 256 routed experts and 6 used per token, plus a shared expert
- **Knowledge cutoff stated:** June 2026
- **Licence:** `apache-2.0` on every Recursive repo, not gated
- **Created on Hugging Face:** Flint 2026-10-21, Flint 1.1 2026-12-02
- **Recommended settings:** temperature 1.0, top-p 0.95, top-k 20, and at least 32,768 output tokens for hard problems, reasoning included

Recursive reports 76.6% on SWE-bench Verified and 64.5% on Terminal-Bench 2.1 for Flint 1.1. Those are the maker's numbers, not Line of Ten's.

---

## Stop here if…

- You have a computer with 16 GB of memory. The Ollama download alone is 23 GB.
- You need image input. Flint is text only.
- You want short answers with a small output limit. It thinks first, often for most of the limit.

---

## Try it in 60 seconds

```bash
# Ollama: Flint 40B-A2.5B (23 GB download)
ollama run flint:40b
```

Tags and sizes per https://ollama.com/library/flint/tags, checked 2026-12-24. Ollama's page does not say whether the tag is Flint or Flint 1.1.

In LM Studio, search for `recursivesi/flint-v1.1`, or from the terminal:

```bash
lms get recursivesi/flint-v1.1
lms ls                     # shows the model key
lms load recursivesi/flint-v1.1 --context-length 65536 --gpu max
lms chat recursivesi/flint-v1.1
```

LM Studio lists minimum system memory as 22 GB for Flint 1.1 and 24 GB for Flint, with GGUF and MLX 4-bit builds for 1.1 (per https://lmstudio.ai/models/recursivesi/flint-v1.1 and https://lmstudio.ai/models/recursivesi/flint, checked 2026-12-24).

---

## Where to get it

- **Recursive's own weights:** `RecursiveSI/flint-v1.1`, `RecursiveSI/flint` (BF16, about 80 GB)
- **Recursive's quantized builds:** `RecursiveSI/flint-v1.1-int4`, `RecursiveSI/flint-v1.1-nvfp4`, `RecursiveSI/flint-int4-gguf`, `RecursiveSI/flint-nvfp4-gguf`
- **LM Studio builds:** `lmstudio-community/flint-v1.1-GGUF`, `-MLX-4bit`, `-MLX-6bit` and `-MLX-8bit`, and `lmstudio-community/flint-GGUF`
- **MLX:** `mlx-community/flint-oQ4e`, `mlx-community/flint-OptiQ-4bit` (first Flint)
- **GGUF:** `unsloth/flint-v1.1-GGUF`, `ggml-org/Flint-v1.1-GGUF`, `bartowski/flint-v1.1-GGUF`
- **Ollama:** `flint`, tag `40b`

Repo names per the Hugging Face API searches above, checked 2026-12-24.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers.

| Model | Build | Tokens a second | Memory, GB | Source |
|---|---|---|---|---|
| Flint (first version) | Q4_K_M | 71.47 | 25.3 | https://onticpost.com/index/flint-m4-pro-48gb/ |

It ran on LM Studio's llama.cpp Metal engine 2.47.0 with a 65,536-token context. One of the 15 runs finished inside 600 tokens. In nine the whole allowance went on thinking, and in five the limit cut the answer off. The first token came after 0.22 seconds on a short prompt and after 5.9 seconds on a 3,647-token prompt. Flint 1.1 has not been measured. Onticpost review: https://onticpost.com/flint-review-m4-pro-48gb/

---

## Line of Ten verdict

Fast and good at drafting, if you let it think. At 71.47 tokens a second it was the quickest model above 10B parameters on the same computer, and it started on a 3,600-token prompt in under 6 seconds.

In testing it wrote good drafts in about 45 seconds each. As a reviewer it was weaker: it often thought past 8,000 tokens before answering, and it misjudged whose voice a draft should be written in. Use it to write code and first drafts, and check its reviews with a second model or a person.

Give it a very large output budget. Recursive asks for 32,768 tokens on hard problems, and in testing a 600-token limit left almost every answer unfinished. It needs a computer with 32 GB or more.

---

## Pairs with

- [[Ollama]] - `ollama run flint:40b`
- [[LM Studio]] - GGUF and MLX builds with a local server
- [[MLX]] - Apple Silicon builds
- [[opencode]], [[Pi]], [[Cline]] or [[Claude Code]] - coding tools; Recursive's card tests Flint 1.1 in Pi, Mini-SWE-Agent, Claude Code, Cline and Codex
- [[Hermes Agent]] - an agent that can use it as its local model

---

## Closest alternatives

- **[[GLM-4.7-Flash]]** - a 30B-A3B coding model, lighter (20.8 GB) and a little slower (56.24 tokens a second) on the same computer.
- **[[Qwen]]** - Qwen 3.6 35B-A3B, with image input.
- **[[Muse Glimmer]]** - Meta's 30B dense model for local agents and coding. Not tested by Line of Ten yet.

---

## Gotchas

- **Thinking eats the budget.** Only 1 of 15 runs finished inside 600 tokens. Set `max_tokens` to 32,768 for hard work, as Recursive advises.
- **Keep the reasoning in the history.** Recursive's card says to "preserve returned `reasoning_content` in conversation history" for multi-turn tool use.
- **Which version is on Ollama.** The `flint` page does not name the version. Use the LM Studio or Hugging Face 1.1 repos if you want 1.1 for sure.
- **LM Studio's MLX 1.1 repos carry a different tag.** `lmstudio-community/flint-v1.1-MLX-4bit`, `-6bit` and `-8bit` are tagged `other` on Hugging Face, while Recursive's repos are `apache-2.0` (per https://huggingface.co/api/models?author=lmstudio-community&search=flint, checked 2026-12-24). The model licence is Recursive's.
- **Tight on 32 GB.** It used 25.3 GB at 65,536 context. Close other heavy apps, or use a shorter context.

---

## Resources

- **Model card (1.1):** https://huggingface.co/RecursiveSI/flint-v1.1
- **Model card (first version):** https://huggingface.co/RecursiveSI/flint
- **Local engine:** https://github.com/recursive-oss/rec
- **Documentation:** https://docs.recursive.com/getting-started
- **Ollama:** https://ollama.com/library/flint
- **LM Studio:** https://lmstudio.ai/models/recursivesi/flint-v1.1
- **Measured speed:** https://onticpost.com/index/flint-m4-pro-48gb/
