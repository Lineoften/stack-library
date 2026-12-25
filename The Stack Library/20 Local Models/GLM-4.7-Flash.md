---
id: ATL138
type: Model
title: "GLM-4.7-Flash"
description: "Z.ai's 30B-A3B mixture-of-experts model for coding and agents, MIT licensed, and the one GLM model that runs on your own computer."
resource: https://huggingface.co/zai-org/GLM-4.7-Flash
name: GLM-4.7-Flash
homepage: https://z.ai/blog/glm-4.7
repo: https://huggingface.co/zai-org/GLM-4.7-Flash
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 32GB+ for Q4 (20.8 GB in use in a measured run; LM Studio lists 16GB minimum)
difficulty: 1
interface: Model weights (GGUF, MLX), run in LM Studio, Ollama or MLX
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, zai, glm, moe, coding, mit]
capabilities: [tool-use, reasoning]
---

# GLM-4.7-Flash

> **What it is.** A mixture-of-experts language model from Z.ai (Zhipu). It reads and writes text. Z.ai calls it "the strongest model in the 30B class" and aims it at coding and agent work.

**The family.** GLM-4.7-Flash comes in one size: 31.2B parameters stored, run as a 30B-A3B model, with 4 of 64 routed experts used for each token. It is the only current GLM model small enough for a normal computer. Its siblings are server-sized: GLM-4.7 (358.3B), GLM-5.3 (753.3B), GLM-5.3-Flash (321.3B) and GLM-5.4 (754.0B). Z.ai publishes the Flash model in BF16 only. Quantized builds come from others: LM Studio community GGUF and MLX 4, 6 and 8-bit; mlx-community MLX 4, 5, 6 and 8-bit plus mxfp4 and mxfp8; Unsloth GGUF, FP8 and NVFP4; and GGUF from ggml-org and bartowski. Ollama has q4_K_M, q8_0 and bf16 tags (per https://huggingface.co/api/models?author=zai-org&search=GLM, https://huggingface.co/api/models?author=lmstudio-community&search=GLM-4.7, https://huggingface.co/api/models?author=mlx-community&search=GLM-4.7, https://huggingface.co/api/models?author=unsloth&search=GLM-4.7 and https://ollama.com/library/glm-4.7-flash/tags, checked 2026-12-24).

**Capabilities.** Tool use · Reasoning (per https://lmstudio.ai/models/zai-org/glm-4.7-flash, checked 2026-12-24). No vision: it takes text only.

> **Why it exists.** Z.ai's big GLM models need a data centre. The Flash model keeps only about 3B parameters active per token, so it answers fast on a laptop or desktop while holding the knowledge of a 30B model.

---

## What it does for a business

**Use it for.** A private coding assistant on your own computer: writing and fixing code, reviewing a pull request, explaining a codebase, and running a local coding agent. It also handles general drafting and summaries. Nothing leaves your computer, so client code and private repos stay private.

**What it saves.** No per-token fees for coding work. It answered at 56.24 tokens a second on an Apple M4 Pro with 48 GB, measured by Onticpost.

**Your files.** The weights run on your computer. Prompts stay local unless the tool you run it in sends them out.

---

## The facts

From Z.ai's model card, its config file and the Hugging Face API (per https://huggingface.co/zai-org/GLM-4.7-Flash, https://huggingface.co/zai-org/GLM-4.7-Flash/blob/main/config.json and https://huggingface.co/api/models/zai-org/GLM-4.7-Flash, checked 2026-12-24):

| Model | Parameters | Context | Input |
|---|---|---|---|
| GLM-4.7-Flash (MoE) | 31.2B stored, about 3B active (30B-A3B) | 202,752 tokens in the config | Text |

- **Licence:** `mit`, not gated
- **Created on Hugging Face:** 2026-01-19
- **Languages:** English and Chinese
- **Context in practice:** LM Studio's page says 128K tokens; Ollama's tags say 198K (per https://lmstudio.ai/models/zai-org/glm-4.7-flash and https://ollama.com/library/glm-4.7-flash/tags, checked 2026-12-24).

Z.ai's card reports 59.2 on SWE-bench Verified and 79.5 on τ²-Bench. Those are the maker's numbers, not Line of Ten's.

---

## Stop here if…

- You have a computer with 16 GB of memory. The Q4_K_M file alone is 19 GB on Ollama. Use [[Nemotron]] Bolt E4B or [[MiMo]] 9B instead.
- You need image input. GLM-4.7-Flash is text only.
- You want short, quick replies with a small output limit. It thinks first, and a small limit returns an empty answer.

---

## Try it in 60 seconds

```bash
# Ollama: the Q4_K_M build (19 GB download)
ollama run glm-4.7-flash:q4_K_M
```

Tags and sizes per https://ollama.com/library/glm-4.7-flash/tags, checked 2026-12-24. The q8_0 tag is 32 GB and suits a computer with 48 GB or more.

In LM Studio, search for `zai-org/glm-4.7-flash`, or from the terminal:

```bash
lms get zai-org/glm-4.7-flash
lms ls                     # shows the model key
lms load zai-org/glm-4.7-flash --context-length 65536 --gpu max
lms chat zai-org/glm-4.7-flash
```

LM Studio lists minimum system memory as 16 GB, and its page offers the GGUF build and MLX 6-bit and 8-bit builds (per https://lmstudio.ai/models/zai-org/glm-4.7-flash, checked 2026-12-24). In a measured run the model used 20.8 GB, so plan on 32 GB.

---

## Where to get it

- **Z.ai's own weights:** `zai-org/GLM-4.7-Flash` (BF16)
- **LM Studio builds:** `lmstudio-community/GLM-4.7-Flash-GGUF`, `lmstudio-community/GLM-4.7-Flash-MLX-4bit`, `-MLX-6bit` and `-MLX-8bit`
- **MLX:** `mlx-community/GLM-4.7-Flash-4bit`, `-5bit`, `-6bit`, `-8bit`
- **GGUF:** `unsloth/GLM-4.7-Flash-GGUF`, `ggml-org/GLM-4.7-Flash-GGUF`, `bartowski/zai-org_GLM-4.7-Flash-GGUF`
- **Ollama:** `glm-4.7-flash`, with q4_K_M, q8_0 and bf16 tags

Repo names per the Hugging Face API searches above, checked 2026-12-24. Community repos also include abliterated and distilled variants; those are other people's changes, not Z.ai's model.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers.

| Model | Build | Tokens a second | Memory, GB | Source |
|---|---|---|---|---|
| GLM-4.7-Flash | Q4_K_M | 56.24 | 20.8 | https://onticpost.com/index/glm-4-7-flash-m4-pro-48gb/ |

It ran on LM Studio's llama.cpp Metal engine 2.47.0 with a 65,536-token context. The first token came after 0.23 seconds on a short prompt and after 10.5 seconds on a 3,657-token prompt. None of the 15 runs finished inside 600 tokens: the whole allowance went on thinking.

---

## Line of Ten verdict

A fast, capable coding model for a computer with 32 GB or more. On the same computer it was a little slower than Qwen 3.6 35B-A3B (62.5 tokens a second) and over four times quicker than the dense Gemma 4 31B or Qwen 3.8 27B.

Two things to know before you use it. First, it thinks before it answers, and the thinking is long. In testing, a 50-token limit gave an empty reply that looked like a hang in a coding tool; set the output limit to 8,192 tokens or more. Second, it can answer in Chinese when a prompt is short or unclear. A clear English system prompt keeps it in English.

It is text only. For coding with screenshots, pick a vision model such as [[Qwen]] or [[Inkling]].

---

## Pairs with

- [[Ollama]] - one command to pull and run it
- [[LM Studio]] - GGUF and MLX builds with a local server
- [[MLX]] - Apple Silicon builds
- [[opencode]], [[Pi]] or [[Hermes Agent]] - coding agents that can use it as their local model; set a large output limit
- [[Open WebUI]] or [[Jan]] - a chat window on top

---

## Closest alternatives

- **[[Flint]]** - a 40B-A2.5B coding model, faster on the same computer (71.47 tokens a second) but heavier (25.3 GB).
- **[[Qwen]]** - Qwen 3.6 35B-A3B, similar speed, with image input.
- **[[gpt-oss]]** - OpenAI's 20B, for a computer with 16 GB.

---

## Gotchas

- **Thinking eats the budget.** Short `max_tokens` limits return an empty answer. Give it 8,192 output tokens or more.
- **Chinese replies.** It can default to Chinese on short or unclear prompts. Write the system prompt in English.
- **Long prompts are slower to start.** It reads the whole prompt before writing. A 3,657-token prompt took 10.5 seconds to the first token on an Apple M4 Pro with 48 GB.
- **Licences differ across GLM.** GLM-4.7-Flash and GLM-5.3-Flash are `mit`. GLM-5.3 and GLM-5.4 are tagged `other`, with custom licences (per https://huggingface.co/api/models/zai-org/GLM-5.3 and https://huggingface.co/api/models/zai-org/GLM-5.4, checked 2026-12-24). Read each one before using those.
- **Community forks.** Ollama and Hugging Face list forks with "opencode", "abliterated" or "distill" in the name. They are not Z.ai's model. Prefer the official tag.

---

## Resources

- **Model card:** https://huggingface.co/zai-org/GLM-4.7-Flash
- **Technical blog:** https://z.ai/blog/glm-4.7
- **Ollama:** https://ollama.com/library/glm-4.7-flash
- **LM Studio:** https://lmstudio.ai/models/zai-org/glm-4.7-flash
- **Measured speed:** https://onticpost.com/index/glm-4-7-flash-m4-pro-48gb/
- **Maker:** https://z.ai
