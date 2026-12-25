---
id: ATL108
type: Model
title: "SeedVR2"
description: "ByteDance Seed's open-weight restoration model that enlarges a picture or video and restores detail in one step."
resource: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
name: SeedVR2
homepage: https://iceclear.github.io/projects/seedvr2/
repo: https://github.com/ByteDance-Seed/SeedVR
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (Apple Silicon, NVIDIA or AMD)
ram: the 3B fp16 model is 6.8 GB plus a 0.5 GB VAE; ran on an Apple M4 Pro with 48 GB
difficulty: 3
interface: Model weights (safetensors, GGUF), run in ComfyUI (native nodes) or the SeedVR code
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, upscaler, restoration, image, video, comfyui]
capabilities: []
---

# SeedVR2

> **What it is.** ByteDance Seed's open-weight restoration model. It enlarges a picture or a video and restores detail such as skin, hair and cloth, in one step.

**The family.** Two sizes, 3B and 7B, plus a 7B "sharp" version, all Apache 2.0 and not gated. ByteDance's own files are `.pth`: 13.6 GB for the 3B and 33.0 GB for each 7B. Quantized builds: Comfy-Org has fp16, fp8, int8, mxfp8 and nvfp4 files for all three (the 3B from 6.8 GB in fp16 down to 2.0 GB in nvfp4); numz has fp16 and fp8 files; GGUF builds come from the community, for example `cmeka/SeedVR2-GGUF` (per https://huggingface.co/api/models?search=seedvr2, https://huggingface.co/api/models/Comfy-Org/SeedVR2 and https://huggingface.co/api/models/numz/SeedVR2_comfyUI, checked 2026-12-24). The first SeedVR (3B and 7B) is a separate, earlier model.

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is an upscaling model: a picture or video in, a larger, restored one out.

> **Why it exists.** Most upscalers either blur or invent texture that looks painted. SeedVR2 is a diffusion model trained to restore real detail, and its paper's title promises "One-Step Video Restoration", so it needs a single pass instead of many (per https://huggingface.co/ByteDance-Seed/SeedVR2-3B, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Enlarging generated pictures to website and print size, rescuing small product photos, and sharpening old footage. Client photos and unreleased products stay on your computer.

**What it saves.** Apache 2.0, so commercial use is allowed with no per-image fee. It replaces a paid upscaling service.

**Your files.** It runs locally in ComfyUI. Only the model download needs the internet.

---

## The sizes

| Model | Maker's file | ComfyUI fp16 | Smallest ComfyUI build |
|---|---|---|---|
| SeedVR2 3B | 13.6 GB | 6.8 GB | 2.0 GB (nvfp4) |
| SeedVR2 7B | 33.0 GB | 16.5 GB | 4.8 GB (nvfp4) |
| SeedVR2 7B sharp | 33.0 GB | 16.5 GB | 4.8 GB (nvfp4) |

All use a VAE of about 0.5 GB. Sizes per the Hugging Face API, checked 2026-12-24.

---

## Stop here if…

- You need it to fix lettering. Gibberish text in a picture stays gibberish.
- You want to change what is in the picture. It restores and enlarges; it does not edit. Use [[Qwen-Image-Edit]] for that.
- You have only a compressed copy of the picture. Start from the lossless original, or it enlarges the compression damage too.

---

## Try it in 60 seconds

ComfyUI has supported SeedVR2 natively since v0.28.0 (July 2026), per the custom node's own README (https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler, checked 2026-12-24). Update [[ComfyUI]], open the Template Library and search for SeedVR2. The image template `utility_seedvr2_3b_int8_upscale_image` uses the native nodes. The models are on https://huggingface.co/Comfy-Org/SeedVR2. ComfyUI's guide is https://docs.comfy.org/tutorials/utility/seedvr2.

---

## Where to get it

- **Maker:** `ByteDance-Seed/SeedVR2-3B`, `ByteDance-Seed/SeedVR2-7B` (code at https://github.com/ByteDance-Seed/SeedVR, Apache 2.0)
- **ComfyUI native files:** `Comfy-Org/SeedVR2`
- **Custom-node files:** `numz/SeedVR2_comfyUI` (for the older ComfyUI-SeedVR2_VideoUpscaler node)
- **GGUF:** `cmeka/SeedVR2-GGUF` and others

---

## How fast it runs

About 80 seconds a picture at 2x on an Apple M4 Pro with 48 GB, with the 3B fp16 model through the ComfyUI-SeedVR2_VideoUpscaler custom node, VAE tiling at 768 and `lab` colour correction.

---

## Line of Ten verdict

We recommend it as the last step for finished pictures. It enlarges a picture to twice its size and restores skin, hair and cloth well, without the painted look of older upscalers. The 3B model is enough for pictures and fits easily on a computer with 48 GB.

Our tests used the numz custom node. That node is no longer maintained: its last release is 2.5.24, and its README points to ComfyUI's native nodes. New setups should use the native templates.

Upscale from the lossless original, check faces and hands at full size afterwards, and fix lettering by hand.

---

## Pairs with

- [[ComfyUI]] - the app it runs in
- [[Z-Image Turbo]] and [[FLUX.2 klein 4B]] - make the picture it enlarges
- [[rembg]] - cut the subject out after enlarging

---

## Closest alternatives

- **Real-ESRGAN** - an older upscaler that is widely supported. Not tested by Line of Ten yet. [Homepage](https://github.com/xinntao/Real-ESRGAN)
- **SeedVR (first version)** - the same maker's earlier model, 3B and 7B. Not tested by Line of Ten yet.

---

## Gotchas

- **The custom node is retired.** ComfyUI-SeedVR2_VideoUpscaler by numz is no longer maintained. Older "Image Upscale: SeedVR2" templates still use it; the new 3B and 7B int8 templates use the native nodes.
- **Lettering is not fixed.** It restores faces, hair and cloth, but gibberish text stays gibberish.
- **On a Mac, set `PYTORCH_ENABLE_MPS_FALLBACK=1`** before starting ComfyUI if a node fails with an operation missing on MPS.
- **Tile the VAE on big pictures.** Tiled encode and decode keep memory in check at large sizes.
- **Start from the original.** A compressed web copy gives a worse result.

---

## Resources

- **Model card (3B):** https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- **Model card (7B):** https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- **Code:** https://github.com/ByteDance-Seed/SeedVR
- **Paper:** http://arxiv.org/abs/2506.05301
- **ComfyUI guide:** https://docs.comfy.org/tutorials/utility/seedvr2
- **ComfyUI files:** https://huggingface.co/Comfy-Org/SeedVR2
