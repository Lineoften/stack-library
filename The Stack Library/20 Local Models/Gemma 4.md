---
id: ATL101
type: Model
title: "Gemma 4"
description: "Google DeepMind's open-weight model family, with its own 4-bit QAT builds that run well on your own computer."
resource: https://huggingface.co/google/gemma-4-31B-it
name: Gemma 4
homepage: https://deepmind.google/models/gemma/
repo: https://huggingface.co/google/gemma-4-31B-it
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 32GB+ for 31B QAT or 26B-A4B QAT (48GB comfortable); 16GB for E4B or 12B
difficulty: 1
interface: Model weights (GGUF, MLX), run in LM Studio, Ollama or MLX
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, google, qat, moe, vision, mac-native]
capabilities: [vision, tool-use, reasoning]
---

# Gemma 4

> **What it is.** Google DeepMind's family of open-weight models. They read text and images and write text. The small ones also take audio.

**The family.** Five sizes: E2B (2.3B effective, 5.1B with embeddings), E4B (4.5B effective, 8B with embeddings), 12B (11.95B), 26B-A4B (25.2B total, 3.8B active) and 31B (30.7B). All five have quantized builds: Google's own QAT Q4_0 GGUF for each size, an Ollama `-it-qat` tag for each size, LM Studio community QAT GGUF builds for each size, and an LM Studio MLX 4-bit QAT build of the 26B-A4B. Standard quantized builds exist too: LM Studio community GGUF and MLX 4, 5, 6 and 8-bit for every size, and Ollama q4, q8, nvfp4 and mxfp8 tags for every size (per https://huggingface.co/api/models?author=google&search=gemma-4, https://ollama.com/library/gemma4/tags and https://huggingface.co/api/models?author=lmstudio-community&search=gemma-4, checked 2026-12-24).

**Capabilities.** Vision · Tool use · Reasoning (per https://lmstudio.ai/models/gemma-4, checked 2026-12-24).

> **Why it exists.** Google wants a model you can download and run on your own computer. Gemma 4 comes in sizes from phone to workstation, and Google ships its own 4-bit QAT files, so the squeezed version keeps more of its quality.

---

## What it does for a business

**Use it for.** A private assistant on your own computer. Writing is where Gemma 4 is strong: blogs, articles and first drafts. It also does summaries, code review, reading screenshots and PDFs, and brainstorming ideas. Use it to organise client work that is not meant to be public, and as the brain behind a local agent. Nothing leaves your computer, so private work stays private.

**What it saves.** No per-message fees. The 26B-A4B QAT build answered at 70.80 tokens a second on an Apple M4 Pro with 48 GB, fast enough for daily chat.

**Your files.** The weights run on your computer. Prompts stay local unless the tool you run it in sends them out.

---

## The sizes

All from Google's model card (per https://huggingface.co/google/gemma-4-31B-it, checked 2026-12-24):

| Model | Parameters | Context | Input |
|---|---|---|---|
| E2B | 2.3B effective (5.1B with embeddings) | 128K | Text, image, audio |
| E4B | 4.5B effective (8B with embeddings) | 128K | Text, image, audio |
| 12B | 11.95B | 256K | Text, image, audio |
| 26B-A4B (MoE) | 25.2B total, 3.8B active | 256K | Text, image |
| 31B (dense) | 30.7B | 256K | Text, image |

Google publishes a QAT Q4_0 GGUF repo for every size. None of the repos is gated (per https://huggingface.co/api/models/google/gemma-4-31B-it and https://huggingface.co/api/models/google/gemma-4-31B-it-qat-q4_0-gguf, checked 2026-12-24).

---

## Stop here if…

- You have a computer with 16 GB of memory and want the 31B or 26B. Use E4B or 12B instead.
- You need audio input on the big models. Only E2B, E4B and 12B take audio.
- You want the very fastest answers from the 31B. It is dense: 11.74 tokens a second on an Apple M4 Pro with 48 GB.

---

## Try it in 60 seconds

```bash
# Ollama: Gemma 4 26B-A4B, Google's QAT build (16 GB download)
ollama run gemma4:26b-a4b-it-qat

# or the dense 31B QAT (19 GB download)
ollama run gemma4:31b-it-qat
```

Tags and sizes per https://ollama.com/library/gemma4/tags, checked 2026-12-24. With 16 GB of memory use `gemma4:e4b-it-qat` (6.1 GB) or `gemma4:12b-it-qat` (7.2 GB). The smallest is `gemma4:e2b-it-qat` (4.3 GB).

In LM Studio, search for `google/gemma-4-26b-a4b-qat` or `google/gemma-4-31b-qat`, or from the terminal:

```bash
lms get google/gemma-4-26b-a4b-qat
lms ls                     # shows the model key, for example gemma-4-26b-a4b-it-qat
lms load gemma-4-26b-a4b-it-qat --context-length 65536 --gpu max
lms chat gemma-4-26b-a4b-it-qat
```

LM Studio lists minimum system memory as 16 GB for the 26B-A4B QAT and 19 GB for the 31B QAT (per https://lmstudio.ai/models/google/gemma-4-26b-a4b-qat and https://lmstudio.ai/models/google/gemma-4-31b-qat, checked 2026-12-24). The `lms get` command is per https://lmstudio.ai/docs/cli/local-models/get, checked 2026-12-24.

---

## Where to get it

- **Google's own weights:** `google/gemma-4-31B-it`, `google/gemma-4-26B-A4B-it`
- **Google's QAT GGUF files:** `google/gemma-4-31B-it-qat-q4_0-gguf`, `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` (each holds the Q4_0 model plus an mmproj file for images), and the same for `gemma-4-12B`, `gemma-4-E4B` and `gemma-4-E2B`
- **LM Studio builds:** `lmstudio-community/gemma-4-31B-it-QAT-GGUF`, `lmstudio-community/gemma-4-26B-A4B-it-QAT-GGUF` (QAT GGUF builds exist for all five sizes), and an MLX 4-bit QAT build of the 26B, `lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit`
- **Ollama:** `gemma4`, with e2b, e4b, 12b, 26b and 31b tags, an `-it-qat` tag for each, plus `-mlx` tags

Repo names per https://huggingface.co/api/models?author=google&search=gemma-4 and https://huggingface.co/api/models?author=lmstudio-community&search=gemma-4, checked 2026-12-24.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers.

| Model | Build | Tokens a second | Memory, GB | Source |
|---|---|---|---|---|
| Gemma 4 26B-A4B QAT | Q4_0 | 70.80 | 19.4 | https://onticpost.com/index/gemma-4-26b-a4b-qat-m4-pro-48gb/ |
| Gemma 4 31B QAT | Q4_0 | 11.74 | 22.6 | https://onticpost.com/index/gemma-4-31b-qat-m4-pro-48gb/ |

The 26B-A4B ran on LM Studio's llama.cpp Metal engine 2.83.0. The 22.6 GB for the 31B is the reading taken during a run; memory read 19.73 GB before the runs and 19.4 GB after.

---

## Line of Ten verdict

One of the best local models for writing and careful work. The 31B gives the better answers. The 26B-A4B is about six times faster on the same computer, so it suits an agent that talks back in real time. For careful writing and review, take the 31B.

Both spend their first tokens thinking. In testing, neither finished any of its 15 answers inside 600 tokens, because the thinking used the whole allowance. Give them a bigger token budget than you would expect.

With 32 GB of memory or more, run the 26B-A4B or 31B QAT builds. With 16 GB, take the E4B or 12B.

---

## Pairs with

- [[Ollama]] - one command to pull and run it
- [[MLX]] - Apple Silicon builds
- [[Hermes Agent]] - an agent that can use it as its local model through LM Studio
- [[opencode]] and [[Pi]] - coding agents that can use it as their local model
- [[Open WebUI]] or [[Jan]] - a chat window on top

---

## Closest alternatives

- **[[Qwen]]** - the other open family measured on the same computer. Qwen 3.6 35B-A3B is close to the 26B-A4B in speed.
- **[[Bonsai]]** - a 1-bit Qwen 27B for computers with little memory.

---

## Gotchas

- **Licence.** Hugging Face tags every repo above `apache-2.0`. Google's card links the words "Apache 2.0" to https://ai.google.dev/gemma/docs/gemma_4_license, which now redirects to https://gemma.ai/resources/apache-2/ and shows the plain Apache License 2.0 text (checked 2026-12-24). So the licence Google links for Gemma 4 is Apache 2.0. The same docs site also lists "Terms of use" and "Prohibited use" pages; this card does not say whether they bind Gemma 4.
- **Thinking eats the budget.** Short `max_tokens` limits can return an empty answer. Raise the limit.
- **Images use a second file.** Google's GGUF repos ship an mmproj file next to the model file. Keep it if you want image input.
- **Long context costs memory.** At 65,536 tokens of context, the 31B QAT used about 10 GB on top of its 17.6 GB of weights on an Apple M4 Pro with 48 GB.

---

## Resources

- **Model card (31B):** https://huggingface.co/google/gemma-4-31B-it
- **Model card (26B-A4B):** https://huggingface.co/google/gemma-4-26B-A4B-it
- **QAT GGUF (31B):** https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- **QAT GGUF (26B-A4B):** https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- **Ollama:** https://ollama.com/library/gemma4
- **LM Studio:** https://lmstudio.ai/models/google/gemma-4-31b-qat
- **Licence:** https://ai.google.dev/gemma/docs/gemma_4_license
- **Maker:** https://deepmind.google/models/gemma/
