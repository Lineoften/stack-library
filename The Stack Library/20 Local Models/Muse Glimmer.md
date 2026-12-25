---
id: ATL145
type: Model
title: "Muse Glimmer"
description: "Meta's open model line after Llama: Muse Glimmer 1.5 is a 30B dense vision model for local agents and coding, Apache 2.0."
resource: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
name: Muse Glimmer 1.5
homepage: https://huggingface.co/meta-models
repo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
license: Apache 2.0, plus Meta's Muse Glimmer Usage Policy
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 32GB+ (Ollama says "a 32 GB Mac"; LM Studio lists 17GB minimum; Meta's Q4_K GGUF is 17.4 GB plus a 1.9 GB drafter)
difficulty: 2
interface: Model weights (GGUF, MLX, INT4, NVFP4, ExecuTorch), run in Ollama, LM Studio, llama.cpp or Meta's muse-inference
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, meta, dense, vision, video, long-context, agents, coding]
capabilities: [vision, tool-use, reasoning]
---

# Muse Glimmer

> **What it is.** Meta's open model line after Llama, from Meta Superintelligence Labs. Muse Glimmer 1.5 is a 30B dense model with its own image encoder. It reads text, images and video and writes text, and Meta builds it for agents and coding on your own computer.

**The family.** One size in two versions: Muse Glimmer and Muse Glimmer 1.5, each 29.8B stored (about 29.6B by Meta's count, including a 1.8B vision encoder). Meta ships its own quantized builds of 1.5, trained by quantization-aware distillation: an INT4 Q4_K GGUF, an INT4 safetensors build and an NVFP4 build, each with a DFlash-2 drafter for faster decoding, plus ExecuTorch exports. Muse Glimmer 1.0 has Meta's own GGUF and ExecuTorch builds. Community builds include LM Studio community GGUF and MLX 4-bit, mlx-community MLX 4-bit, and GGUF from Unsloth, ggml-org and bartowski. Ollama has `muse-glimmer-1.5:30b` (q4_K, nvfp4, bf16) and `muse-glimmer:30b` (per https://huggingface.co/api/models?author=meta-models, https://huggingface.co/api/models?author=lmstudio-community&search=Muse-Glimmer, https://ollama.com/library/muse-glimmer-1.5/tags and https://ollama.com/library/muse-glimmer/tags, checked 2026-12-24). Meta's large sibling, Muse Spark Open 816B-A42B, is server-sized and carries a custom licence.

**Capabilities.** Vision · Tool use · Reasoning (per https://lmstudio.ai/models/meta/muse-glimmer-1.5, checked 2026-12-24).

> **Why it exists.** Meta wants an open model that runs agents on consumer hardware. Its card says Glimmer 1.5 gives "shorter reasoning traces with fewer tool calls" than the first version, and Meta ships 4-bit builds trained for local use (per https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B, checked 2026-12-24).

---

## What it does for a business

**Use it for.** A local agent that can see: working through screenshots and documents, filling forms, coding with images of a design, and long multi-step tool use, with a context of 1M tokens or more. Nothing leaves your computer, so client screens and files stay private.

**What it saves.** Cloud agent fees. Meta's own 4-bit file is 17.4 GB, so it fits a computer with 32 GB.

**Your files.** The weights run on your computer. Prompts, images and video stay local unless the tool you run it in sends them out.

---

## The facts

From Meta's model card and the Hugging Face API (per https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B and https://huggingface.co/api/models/meta-models/Muse-Glimmer-1.5-30B, checked 2026-12-24):

| Model | Parameters | Context | Input |
|---|---|---|---|
| Muse Glimmer 1.5 (dense) | about 29.6B, including a 1.8B vision encoder | 1M+ | Text, image, video |
| Muse Glimmer (dense) | 29.8B stored | 128K on Ollama | Text, image |

- **Licence:** `apache-2.0` on every Muse Glimmer repo, not gated; Meta's card also points to a Muse Glimmer Usage Policy
- **Created on Hugging Face:** Muse Glimmer 2026-08-09, Muse Glimmer 1.5 2026-12-10
- **Publisher:** the `meta-models` organisation, verified on Hugging Face as "Meta Inc." (per https://huggingface.co/api/organizations/meta-models/overview, checked 2026-12-24)
- **Knowledge cutoff:** 2026-02-28
- **Reasoning settings:** low, medium, high and xhigh

Meta reports 74.1% on DeepSWE v1.1 at xhigh effort. Those are the maker's numbers, not Line of Ten's.

---

## Stop here if…

- You have a computer with 16 GB of memory. Ollama's 4-bit tag is 19 GB.
- You need a model Line of Ten has tested. This one has not been tested yet.
- You want a runtime with full support today. Meta's card says native 1.5 support has not yet landed in upstream engines, and links draft changes for llama.cpp and SGLang.

---

## Try it in 60 seconds

```bash
# Ollama: Muse Glimmer 1.5 30B (19 GB download)
ollama run muse-glimmer-1.5:30b
```

Tags and sizes per https://ollama.com/library/muse-glimmer-1.5/tags, checked 2026-12-24. Ollama describes it as running "on a single 24 GB GPU or a 32 GB Mac".

In LM Studio, search for `meta/muse-glimmer-1.5`, or from the terminal:

```bash
lms get meta/muse-glimmer-1.5
lms ls                     # shows the model key
```

LM Studio lists minimum system memory as 17 GB (per https://lmstudio.ai/models/meta/muse-glimmer-1.5, checked 2026-12-24). Meta's own server, muse-inference, installs with `uv pip install muse-inference`, then `muse-inference pull glimmer_1_5` and `muse-inference serve` (per Meta's card).

---

## Where to get it

- **Meta's own weights:** `meta-models/Muse-Glimmer-1.5-30B` (BF16, 59.6 GB)
- **Meta's quantized builds:** `meta-models/Muse-Glimmer-1.5-30B-GGUF` (Q4_K, mmproj and DFlash drafter in one repo), `-INT4`, `-NVFP4`, `-ExecuTorch`, and `-assistant` drafter repos
- **LM Studio builds:** `lmstudio-community/Muse-Glimmer-1.5-30B-GGUF`, `lmstudio-community/Muse-Glimmer-1.5-30B-MLX-4bit`
- **MLX:** `mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit`
- **GGUF:** `unsloth/Muse-Glimmer-1.5-30B-GGUF`, `ggml-org/Muse-Glimmer-1.5-30B-GGUF`, `bartowski/Muse-Glimmer-1.5-30B-GGUF`
- **Ollama:** `muse-glimmer-1.5`, tag `30b`

Repo names and sizes per the Hugging Face API searches above and Meta's getting started guide (https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md), checked 2026-12-24.

---

## How fast it runs

Not measured. Onticpost has not published a measurement of Muse Glimmer.

---

## Line of Ten verdict

Not tested by Line of Ten yet. On paper it is one of the most interesting open models for a computer with 32 GB: Meta's own 4-bit builds, image and video input, a 1M-token context, and an Apache 2.0 licence.

What to watch. It is a dense 30B model, so expect it to be slower per token than the mixture-of-experts models on these cards; the dense Gemma 4 31B and Qwen 3.8 27B ran at 10 to 12 tokens a second on an Apple M4 Pro with 48 GB. Meta's DFlash-2 drafter is meant to close part of that gap. Runtime support for 1.5 is still settling, and the usage policy adds rules on top of the licence. Meta's benchmark lead over Qwen and Inkling is the maker's claim.

---

## Pairs with

- [[Ollama]] - `ollama run muse-glimmer-1.5:30b`
- [[LM Studio]] - GGUF and MLX builds
- [[MLX]] - Apple Silicon builds
- [[Hermes Agent]] or [[OpenClaw]] - LM Studio's Muse Glimmer page says the model is designed to work with agent setups such as these (per https://lmstudio.ai/models/muse-glimmer, checked 2026-12-24)
- [[Open WebUI]] or [[Jan]] - a chat window that takes images

---

## Closest alternatives

- **[[Inkling]]** - Inkling 2 Mini, a 26B vision model with a 1M-token context, tested on the same kind of computer (29.79 tokens a second).
- **[[Gemma 4]]** - 31B QAT, Google's dense model with its own 4-bit build.
- **[[Qwen]]** - Qwen 3.8 27B dense or Qwen 4 35B-A3B, both with image input.

---

## Gotchas

- **Usage policy.** Meta's card says it must not be used in ways prohibited by the Apache 2.0 terms "or the Muse Glimmer 1.5 Usage Policy". The policy lists prohibited uses and says the model is not intended for anyone under 18 (per https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/USAGE_POLICY.md, checked 2026-12-24).
- **Two files for images, three with the drafter.** Meta's GGUF repo holds the model, an mmproj file for images and a DFlash drafter. Keep the mmproj file for image input.
- **Video needs ffmpeg.** Meta's guide says video input needs `ffmpeg` and `ffprobe` on your PATH.
- **Muse Spark Open is a different licence.** The 816B sibling is tagged `other` (per https://huggingface.co/api/models?author=meta-models, checked 2026-12-24). Do not assume its terms match Glimmer's.

---

## Resources

- **Model card:** https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- **Getting started:** https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- **GGUF (Meta):** https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- **muse-inference:** https://github.com/meta-models/muse-inference
- **Ollama:** https://ollama.com/library/muse-glimmer-1.5
- **LM Studio:** https://lmstudio.ai/models/meta/muse-glimmer-1.5
- **Maker:** https://huggingface.co/meta-models
