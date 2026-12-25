---
id: ATL140
type: Model
title: "Inkling"
description: "Thinking Machines Lab's open model family; Inkling 2 Mini is a 26B vision model with looped layers that runs on a 32 GB computer."
resource: https://huggingface.co/thinkingmachines/Inkling-2-Mini
name: Inkling 2 Mini
homepage: https://thinkingmachines.ai
repo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
license: Apache 2.0, plus a Model Acceptable Use Policy linked from the card
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 32GB+ (19.9 GB in use in a measured run; LM Studio lists 18GB minimum; the maker recommends 32GB on Apple Silicon)
difficulty: 1
interface: Model weights (GGUF, MLX), run in LM Studio, Ollama or MLX
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, thinking-machines, moe, looped, vision, long-context]
capabilities: [vision, tool-use, reasoning]
---

# Inkling

> **What it is.** The open model family from Thinking Machines Lab. Inkling 2 Mini, the one that fits a normal computer, reads text and images and writes text. Its middle layers run three times for each token, so it does more work per token than its stored size suggests.

**The family.** Four instruct models and one base model. Inkling (952.4B) and Inkling Small (266.0B) came first; Inkling 2 Small (594.1B) and Inkling 2 Mini (26.4B total, 3.4B active) followed, plus Inkling 2 Mini Base. Only Inkling 2 Mini fits a normal computer. Thinking Machines ships its own quantized builds: Inkling 2 Mini itself is one checkpoint of about 20 GB in mixed NVFP4 and MXFP8, and the larger models have NVFP4 or MXFP8 repos. For Inkling 2 Mini, community builds include LM Studio community GGUF and MLX 4, 6 and 8-bit; several mlx-community MLX builds; and GGUF from Unsloth, ggml-org and bartowski. Ollama has `inkling-2-mini` with iq4_NL, nvfp4 and DFlash2 nvfp4 tags (per https://huggingface.co/api/models?author=thinkingmachines&search=Inkling, https://huggingface.co/api/models?author=lmstudio-community&search=Inkling-2-Mini, https://huggingface.co/api/models?author=mlx-community&search=Inkling-2-Mini and https://ollama.com/library/inkling-2-mini/tags, checked 2026-12-24).

**Capabilities.** Vision · Tool use · Reasoning (per https://lmstudio.ai/models/thinkingmachines/inkling-2-mini, checked 2026-12-24).

> **Why it exists.** Thinking Machines wanted more thinking per token without more weights to store. Inkling 2 Mini has 24 stored layers, and the middle 12 run three times, giving 48 layer passes per token (per https://huggingface.co/thinkingmachines/Inkling-2-Mini, checked 2026-12-24).

---

## What it does for a business

**Use it for.** A private assistant that reads screenshots, scanned documents and charts as well as text. It suits coding with screenshots, reading long reports (up to 1M tokens of context), document question and answer, and local agents that call tools. Nothing leaves your computer, so client documents stay private.

**What it saves.** No per-page or per-token fees for document reading. It answered at 29.79 tokens a second in 19.9 GB on an Apple M4 Pro with 48 GB, measured by Onticpost.

**Your files.** The weights run on your computer. Prompts and images stay local unless the tool you run it in sends them out.

---

## The sizes

From Thinking Machines' model card and the Hugging Face API (per https://huggingface.co/thinkingmachines/Inkling-2-Mini and https://huggingface.co/api/models?author=thinkingmachines&search=Inkling, checked 2026-12-24):

| Model | Parameters | Context | Input |
|---|---|---|---|
| Inkling 2 Mini (looped MoE) | 26.4B total, 3.4B active, about 5.4B effective per token | 1M | Text, image |
| Inkling 2 Small | 594.1B stored | not checked | Text, image |
| Inkling Small | 266.0B stored | not checked | Text, image |
| Inkling | 952.4B stored | not checked | Text, image |

Inkling 2 Mini routes each token to 8 of 128 experts in each layer. The card gives its release date as 20 November 2026. None of the repos is gated.

---

## Stop here if…

- You have a computer with 16 GB of memory. Thinking Machines recommends 32 GB or more on Apple Silicon, and the measured run used 19.9 GB.
- You feed it long prompts and want a quick first word. A 3,784-token prompt took 23.4 seconds to the first token on an Apple M4 Pro with 48 GB.
- You cannot accept a use policy on top of the licence. The card links a Model Acceptable Use Policy as well as Apache 2.0.

---

## Try it in 60 seconds

```bash
# Ollama: Inkling 2 Mini (19 to 20 GB download)
ollama run inkling-2-mini:26b-a5b
```

Tags and sizes per https://ollama.com/library/inkling-2-mini/tags, checked 2026-12-24.

In LM Studio, search for `thinkingmachines/inkling-2-mini`, or from the terminal:

```bash
lms get thinkingmachines/inkling-2-mini
lms ls                     # shows the model key
lms load thinkingmachines/inkling-2-mini --context-length 65536 --gpu max
lms chat thinkingmachines/inkling-2-mini
```

LM Studio lists minimum system memory as 18 GB, with GGUF and MLX 4, 6 and 8-bit builds, and a "Reasoning Effort" setting that defaults to high (per https://lmstudio.ai/models/thinkingmachines/inkling-2-mini, checked 2026-12-24).

---

## Where to get it

- **Thinking Machines' own weights:** `thinkingmachines/Inkling-2-Mini` (about 20 GB, mixed NVFP4 and MXFP8), `thinkingmachines/Inkling-2-Mini-Base`
- **LM Studio builds:** `lmstudio-community/Inkling-2-Mini-GGUF`, `-MLX-4bit`, `-MLX-6bit` and `-MLX-8bit`
- **MLX:** `mlx-community/Inkling-2-Mini-4bit`, `mlx-community/Inkling-2-Mini-OptiQ-4bit`
- **GGUF:** `unsloth/Inkling-2-Mini-GGUF`, `ggml-org/Inkling-2-Mini-GGUF`, `bartowski/Inkling-2-Mini-GGUF`
- **Ollama:** `inkling-2-mini`, tag `26b-a5b`, plus `-nvfp4` MLX tags

Repo names per the Hugging Face API searches above, checked 2026-12-24.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers.

| Model | Build | Tokens a second | Memory, GB | Source |
|---|---|---|---|---|
| Inkling 2 Mini | Q4_K_M (LM Studio's build) | 29.79 | 19.9 | https://onticpost.com/index/inkling-2-mini-m4-pro-48gb/ |

It ran on LM Studio's llama.cpp Metal engine 2.83.0 with a 65,536-token context. Five of the 15 runs finished inside 600 tokens. In five the whole allowance went on thinking, and in five the limit cut the answer off. The first token came after 0.51 seconds on a short prompt and after 23.4 seconds on a 3,784-token prompt.

---

## Line of Ten verdict

A capable vision model for a computer with 32 GB or more. It reads images and long documents, calls tools, and fits in about 20 GB.

It is slower than the other mixture-of-experts models tested here: 29.79 tokens a second, against 52 to 71 for GLM-4.7-Flash, Flint and the Gemma 4 and Qwen A3B and A4B models on the same computer. The looped layers explain it: each token does about 5.4B parameters of work, not 3.4B. It is also slow to start on long prompts.

Give it a big token budget. Thinking Machines notes that the lowest reasoning effort "does not fully disable reasoning". For quick answers set the effort low; for hard work leave it high and allow several thousand output tokens.

---

## Pairs with

- [[Ollama]] - `ollama run inkling-2-mini:26b-a5b`
- [[LM Studio]] - GGUF and MLX builds with a reasoning effort setting
- [[MLX]] - Apple Silicon builds
- [[Hermes Agent]], [[opencode]] or [[Pi]] - agents that can use it as their local model
- [[Open WebUI]] or [[Jan]] - a chat window that takes images

---

## Closest alternatives

- **[[Gemma 4]]** - 26B-A4B QAT, also takes images, and was more than twice as fast on the same computer (70.80 tokens a second).
- **[[Qwen]]** - Qwen 3.6 35B-A3B, vision and long context, 62.5 tokens a second on the same computer.
- **[[Muse Glimmer]]** - Meta's 30B dense vision model with a 1M-token context. Not tested by Line of Ten yet.

---

## Gotchas

- **Thinking eats the budget.** Two thirds of the 600-token runs did not finish. Raise `max_tokens`.
- **Long prompts are slow to start.** It reads the whole prompt before writing; budget 20 seconds or more for a few thousand tokens on an Apple M4 Pro with 48 GB.
- **Use policy.** The card links https://thinkingmachines.ai/model-acceptable-use-policy/ next to the Apache 2.0 licence. Read it.
- **Minimum memory is a floor.** LM Studio's 18 GB is the file plus a little. The measured run used 19.9 GB at 65,536 context, and a 1M-token context needs far more.

---

## Resources

- **Model card:** https://huggingface.co/thinkingmachines/Inkling-2-Mini
- **Ollama:** https://ollama.com/library/inkling-2-mini
- **LM Studio:** https://lmstudio.ai/models/thinkingmachines/inkling-2-mini
- **Use policy:** https://thinkingmachines.ai/model-acceptable-use-policy/
- **Measured speed:** https://onticpost.com/index/inkling-2-mini-m4-pro-48gb/
- **Maker:** https://thinkingmachines.ai
