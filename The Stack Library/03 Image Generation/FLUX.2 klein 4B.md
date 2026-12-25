---
id: ATL110
type: Model
title: "FLUX.2 klein 4B"
description: "Black Forest Labs' smallest open FLUX.2 model: text-to-image and editing with reference pictures in one 4B model, under Apache 2.0."
resource: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
name: FLUX.2 klein 4B
homepage: https://bfl.ai
repo: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
license: Apache 2.0 (the 4B only; the 9B is under the FLUX Non-Commercial License)
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (the maker says about 13GB VRAM; Apple Silicon works through ComfyUI)
ram: the ComfyUI files total about 16 GB (model 7.75 GB, text encoder 8.0 GB, VAE 0.34 GB); fp8, fp4 and GGUF builds need less
difficulty: 3
interface: Model weights (safetensors, GGUF, MLX), run in ComfyUI or Diffusers
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, image-gen, image-editing, reference-image, comfyui, fast]
capabilities: []
---

# FLUX.2 klein 4B

> **What it is.** Black Forest Labs' smallest open FLUX.2 model. One 4B model makes pictures from text and edits pictures from one or more reference images.

**The family.** FLUX.2 klein comes in two sizes: 4B (3.88B per the Hugging Face API) and 9B (9.08B). Each comes as a fast distilled model and a "base" model for fine-tuning. **Only the 4B is Apache 2.0.** The 9B models are gated and under the FLUX Non-Commercial License. Quantized builds: Black Forest Labs' own fp8 (4.07 GB) and nvfp4 (2.46 GB) files for the 4B and 4B base, and fp8, nvfp4 and "kv" files for the 9B; unsloth GGUF of the 4B in 13 levels from Q2_K (1.83 GB) to Q8_0 (4.30 GB), plus BF16 and F16; and MLX builds from mflux-community (3, 4, 6 and 8-bit) and mlx-community (4-bit) (per https://huggingface.co/api/models?author=black-forest-labs&search=klein, https://huggingface.co/api/models/unsloth/FLUX.2-klein-4B-GGUF and https://huggingface.co/api/models?search=FLUX.2-klein-4B, checked 2026-12-24).

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is an image generation and editing model: text and pictures in, a picture out.

> **Why it exists.** Black Forest Labs wanted a FLUX.2 model fast enough for interactive work and small enough for a home computer. Its card calls klein its "fastest image models to date", says the 4B "fits in ~13GB VRAM", and puts generation and multi-reference editing in one model (per https://huggingface.co/black-forest-labs/FLUX.2-klein-4B, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Quick pictures for websites, title cards and social posts, and edits of an existing picture: a product in a new setting, a person in a new scene, a change of light or background. Reference photos of clients or unreleased products stay on your computer.

**What it saves.** The 4B is Apache 2.0, so commercial use is allowed with no per-picture fee. Be careful with the 9B, which is not.

**Your files.** The model runs locally. Only the model download needs the internet.

---

## The sizes

| Model | Parameters | Licence | Gated | Use |
|---|---|---|---|---|
| FLUX.2 klein 4B | 3.88B | Apache 2.0 | No | Fast generation and editing |
| FLUX.2 klein base 4B | 3.88B | Apache 2.0 | No | Fine-tuning |
| FLUX.2 klein 9B | 9.08B | FLUX Non-Commercial | Yes | Fast generation and editing |
| FLUX.2 klein base 9B | 9.08B | FLUX Non-Commercial | Yes | Fine-tuning |

Per the Hugging Face API, checked 2026-12-24.

---

## Stop here if…

- You plan to use the **9B** for paid work. It is under the FLUX Non-Commercial License. Stay with the 4B.
- You need one person to look exactly the same in very different scenes. klein drifts (see verdict). Use [[Qwen-Image-Edit]].
- You need readable lettering. The maker says text it draws "may be inaccurate or subject to distortion".

---

## Try it in 60 seconds

FLUX.2 klein runs in [[ComfyUI]]. Download from https://huggingface.co/Comfy-Org/Flux-2-Klein-4B:

```
split_files/diffusion_models/flux-2-klein-4b.safetensors -> ComfyUI/models/diffusion_models  (7.75 GB)
split_files/text_encoders/qwen_3_4b.safetensors          -> ComfyUI/models/text_encoders     (8.04 GB)
split_files/vae/flux2-vae.safetensors                    -> ComfyUI/models/vae               (0.34 GB)
```

Sizes per the Hugging Face API, checked 2026-12-24. The text encoder is the same `qwen_3_4b` file that [[Z-Image Turbo]] uses, so you may have it already; there is also a 3.85 GB fp4 version. Open the `image_flux2_klein_text_to_image` template, or one of the `image_flux2_klein_image_edit_4b` templates for editing (per https://github.com/Comfy-Org/workflow_templates, checked 2026-12-24). The maker's example uses 4 steps and guidance 1.0.

---

## Where to get it

- **Maker:** `black-forest-labs/FLUX.2-klein-4B`, `black-forest-labs/FLUX.2-klein-base-4B`, `black-forest-labs/FLUX.2-klein-4b-fp8`, `black-forest-labs/FLUX.2-klein-4b-nvfp4`
- **ComfyUI files:** `Comfy-Org/Flux-2-Klein-4B`
- **GGUF:** `unsloth/FLUX.2-klein-4B-GGUF`, `leejet/FLUX.2-klein-4B-GGUF`
- **MLX (Apple Silicon):** `mflux-community/flux2-klein-4b-mflux-q4` (also q3, q6, q8), `mlx-community/FLUX.2-Klein-4B-4bit`
- **Code:** https://github.com/black-forest-labs/flux2

---

## How fast it runs

About 70 seconds a picture on an Apple M4 Pro with 48 GB in ComfyUI, at 4 steps, with a reference picture.

---

## Line of Ten verdict

We recommend the 4B for quick pictures and edits. It is fast, Apache 2.0, small enough for a home computer, and it takes a reference picture, so you can put the same product or person into a new scene.

It is weaker at keeping a face the same. In testing, it held a person well in a similar scene but made her look younger when the clothes and light changed. When the same face matters across scenes, [[Qwen-Image-Edit]] held it better, at about ten times the time per picture.

In ComfyUI, set the CLIP loader type to `flux2` for the `qwen_3_4b` text encoder, and feed reference pictures through a `ReferenceLatent` node.

---

## Pairs with

- [[ComfyUI]] - the app it runs in
- [[SeedVR2]] - enlarges the finished picture
- [[rembg]] - cuts the subject out
- [[Z-Image Turbo]] - shares its text encoder

---

## Closest alternatives

- **[[Z-Image Turbo]]** - 6B, Apache 2.0, strong photo-real pictures from text.
- **[[Qwen-Image-Edit]]** - 20B, Apache 2.0, better at keeping a person the same, much slower.
- **[[FLUX.1 Schnell]]** - the older 12B Apache 2.0 FLUX model, text-to-image only.
- **FLUX.3 image klein** - Black Forest Labs' newer klein, gated and under its own licence. Not tested by Line of Ten yet. [HF](https://huggingface.co/black-forest-labs/flux-3-image-klein)

---

## Gotchas

- **4B and 9B have different licences.** The 4B is Apache 2.0. The 9B, 9B base and their fp8 builds are under the FLUX Non-Commercial License and gated. Check the repo before you download.
- **Faces drift between scenes.** Big changes in clothes or light can change a person's apparent age.
- **Lettering is unreliable.** Add text afterwards in an editor.
- **Base is not the fast model.** The "base" files are for fine-tuning. For quick pictures use the distilled `FLUX.2-klein-4B`.
- **The maker asks for filters.** Black Forest Labs encourages content filters with the 4B, and requires filters or manual review with the 9B.

---

## Resources

- **Model card:** https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- **9B model card (non-commercial):** https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- **ComfyUI files:** https://huggingface.co/Comfy-Org/Flux-2-Klein-4B
- **Code:** https://github.com/black-forest-labs/flux2
- **Blog post:** https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence
