---
id: ATL144
type: Model
title: "gpt-oss"
description: "OpenAI's open-weight models, 20B and 120B, Apache 2.0; the 20B runs in about 16 GB of memory."
resource: https://huggingface.co/openai/gpt-oss-20b
name: gpt-oss
homepage: https://openai.com/index/introducing-gpt-oss/
repo: https://huggingface.co/openai/gpt-oss-20b
license: Apache 2.0, plus a one-line usage policy in the repo
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 16GB for 20B (LM Studio lists 12GB minimum); 120B needs a 65 GB download and 80GB-class memory
difficulty: 1
interface: Model weights (GGUF, MLX), run in Ollama, LM Studio or MLX
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, openai, moe, mxfp4, small-memory]
capabilities: [tool-use, reasoning]
---

# gpt-oss

> **What it is.** OpenAI's open-weight models. They read and write text, call tools, and let you set how hard they think: low, medium or high.

**The family.** Two sizes: gpt-oss-20b (20.9B stored, 21B total with 3.6B active) and gpt-oss-120b (116.8B stored, 117B total with 5.1B active). OpenAI also publishes gpt-oss-safeguard-20b and -120b, safety models built on them. OpenAI trained both main models with their mixture-of-experts weights in MXFP4, a 4-bit format, so the released weights are already quantized. Community builds include LM Studio community GGUF and MLX 8-bit, mlx-community MXFP4 builds, Unsloth GGUF, BF16 and 4-bit, ggml-org GGUF and bartowski GGUF. Ollama has `gpt-oss:20b` and `gpt-oss:120b`, plus cloud tags (per https://huggingface.co/api/models?author=openai&search=gpt-oss, https://huggingface.co/api/models?author=lmstudio-community&search=gpt-oss-20b, https://huggingface.co/api/models?author=mlx-community&search=gpt-oss-20b and https://ollama.com/library/gpt-oss/tags, checked 2026-12-24).

**Capabilities.** Tool use · Reasoning (per https://lmstudio.ai/models/openai/gpt-oss-20b, checked 2026-12-24). No vision: it takes text only.

> **Why it exists.** OpenAI built gpt-oss for reasoning and agent work on your own hardware. OpenAI says the 20B "can run on edge devices with just 16 GB of memory", for local use and quick testing without servers (per https://lmstudio.ai/models/gpt-oss, checked 2026-12-24).

---

## What it does for a business

**Use it for.** A private general assistant on a 16 GB computer: drafting emails and documents, summaries, questions about your own notes, and simple agent tasks with tools and structured output. Nothing leaves your computer, so private work stays private.

**What it saves.** No per-token fees, on a computer most offices already have. The 20B download is 14 GB on Ollama.

**Your files.** The weights run on your computer. Prompts stay local unless the tool you run it in sends them out.

---

## The sizes

From OpenAI's model card and the Hugging Face API (per https://huggingface.co/openai/gpt-oss-20b and https://huggingface.co/api/models?author=openai&search=gpt-oss, checked 2026-12-24):

| Model | Parameters | Context | Input |
|---|---|---|---|
| gpt-oss-20b (MoE) | 21B total, 3.6B active | 128K on Ollama, 131K on LM Studio | Text |
| gpt-oss-120b (MoE) | 117B total, 5.1B active | 128K on Ollama | Text |

- **Licence:** `apache-2.0`, not gated
- **Created on Hugging Face:** 2025-08-04
- **Format:** OpenAI's "harmony" chat format; the card says the models "should only be used with the harmony format"

Contexts per https://ollama.com/library/gpt-oss/tags and https://lmstudio.ai/models/openai/gpt-oss-20b, checked 2026-12-24.

---

## Stop here if…

- You need image input. gpt-oss is text only.
- You want the newest model. gpt-oss came out in August 2025, and OpenAI's newer Hugging Face repos are not chat models (per https://huggingface.co/api/models?author=openai, checked 2026-12-24).
- You want the 120B on a normal computer. Ollama's 120B tag is 65 GB.

---

## Try it in 60 seconds

```bash
# Ollama: the 20B (14 GB download)
ollama run gpt-oss:20b
```

Tags and sizes per https://ollama.com/library/gpt-oss/tags, checked 2026-12-24. The `-cloud` tags run on Ollama's servers, not your computer.

In LM Studio, search for `openai/gpt-oss-20b`, or from the terminal:

```bash
lms get openai/gpt-oss-20b
lms ls                     # shows the model key
lms load openai/gpt-oss-20b --gpu max
lms chat openai/gpt-oss-20b
```

LM Studio lists minimum system memory as 12 GB for the 20B, and sets the reasoning effort to low by default (per https://lmstudio.ai/models/openai/gpt-oss-20b, checked 2026-12-24).

---

## Where to get it

- **OpenAI's own weights:** `openai/gpt-oss-20b`, `openai/gpt-oss-120b` (MoE weights in MXFP4)
- **LM Studio builds:** `lmstudio-community/gpt-oss-20b-GGUF`, `lmstudio-community/gpt-oss-20b-MLX-8bit`
- **MLX:** `mlx-community/gpt-oss-20b-MXFP4-Q8`, `mlx-community/gpt-oss-20b-MXFP4-Q4`
- **GGUF:** `ggml-org/gpt-oss-20b-GGUF`, `unsloth/gpt-oss-20b-GGUF`, `bartowski/openai_gpt-oss-20b-GGUF`
- **Ollama:** `gpt-oss`, tags `20b` and `120b`

Repo names per the Hugging Face API searches above, checked 2026-12-24.

---

## How fast it runs

Onticpost has not published a measurement of gpt-oss, so this card gives no speed. The other cards in this category have measured speeds on an Apple M4 Pro with 48 GB for comparison.

---

## Line of Ten verdict

We tested the 20B in Ollama. It is a safe, well-supported choice for a 16 GB computer: Apache 2.0, on every major runtime, and its 4-bit weights come from OpenAI itself rather than a community conversion.

Its age shows. It is the oldest model on these cards, it is text only, and newer models tested here do more in the same memory. [[MiMo]] 9B adds image input, and [[Nemotron]] Bolt E4B is smaller and fast. On a computer with 32 GB or more, [[GLM-4.7-Flash]], [[Flint]], [[Gemma 4]] or [[Qwen]] are the stronger picks.

Set the reasoning effort to match the job. Low is quick; high gives better answers on hard questions but spends far more tokens.

---

## Pairs with

- [[Ollama]] - `ollama run gpt-oss:20b`
- [[LM Studio]] - supports OpenAI's Responses API and the harmony format
- [[MLX]] - mlx-community MXFP4 builds
- [[Codex CLI]] - OpenAI's coding agent, which can point at a local model
- [[Open WebUI]] or [[Jan]] - a chat window on top

---

## Closest alternatives

- **[[Nemotron]]** - Bolt E4B, 7.5 GB in use in a measured run, for a fast small assistant.
- **[[MiMo]]** - a 9B with image input that fits 16 GB.
- **[[GLM-4.7-Flash]]** - a 30B-A3B coding model for 32 GB or more.

---

## Gotchas

- **Harmony format.** Use a runtime that applies OpenAI's harmony chat format (Ollama and LM Studio do). Raw prompts without it "will not work correctly", says the card.
- **Reasoning is shown but not for end users.** The card says the full chain of thought is for debugging, "not intended to be shown to end users". Hide it in anything customers see.
- **Usage policy.** The repo's USAGE_POLICY file asks you to "comply with all applicable law"; the licence is Apache 2.0.
- **Safeguard models are different.** `gpt-oss-safeguard-20b` and `-120b` are built for safety checks, not general chat.

---

## Resources

- **Model card (20B):** https://huggingface.co/openai/gpt-oss-20b
- **Model card (120B):** https://huggingface.co/openai/gpt-oss-120b
- **Paper:** https://arxiv.org/abs/2508.10925
- **Harmony format:** https://github.com/openai/harmony
- **Ollama:** https://ollama.com/library/gpt-oss
- **LM Studio:** https://lmstudio.ai/models/openai/gpt-oss-20b
- **Maker:** https://openai.com/index/introducing-gpt-oss/
