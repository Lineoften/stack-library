---
id: ATL142
type: Model
title: "MiMo"
description: "Xiaomi's MiMo V2.6 family; the 9B Distill-Qwen model reads text and images, is MIT licensed and fits a 16 GB computer."
resource: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
name: MiMo V2.6 Distill-Qwen-9B
homepage: https://mimo.xiaomi.com/
repo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 16GB is enough for the 9B (12.9 GB in use at Q8_0 in a measured run; the Q4_K_M file is 6.6 GB on Ollama)
difficulty: 1
interface: Model weights (GGUF, MLX), run in Ollama, LM Studio or MLX
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, xiaomi, qwen-based, vision, small-memory, agents, mit]
capabilities: [vision, tool-use, reasoning]
---

# MiMo

> **What it is.** Xiaomi's MiMo family of open models. The one for your own computer is MiMo V2.6 Distill-Qwen-9B: Qwen 3.5 9B fine-tuned by Xiaomi on data made by its big MiMo models. It reads text and images and writes text.

**The family.** Three sizes in MiMo V2.6: Distill-Qwen-9B (9.4B), Flash (310.8B) and Pro (1.02T). Flash and Pro each come as an RL release and a MOPD release. Only the 9B fits a normal computer. Xiaomi publishes no quantized builds of its own. For the 9B, community builds include GGUF from ggml-org and bartowski and an mlx-community OptiQ 4-bit MLX build. Ollama has `mimo-v2.6:9b` with q4_K_M, q8_0, bf16, mxfp8 and nvfp4 tags (per https://huggingface.co/api/models?author=XiaomiMiMo&search=MiMo-V2.6, https://huggingface.co/api/models?author=ggml-org&search=MiMo-V2.6, https://huggingface.co/api/models?author=mlx-community&search=MiMo-V2.6 and https://ollama.com/library/mimo-v2.6/tags, checked 2026-12-24).

**Capabilities.** Vision · Tool use · Reasoning. There is no LM Studio model page for it (checked 2026-12-24). These tags are from Xiaomi's card, which lists image-text-to-text, `tool-use` and a thinking mode, and from Ollama's page, which tags it vision, tools and thinking (per https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B and https://ollama.com/library/mimo-v2.6, checked 2026-12-24).

> **Why it exists.** Xiaomi's big MiMo models are too large for a computer. Xiaomi taught a small Qwen model from their output, and releases this checkpoint "as a starting point for open research in agentic reinforcement learning".

---

## What it does for a business

**Use it for.** A small private assistant that can see: reading screenshots and charts, answering questions about a document, short coding jobs, and simple agent tasks with tools. It fits a laptop with 16 GB. Nothing leaves your computer, so private files stay private.

**What it saves.** Memory, and wasted tokens. It finished 14 of 15 measured answers inside 600 tokens, so short limits work. It ran at 24.34 tokens a second at Q8_0 on an Apple M4 Pro with 48 GB, measured by Onticpost.

**Your files.** The weights run on your computer. Prompts and images stay local unless the tool you run it in sends them out.

---

## The sizes

From Xiaomi's model card and the Hugging Face API (per https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B and https://huggingface.co/api/models?author=XiaomiMiMo&search=MiMo-V2.6, checked 2026-12-24):

| Model | Parameters | Context | Input |
|---|---|---|---|
| Distill-Qwen-9B | 9.4B | 256K on Ollama | Text, image |
| V2.6 Flash (RL, MOPD) | 310.8B stored | not checked | Text |
| V2.6 Pro (RL, MOPD) | 1.02T stored | not checked | Text |

- **Base model:** Qwen/Qwen3.5-9B
- **Licence:** `mit` on every MiMo V2.6 repo, not gated
- **Created on Hugging Face:** 2026-09-21
- **Training:** 77.4B tokens of supervised fine-tuning data across code, cyber security, general agent work and visual coding

Xiaomi reports 61.1 on SWE-bench Verified for the 9B, against 60.0 for Qwen 3.5 9B. Those are the maker's numbers, not Line of Ten's.

---

## Stop here if…

- You want speed. At 24.34 tokens a second it is slower than the small [[Nemotron]] Bolt E4B (52.09) on the same computer.
- You want it in LM Studio's staff picks. There is no LM Studio page; use a community GGUF or Ollama.
- You plan military use. Xiaomi's card asks users not to use it "for any military purpose or application". The card says this notice does not change the MIT licence.

---

## Try it in 60 seconds

```bash
# Ollama: the 9B (6.6 to 8.7 GB download)
ollama run mimo-v2.6:9b

# or the Q8_0 build that was measured (10 GB)
ollama run mimo-v2.6:9b-q8_0
```

Tags and sizes per https://ollama.com/library/mimo-v2.6/tags, checked 2026-12-24. There is no plain `mimo` model on Ollama.

In LM Studio, search for `MiMo-V2.6-Distill-Qwen-9B` and pick the ggml-org or bartowski GGUF, or from the terminal:

```bash
lms get mimo-v2.6-distill-qwen-9b     # searches, then asks which file
lms ls                                # shows the model key
lms load mimo-v2.6-distill-qwen-9b --context-length 65536 --gpu max
lms chat mimo-v2.6-distill-qwen-9b
```

`lms get` searches by name when there is no exact match (per https://lmstudio.ai/docs/cli/local-models/get, checked 2026-12-24). The key above is the one from the measured run; check what `lms ls` shows.

---

## Where to get it

- **Xiaomi's own weights:** `XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B` (BF16)
- **GGUF:** `ggml-org/MiMo-V2.6-Distill-Qwen-9B-GGUF`, `bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF`
- **MLX:** `mlx-community/MiMo-V2.6-Distill-Qwen-9B-OptiQ-4bit`
- **Ollama:** `mimo-v2.6`, tag `9b`, with `-q4_K_M`, `-q8_0` and MLX tags

Repo names per the Hugging Face API searches above, checked 2026-12-24.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers.

| Model | Build | Tokens a second | Memory, GB | Source |
|---|---|---|---|---|
| MiMo V2.6 Distill-Qwen-9B | Q8_0 | 24.34 | 12.9 | https://onticpost.com/index/mimo-v2-6-distill-qwen-9b-m4-pro-48gb/ |

It ran on LM Studio's llama.cpp Metal engine 2.47.0 with a 65,536-token context. Fourteen of the 15 runs finished inside 600 tokens; in one the limit cut the answer off. The first token came after 0.34 seconds on a short prompt and after 10.6 seconds on a 3,799-token prompt. The Q4_K_M build should be faster and lighter, but it has not been measured.

---

## Line of Ten verdict

A useful small model that can see, and it gets to the point. Of all the models measured on the same computer, it finished the most answers inside 600 tokens: 14 of 15. Most thinking models used the whole allowance before answering.

It is not fast. The measured build was Q8_0, and 24.34 tokens a second is fine for chat but slow for long agent runs. On a 16 GB computer the Q4_K_M build (6.6 GB) leaves more room.

Pick it for a 16 GB computer that needs image input and short, finished answers. For speed without images, take [[Nemotron]] Bolt E4B. For bigger jobs on 32 GB or more, take [[Gemma 4]] or [[Qwen]].

---

## Pairs with

- [[Ollama]] - `ollama run mimo-v2.6:9b`
- [[LM Studio]] - through a community GGUF
- [[MLX]] - the mlx-community 4-bit build
- [[Open WebUI]] or [[Jan]] - a chat window that takes images

---

## Closest alternatives

- **Qwen 3.5 9B** - the model MiMo 9B is built from. [HF](https://huggingface.co/Qwen/Qwen3.5-9B)
- **[[Nemotron]]** - Bolt E4B, twice as fast in less memory, but text only by NVIDIA's card.
- **[[Gemma 4]]** - E4B or 12B QAT, with image input, for 16 GB.

---

## Gotchas

- **Use restrictions on the card.** Xiaomi lists uses to avoid, among them military use and unlawful cyber activity. It calls this "an informational reminder only" that does not change the MIT licence.
- **A research checkpoint.** Xiaomi releases it as a supervised fine-tuning checkpoint for research, not as a finished product.
- **Big MiMo models are server-sized.** Flash (310.8B) and Pro (1.02T) do not run on a normal computer, though ggml-org has GGUF builds of them.
- **No LM Studio page.** Search for a community GGUF by name.

---

## Resources

- **Model card:** https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- **GGUF (ggml-org):** https://huggingface.co/ggml-org/MiMo-V2.6-Distill-Qwen-9B-GGUF
- **Ollama:** https://ollama.com/library/mimo-v2.6
- **Measured speed:** https://onticpost.com/index/mimo-v2-6-distill-qwen-9b-m4-pro-48gb/
- **Maker:** https://mimo.xiaomi.com/
