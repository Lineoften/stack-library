---
id: ATL111
type: Model
title: "FLUX.1 Schnell"
description: "Black Forest Labs' 12B open-weight image model, distilled for pictures in a few steps, and the only FLUX.1 model under Apache 2.0."
resource: https://huggingface.co/black-forest-labs/FLUX.1-schnell
name: FLUX.1 Schnell
homepage: https://bfl.ai
repo: https://huggingface.co/black-forest-labs/FLUX.1-schnell
license: Apache 2.0 (Schnell only; FLUX.1 dev and its tools are under the FLUX.1 dev non-commercial licence)
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (Apple Silicon, NVIDIA or AMD)
ram: the fp8 ComfyUI checkpoint is 17.2 GB; GGUF builds start at 4.0 GB
difficulty: 3
interface: Model weights (safetensors, GGUF, ONNX), run in ComfyUI or Diffusers
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, image-gen, text-to-image, comfyui, flux]
capabilities: []
---

# FLUX.1 Schnell

> **What it is.** Black Forest Labs' fast FLUX.1 image model. It turns a text prompt into a picture in a few steps.

**The family.** FLUX.1 open models are all one size, about 12B parameters (11.89B for Schnell per the Hugging Face API). Schnell is the fast, distilled model and **the only one under Apache 2.0**. FLUX.1 dev, Kontext dev (editing), Krea dev, Fill dev and the Canny, Depth and Redux tools are under the FLUX.1 dev non-commercial licence. Quantized builds of Schnell: Comfy-Org's fp8 checkpoint (17.24 GB, a single checkpoint for ComfyUI's Load Checkpoint node) and full file (23.78 GB); city96 GGUF in 10 levels from Q2_K (4.01 GB) to Q8_0 (12.69 GB), plus F16; unsloth, leejet and second-state GGUF builds; and Black Forest Labs' own ONNX build (per https://huggingface.co/api/models?author=black-forest-labs&search=FLUX.1, https://huggingface.co/api/models/Comfy-Org/Flux-1-Schnell and https://huggingface.co/api/models/city96/FLUX.1-schnell-gguf, checked 2026-12-24).

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is a text-to-image model: text in, a picture out.

> **Why it exists.** When FLUX.1 came out in 2024, Black Forest Labs released the strong dev model under a non-commercial licence and Schnell, a distilled model that needs only a few steps, under Apache 2.0. Schnell gave businesses a FLUX model they could use for paid work.

---

## What it does for a business

**Use it for.** Featured images, article headers, thumbnails and social cards, in a house style you set once in a workflow. Drafts and brand files stay on your computer.

**What it saves.** Apache 2.0, so commercial use is allowed with no per-picture fee.

**Your files.** It runs locally. You need a free Hugging Face account to accept the gate on the maker's repo; Comfy-Org's and city96's copies are not gated.

---

## The sizes

| Model | Parameters | Licence | Gated |
|---|---|---|---|
| FLUX.1 Schnell | 11.89B | Apache 2.0 | Yes (accept on Hugging Face) |
| FLUX.1 dev | 11.90B | FLUX.1 dev non-commercial | Yes |
| FLUX.1 Kontext dev | 11.90B | FLUX.1 dev non-commercial | Yes |
| FLUX.1 Krea dev | 11.90B | FLUX.1 dev non-commercial | Yes |

Per the Hugging Face API, checked 2026-12-24.

---

## Stop here if…

- You want the newest quality. [[Z-Image Turbo]] and [[FLUX.2 klein 4B]] are newer, smaller and also Apache 2.0.
- You want to edit a picture from a reference. Schnell is text-to-image only. FLUX.1 Kontext dev edits but is non-commercial; [[FLUX.2 klein 4B]] edits under Apache 2.0.
- You have 16 GB of memory and want the fp8 checkpoint. It is 17.2 GB. Use a GGUF build.

---

## Try it in 60 seconds

In [[ComfyUI]], download `flux1-schnell-fp8.safetensors` (17.24 GB) from https://huggingface.co/Comfy-Org/Flux-1-Schnell into `ComfyUI/models/checkpoints`, then open the `flux_schnell` template from the Template Library (per https://github.com/Comfy-Org/workflow_templates, checked 2026-12-24). The checkpoint loads with the regular Load Checkpoint node; set CFG to 1.0 (per https://comfyanonymous.github.io/ComfyUI_examples/flux/, checked 2026-12-24).

Settings that worked in testing: 4 steps, CFG 1.0, sampler `euler`, scheduler `simple`, at 1024 by 512 for a featured image or 1280 by 720 for a thumbnail.

---

## Where to get it

- **Maker:** `black-forest-labs/FLUX.1-schnell` (gated; Diffusers files plus `flux1-schnell.safetensors` and `ae.safetensors`)
- **ComfyUI checkpoint:** `Comfy-Org/Flux-1-Schnell`
- **GGUF:** `city96/FLUX.1-schnell-gguf`, `unsloth/FLUX.1-schnell-GGUF`, `leejet/FLUX.1-schnell-gguf`. Load GGUF files with the ComfyUI-GGUF nodes (see [[Qwen-Image-Edit]]).
- **ONNX:** `black-forest-labs/FLUX.1-schnell-onnx`

---

## Line of Ten verdict

We tested it, and it does the job for featured images and thumbnails. A saved workflow at 4 steps with a fixed style line in the prompt gave consistent pictures, and text was added afterwards as an overlay.

It has been overtaken. [[Z-Image Turbo]] gives more photo-real pictures and [[FLUX.2 klein 4B]] is smaller and can edit, and both are Apache 2.0. Choose Schnell when you already have a FLUX.1 workflow, or need a model that almost every tool supports.

Do not mix it up with FLUX.1 dev, which is not licensed for commercial work.

---

## Pairs with

- [[ComfyUI]] - the app it runs in
- [[SeedVR2]] - enlarges the finished picture
- [[rembg]] - cuts the subject out
- [[Fooocus]] - a simpler app, though its README says it supports no new models

---

## Closest alternatives

- **[[Z-Image Turbo]]** - 6B, Apache 2.0, 8 steps, photo-real.
- **[[FLUX.2 klein 4B]]** - 4B, Apache 2.0, generation and editing.
- **SDXL** - older and lighter, widely supported. [HF](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0)

---

## Gotchas

- **Only Schnell is Apache 2.0.** Every other FLUX.1 open model is under the FLUX.1 dev non-commercial licence.
- **The maker's repo is gated.** Accept the terms on Hugging Face first, or use Comfy-Org's copy.
- **The first picture is slow.** Loading a 17 GB checkpoint takes time; later pictures are faster.
- **Text in pictures is unreliable.** Add headlines as an overlay afterwards.
- **Checkpoint or split files.** The Comfy-Org fp8 file is a full checkpoint for `models/checkpoints`. The maker's `flux1-schnell.safetensors` is the model only and needs its own text encoders and VAE.

---

## Resources

- **Model card:** https://huggingface.co/black-forest-labs/FLUX.1-schnell
- **ComfyUI checkpoint:** https://huggingface.co/Comfy-Org/Flux-1-Schnell
- **GGUF builds:** https://huggingface.co/city96/FLUX.1-schnell-gguf
- **Code:** https://github.com/black-forest-labs/flux
- **ComfyUI examples:** https://comfyanonymous.github.io/ComfyUI_examples/flux/
