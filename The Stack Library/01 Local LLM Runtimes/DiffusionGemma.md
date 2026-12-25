---
id: ATL008
type: Tool
title: "DiffusionGemma"
description: "Google's diffusion-based text generation model."
status: on-radar
tier: explore-later
tags: [model, diffusion, gemma, google, apache-2-0, speed, infill]
capabilities: [vision, tool-use, reasoning]
first-added: 2026-06-13
last-reviewed: 2026-11-10
---

# DiffusionGemma

**Status: on-radar - novel architecture worth understanding, but speed claims are NVIDIA-specific and quality is explicitly lower than standard Gemma 4.**

> Google's diffusion-based text generation model. Instead of generating one token at a time (autoregressive, "like a typewriter"), it generates whole blocks of text in parallel by starting from random placeholder tokens and refining over multiple passes - the same family of technique image diffusion models use. Apache 2.0, open weights on Hugging Face.

**The family.** One size: 26B A4B, a Mixture of Experts with 25.2B total and 3.8B active parameters, released as an instruction-tuned model. Google publishes no quantized build of its own. Hugging Face lists 43 quantized builds by others, including 16 MLX and 11 GGUF (per https://huggingface.co/google/diffusiongemma-26B-A4B-it and the Hugging Face API, checked 2026-12-24).

**Capabilities.** Vision · Tool use · Reasoning (text, image and video in, text out; function calling; a thinking mode, per the model card, checked 2026-12-24).

## What it does for a business

**Use it for.** Fast drafting of short text, and filling in the middle of text or code, on your own computer. Once the weights are downloaded, nothing leaves the computer. Not tested by Line of Ten yet, so this is a watch item, not a recommendation.

**What it saves.** Published weights mean no per-use fee, but check the licence on the model page. Its speed and quality on everyday hardware are not measured yet, so what it saves is unknown.

**Your files.** The weights run on your own computer once downloaded, so documents need not leave it. Hosted versions on Google Cloud and NVIDIA send your prompts to them, so avoid those for private material.

---

## The core innovation

Autoregressive LLMs (every model in this Stack Library so far) produce text left-to-right, one token at a time, each token conditioned on all previous ones. DiffusionGemma instead:

1. Starts with "a canvas of random placeholder tokens"
2. Makes multiple refinement passes, "locking in correct tokens and using them as context clues to refine the rest"
3. Generates 256 tokens in parallel per forward pass

This is a genuinely different paradigm, and it unlocks things autoregressive models are bad at: **bi-directional context** (filling in the middle, not just continuing the end). Google demonstrated it on Sudoku - a task that needs reasoning in all directions at once.

## Specs

| Field | Value |
|---|---|
| Architecture | 26B Mixture of Experts (MoE) |
| Active params at inference | 3.8B |
| VRAM (quantized) | ~18 GB |
| Speed (NVIDIA) | up to 4x faster; 1000+ tok/s on H100, 700+ tok/s on RTX 5090 |
| License | Apache 2.0, open weights |
| Where | Hugging Face (immediate); also Google Cloud Model Garden, NVIDIA NIM |

## Runtime support

- **MLX** (this is the Apple Silicon path)
- vLLM (with Red Hat support)
- Hugging Face Transformers
- Unsloth, NVIDIA NeMo
- llama.cpp - "official support arriving soon" (so [[Ollama]] support follows once llama.cpp lands it). As of 2026-11-10 the llama.cpp pull request (ggml-org/llama.cpp#24423) is still a draft, Unsloth's GGUFs need that PR build, and there is no DiffusionGemma page in the Ollama library.

## Line of Ten verdict

Not tested by Line of Ten yet.

**The headline speed numbers are for NVIDIA.** Every benchmark Google published is NVIDIA (H100, RTX 5090/4090). On Apple Silicon it runs via [[MLX]], and you should expect a fraction of the advertised throughput. The "4x faster / 700 tok/s" is GPU-specific marketing, not a cross-platform promise.

**Two reasons to keep it on the radar anyway:**

1. **About 18 GB quantized**, the same footprint as a Gemma 4 Q4_K_M build. A computer that runs that build can run this one, just not at NVIDIA speeds.
2. **The use cases are real for coding and editing**: in-line editing, code infilling, rapid iteration, bi-directional context. Fill-in-the-middle is where autoregressive models are weakest; a model built for it could genuinely help coding agents such as [[Pi]] or opencode, even at lower speed on a Mac.

**The dealbreaker for most uses:** Google itself states *"DiffusionGemma's overall output quality is lower than standard Gemma 4. For applications that demand maximum quality, we recommend deploying standard Gemma 4."* This is a speed-over-quality tool. For writing where quality comes first, it is the wrong tool. For throwaway speed tasks (draft scaffolding, code infill, rapid iteration you will refine later) it could fit.

## What to check before you rely on it

1. Pull the weights from Hugging Face and run them via MLX on Apple Silicon, or on your own NVIDIA GPU
2. Measure the real throughput on your hardware, not the NVIDIA headline number. This is the whole question.
3. Test code infill specifically (the strongest use case) against standard Gemma 4 doing the same task
4. Decide whether "faster but lower quality" is ever the right call for your work. The honest answer might be no.

## Why this matters beyond the model itself

This is the first mainstream **diffusion language model** with open weights and a real runtime story. Even if this specific model is not the right tool for you, the architecture is a thread worth tracking. If diffusion LLMs mature, "fill in the middle at speed" becomes a standard capability and the autoregressive-only assumption across this Stack Library's coding tools gets revisited.

## Pairs with

- [[MLX]] - the Apple Silicon runtime that runs this on a Mac
- [[Ollama]] - once llama.cpp adds official support, Ollama gets it too
- [[Hugging Face]] - weight source
- [[Gemma 4]] - the standard model, and the quality baseline to compare against

## Resources

- Announcement: https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/
- Weights: https://huggingface.co/google/diffusiongemma-26B-A4B-it (MLX conversions under https://huggingface.co/mlx-community, e.g. diffusiongemma-26B-A4B-it-4bit)
- License: Apache 2.0
