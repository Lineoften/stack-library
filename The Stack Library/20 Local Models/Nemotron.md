---
id: ATL139
type: Model
title: "Nemotron"
description: "NVIDIA's open Nemotron 3.5 models, from the small Bolt E4B that fits a 16 GB computer to server-sized vision models."
resource: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
name: Nemotron 3.5
homepage: https://research.nvidia.com/labs/nemotron/
repo: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
license: OpenMDW-1.1 (NVIDIA says commercial or non-commercial use is allowed)
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 16GB is enough for Bolt E4B (7.5 GB in use in a measured run); 32GB+ for Lightning 30B-A3B
difficulty: 1
interface: Model weights (GGUF, MLX), run in LM Studio, Ollama or MLX
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, nvidia, nemotron, small-memory, voice, moe]
capabilities: [tool-use, reasoning]
---

# Nemotron

> **What it is.** NVIDIA's family of open models. This card covers the Nemotron 3.5 chat models, and mainly Bolt E4B: a small model NVIDIA post-trained from Google's Gemma 4 E4B for fast local voice and device assistants.

**The family.** Five Nemotron 3.5 chat models: Bolt E2B (5.1B stored), Bolt E4B (8.0B stored, about 4B effective), Lightning 30B-A3B (31.6B, 3B active), Bolt 74B-A9B (74.9B) and Super-VL 120B-A12B (124.5B). NVIDIA publishes its own quantized builds for all five: a Q4_K_M GGUF for Bolt E2B ("2GB") and Bolt E4B ("4GB"), a "24GB" build and GGUF of Bolt 74B-A9B, and NVFP4 builds of Lightning and Super-VL, plus DFlash drafters for speculative decoding. Community builds cover every size: LM Studio community GGUF and MLX 4 and 8-bit for Bolt E4B, mlx-community MLX for Lightning and Bolt E4B, and GGUF from Unsloth, ggml-org and bartowski. Ollama has `nemotron-3.5-bolt` (e2b, e4b and 74b-a9b, with q4_K_M, q8_0, bf16, mxfp8 and nvfp4 tags) and `nemotron-3.5-lightning` (per https://huggingface.co/api/models?author=nvidia&search=Nemotron-3.5, https://huggingface.co/api/models?author=lmstudio-community&search=Nemotron-3.5, https://ollama.com/library/nemotron-3.5-bolt/tags and https://ollama.com/library/nemotron-3.5-lightning/tags, checked 2026-12-24). NVIDIA also ships Nemotron 3.5 speech, embedding, rerank, safety and decision models; they are not chat models and this card leaves them out.

**Capabilities.** Tool use · Reasoning for Bolt E4B (per https://lmstudio.ai/models/nvidia/nemotron-3.5-bolt-e4b, checked 2026-12-24). LM Studio tags Lightning the same (per https://lmstudio.ai/models/nvidia/nemotron-3.5-lightning, checked 2026-12-24). Bolt 74B-A9B and Super-VL take images (per https://huggingface.co/api/models/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16, checked 2026-12-24).

> **Why it exists.** NVIDIA wants open models that answer fast with little memory, so an agent or voice assistant can run beside other apps. Bolt E4B is built for "low-memory, low-TTFT operation" (time to first token), in NVIDIA's words.

---

## What it does for a business

**Use it for.** A small, quick assistant on your own computer: a voice or chat front desk, short replies, tool calls, form filling and structured output. Bolt E4B has a conversational mode for brief, spoken-style replies. It leaves most of the memory free for other apps. Nothing leaves your computer, so customer details stay private.

**What it saves.** Memory and waiting. Bolt E4B answered at 52.09 tokens a second in 7.5 GB on an Apple M4 Pro with 48 GB, measured by Onticpost, and the first token came after 0.21 seconds.

**Your files.** The weights run on your computer. Prompts stay local unless the tool you run it in sends them out.

---

## The sizes

From NVIDIA's model cards and the Hugging Face API (per https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 and https://huggingface.co/api/models?author=nvidia&search=Nemotron-3.5, checked 2026-12-24):

| Model | Parameters | Context | Input |
|---|---|---|---|
| Bolt E2B | 5.1B stored | 128K on Ollama | Text |
| Bolt E4B | 8.0B stored, about 4B effective | 64K in, 64K out (NVIDIA's card) | Text |
| Lightning 30B-A3B (MoE) | 31.6B total, 3B active | 1M on Ollama | Text |
| Bolt 74B-A9B (MoE) | 74.9B total, 9B active | 256K on Ollama | Text, image |
| Super-VL 120B-A12B (MoE) | 124.5B total, 12B active | not checked | Text, image |

Bolt E2B and E4B are post-trained from Gemma 4 E2B and E4B. Contexts marked "on Ollama" are from https://ollama.com/library/nemotron-3.5-bolt/tags and https://ollama.com/library/nemotron-3.5-lightning/tags, checked 2026-12-24. None of the repos is gated.

---

## Stop here if…

- You want the best answers for hard work. Bolt E4B is a small model built for speed. For careful writing or coding on 32 GB or more, look at [[Gemma 4]] or [[Qwen]].
- You need image input on a small model. NVIDIA's card lists Bolt E4B as text in, text out.
- You need a standard open source licence. OpenMDW-1.1 is NVIDIA's own model licence, not Apache or MIT. Read it first: https://openmdw.ai/license/1-1/

---

## Try it in 60 seconds

```bash
# Ollama: Bolt E4B (7.2 to 7.9 GB download)
ollama run nemotron-3.5-bolt:e4b

# or the smaller E2B (4.0 to 4.1 GB)
ollama run nemotron-3.5-bolt:e2b
```

Tags and sizes per https://ollama.com/library/nemotron-3.5-bolt/tags, checked 2026-12-24. Note that the plain `nemotron-3.5-bolt` (latest) tag is the 74B-A9B model, a 25 GB download. Name the size.

In LM Studio, search for `nvidia/nemotron-3.5-bolt-e4b`, or from the terminal:

```bash
lms get nvidia/nemotron-3.5-bolt-e4b
lms ls                     # shows the model key
lms load nvidia-nemotron-3.5-bolt-e4b-4gb --context-length 65536 --gpu max
lms chat nvidia-nemotron-3.5-bolt-e4b-4gb
```

LM Studio lists minimum system memory as 5 GB for Bolt E4B and 21 GB for Lightning (per https://lmstudio.ai/models/nvidia/nemotron-3.5-bolt-e4b and https://lmstudio.ai/models/nvidia/nemotron-3.5-lightning, checked 2026-12-24). Check the key `lms ls` prints; the one above is the key from the measured run.

---

## Where to get it

- **NVIDIA's own weights:** `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`
- **NVIDIA's quantized builds:** `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB` (Q4_K_M GGUF), `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB`, `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF`, `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4`
- **LM Studio builds:** `lmstudio-community/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF`, `-MLX-4bit` and `-MLX-8bit`, and `lmstudio-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF`
- **MLX:** `mlx-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-4bit`, `mlx-community/NVIDIA-Nemotron-3.5-Bolt-E4B-OptiQ-4bit`
- **Ollama:** `nemotron-3.5-bolt` (e2b, e4b, 74b-a9b) and `nemotron-3.5-lightning` (30b-a3b), with `-mlx` tags

Repo names per the Hugging Face API searches above, checked 2026-12-24.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers.

| Model | Build | Tokens a second | Memory, GB | Source |
|---|---|---|---|---|
| Nemotron 3.5 Bolt E4B | Q4_K_M (NVIDIA's 4GB build) | 52.09 | 7.5 | https://onticpost.com/index/nemotron-3-5-bolt-e4b-m4-pro-48gb/ |

It ran on LM Studio's llama.cpp Metal engine 2.47.0 with a 65,536-token context. Seven of the 15 runs finished inside 600 tokens; in the other eight the limit cut the answer off. The first token came after 0.21 seconds on a short prompt and after 7.1 seconds on a 3,804-token prompt. Lightning, Bolt 74B-A9B and Super-VL have not been measured.

---

## Line of Ten verdict

Bolt E4B is a strong pick for a fast, small assistant. It answered at over 50 tokens a second in 7.5 GB, so it fits a 16 GB computer with room to spare, and it started answering in a fifth of a second. That suits voice and chat front ends, where waiting is what people notice.

It thinks less than most of the bigger models tested here: about half its runs finished inside 600 tokens, where Gemma 4 and GLM-4.7-Flash finished none. Still, give it 1,500 output tokens or more, or turn thinking off for short replies.

It is a small model. Use it for quick replies, routing and tool calls, and hand careful writing or hard coding to a bigger model.

---

## Pairs with

- [[Ollama]] - `ollama run nemotron-3.5-bolt:e4b`
- [[LM Studio]] - NVIDIA's own 4GB GGUF through the staff page
- [[MLX]] - Apple Silicon builds
- [[Hermes Agent]] or [[OpenClaw]] - agents that can use a fast local model
- [[Open WebUI]] or [[Jan]] - a chat window on top

---

## Closest alternatives

- **[[Gemma 4]]** - E4B is the model Bolt E4B is built from, with image and audio input.
- **[[MiMo]]** - a 9B model with image input that also fits 16 GB, but slower (24.34 tokens a second).
- **[[K2 Horizon]]** - the 0.9B is far faster and smaller, for very light work.

---

## Gotchas

- **The plain tag is the big model.** `ollama run nemotron-3.5-bolt` pulls the 74B-A9B (25 GB). Use `:e4b` or `:e2b`.
- **Image input is unclear on E4B.** NVIDIA's card says text in, text out, and LM Studio does not tag it for vision. Ollama's e4b tag lists "Text, Image" input, and NVIDIA's 4GB repo ships an mmproj file. Test image input before you rely on it.
- **Two licences in the chain.** NVIDIA's card says use is governed by OpenMDW-1.1, and that the Gemma 4 model it was post-trained from is governed by Apache 2.0. Hugging Face tags NVIDIA's repos `other`; ggml-org's GGUF repo of Bolt E4B is tagged `apache-2.0` (per https://huggingface.co/api/models?author=ggml-org&search=Nemotron-3.5, checked 2026-12-24). Go by NVIDIA's card.
- **The BF16 repo is for training.** NVIDIA says the BF16 release is "intended primarily for customization and post-training". For running it, use the 4GB GGUF or a community build.

---

## Resources

- **Model card (Bolt E4B BF16):** https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- **Model card (Bolt E4B 4GB GGUF):** https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- **Model card (Lightning 30B-A3B):** https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- **Technical blog:** https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- **Ollama:** https://ollama.com/library/nemotron-3.5-bolt
- **LM Studio:** https://lmstudio.ai/models/nvidia/nemotron-3.5-bolt-e4b
- **Licence:** https://openmdw.ai/license/1-1/
- **Measured speed:** https://onticpost.com/index/nemotron-3-5-bolt-e4b-m4-pro-48gb/
- **Maker:** https://research.nvidia.com/labs/nemotron/
