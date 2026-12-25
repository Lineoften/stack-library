---
id: ATL107
type: Model
title: "Z-Image Turbo"
description: "Tongyi-MAI's 6B open-weight image model, distilled to make a photo-real picture in 8 steps."
resource: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
name: Z-Image Turbo
homepage: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
repo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (the maker says it fits 16GB VRAM; Apple Silicon works through ComfyUI)
ram: the bf16 files total about 21 GB (model 12.3 GB, text encoder 8 GB, VAE 0.3 GB); GGUF and fp8 builds need less; ran on an Apple M4 Pro with 48 GB
difficulty: 3
interface: Model weights (safetensors, GGUF), run in ComfyUI or Diffusers
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, image-gen, text-to-image, comfyui, fast]
capabilities: []
---

# Z-Image Turbo

> **What it is.** Tongyi-MAI's open-weight image model. It turns a text prompt into a photo-real picture in 8 steps.

**The family.** Z-Image is one size, 6B parameters (6.15B per the Hugging Face API). Two versions are out: Z-Image Turbo (November 2025, 8 steps) and the Z-Image base model (January 2026, 50 steps, for fine-tuning). The maker's card lists Z-Image-Omni-Base and Z-Image-Edit as still to be released. Quantized builds of Turbo: Comfy-Org's bf16, int8 and nvfp4 files, plus fp8 and fp4 text encoders; unsloth GGUF in 13 levels from Q2_K (2.3 GB) to Q8_0 (7.2 GB), plus BF16 and F16; unsloth FP8 and INT8; and MLX 4-bit and 8-bit builds from mflux-community (per https://huggingface.co/api/models?search=z-image-turbo, https://huggingface.co/api/models/Comfy-Org/Z-Image-Turbo and https://huggingface.co/api/models/unsloth/Z-Image-Turbo-GGUF, checked 2026-12-24).

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is a text-to-image model: text in, a picture out.

> **Why it exists.** Good open image models used to need 30 to 50 steps and a big graphics card. Tongyi-MAI distilled its 6B model down to 8 steps, so pictures come quickly on ordinary hardware. The maker says it fits "16G VRAM consumer devices" and is strong at photo-real pictures and English and Chinese lettering (per https://huggingface.co/Tongyi-MAI/Z-Image-Turbo, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Website and article pictures, product scenes, portraits for a brand, social images and mockups, made on your own computer. Unreleased products and draft campaigns never leave your computer.

**What it saves.** Apache 2.0, so commercial use is allowed and there is no per-picture fee or credit plan.

**Your files.** The model runs locally in ComfyUI. Only the model download needs the internet.

---

## The sizes

| Version | Parameters | Steps | Licence | Status |
|---|---|---|---|---|
| Z-Image Turbo | 6B | 8 | Apache 2.0 | Released, not gated |
| Z-Image (base) | 6B | 50 | Apache 2.0 | Released, not gated |
| Z-Image-Omni-Base | 6B | 50 | | To be released |
| Z-Image-Edit | 6B | 50 | | To be released |

Per the maker's card and the Hugging Face API (https://huggingface.co/api/models/Tongyi-MAI/Z-Image-Turbo and https://huggingface.co/api/models/Tongyi-MAI/Z-Image, checked 2026-12-24).

---

## Stop here if…

- You have a computer with 16 GB of memory and want the full bf16 files. The model and text encoder alone are about 20 GB. Use a GGUF build, or try [[FLUX.2 klein 4B]].
- You need an exact count of objects in a picture. It does not count reliably (see Gotchas).
- You want to keep one person the same across many scenes. Use [[Qwen-Image-Edit]].

---

## Try it in 60 seconds

Z-Image Turbo runs in [[ComfyUI]]. With ComfyUI installed, download these files from https://huggingface.co/Comfy-Org/Z-Image-Turbo:

```
split_files/diffusion_models/z_image_turbo_bf16.safetensors  -> ComfyUI/models/diffusion_models  (12.3 GB)
split_files/text_encoders/qwen_3_4b.safetensors              -> ComfyUI/models/text_encoders     (8.0 GB)
split_files/vae/ae.safetensors                               -> ComfyUI/models/vae               (0.3 GB)
```

Sizes per https://huggingface.co/api/models/Comfy-Org/Z-Image-Turbo/tree/main, checked 2026-12-24. Restart ComfyUI, open the Z-Image Turbo template from the Template Library (`image_z_image_turbo` in https://github.com/Comfy-Org/workflow_templates, checked 2026-12-24), type a prompt and queue it. The file list matches https://comfyanonymous.github.io/ComfyUI_examples/z_image/.

Settings that worked well in testing: 8 steps, CFG 1.0, sampler `res_multistep`, scheduler `simple`, shift 3.0, at 1024 by 1024 or a wide size such as 1536 by 864.

---

## Where to get it

- **Maker:** `Tongyi-MAI/Z-Image-Turbo` (Diffusers format), `Tongyi-MAI/Z-Image` (base)
- **ComfyUI files:** `Comfy-Org/Z-Image-Turbo` (bf16, int8_convrot 6.2 GB, nvfp4 4.5 GB; text encoders bf16, fp8 and fp4)
- **GGUF:** `unsloth/Z-Image-Turbo-GGUF`, `leejet/Z-Image-Turbo-GGUF`, `jayn7/Z-Image-Turbo-GGUF`. Load GGUF files with the ComfyUI-GGUF nodes (see [[Qwen-Image-Edit]]).
- **MLX (Apple Silicon):** `mflux-community/z-image-turbo-mflux-q4`, `mflux-community/z-image-turbo-mflux-q8`

Repo names per https://huggingface.co/api/models?search=z-image-turbo, checked 2026-12-24.

---

## How fast it runs

About 100 seconds a picture on an Apple M4 Pro with 48 GB in ComfyUI, with no other large model loaded. With a large language model loaded in another app at the same time, one picture took 11 minutes.

---

## Line of Ten verdict

We recommend it as the everyday image model. It makes clean, photo-real pictures with natural skin and light, it is Apache 2.0, and 8 steps keep it quick enough to try several versions of a picture.

It has habits to plan around. It does not follow sizes or counts in the prompt: it drew an object too big in all ten tries, whatever the words said. Cut the object out and resize it, or lay the scene out first. Big laughs can look old and artificial; asking for a soft smile, relaxed eyes and even skin fixed that. For a finished picture at website size, enlarge it with [[SeedVR2]].

Close other large models before you generate. On a computer with shared memory, a language model sitting in memory made it about six times slower.

---

## Pairs with

- [[ComfyUI]] - the app it runs in
- [[SeedVR2]] - enlarges the finished picture
- [[rembg]] - cuts the subject out of the background
- [[Qwen-Image-Edit]] - edits a picture while keeping a person the same

---

## Closest alternatives

- **[[FLUX.2 klein 4B]]** - smaller and faster, Apache 2.0, and it can take a reference picture.
- **[[FLUX.1 Schnell]]** - the older 12B Apache 2.0 model, 4 steps.
- **Qwen-Image** - Alibaba's 20B image model, Apache 2.0. Not tested by Line of Ten yet. [HF](https://huggingface.co/Qwen/Qwen-Image)

---

## Gotchas

- **It cannot count.** Ask for exactly ten of anything and you will not get ten. Draw the count first, with a layout script or a 3D render, and repaint it image to image.
- **Sizes in the prompt are ignored.** "A small plane" can still come out large. Fix size in editing.
- **Pictures carry the workflow.** ComfyUI writes the prompt and settings into each PNG. Start ComfyUI with `--disable-metadata` if you publish the files.
- **Memory is shared on a Mac.** Unload language models in other apps before you generate.
- **The text encoder is large.** `qwen_3_4b` is 8 GB in bf16. The fp8 (5.6 GB) and fp4 (3.5 GB) versions save memory.

---

## Resources

- **Model card:** https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- **Base model:** https://huggingface.co/Tongyi-MAI/Z-Image
- **ComfyUI files:** https://huggingface.co/Comfy-Org/Z-Image-Turbo
- **GGUF builds:** https://huggingface.co/unsloth/Z-Image-Turbo-GGUF
- **Demo:** https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
