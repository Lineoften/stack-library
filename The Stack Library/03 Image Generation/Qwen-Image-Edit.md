---
id: ATL112
type: Model
title: "Qwen-Image-Edit"
description: "Alibaba Qwen's 20B open-weight image editing model, best at keeping a person the same across new scenes; run on a home computer through GGUF files and the ComfyUI-GGUF nodes."
resource: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
name: Qwen-Image-Edit 2511
homepage: https://github.com/QwenLM/Qwen-Image
repo: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
license: Apache 2.0 (model); ComfyUI-GGUF nodes Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (Apple Silicon, NVIDIA or AMD)
ram: full bf16 model 40.9 GB, too big for most computers; the Q5_K_M GGUF (15.4 GB) plus text encoder ran on an Apple M4 Pro with 48 GB
difficulty: 4
interface: Model weights (safetensors, GGUF, MLX), run in ComfyUI (with ComfyUI-GGUF for GGUF files) or Diffusers
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, image-editing, character-consistency, gguf, comfyui]
capabilities: []
---

# Qwen-Image-Edit

> **What it is.** Alibaba Qwen's open-weight image editing model. You give it one or more pictures and an instruction, and it makes a new picture that keeps the people and objects the same.

**The family.** Three versions, all one size: Qwen-Image-Edit (August 2025), 2509 (September 2025) and 2511 (December 2025), each with a 20.4B-parameter diffusion model (per the Hugging Face API), Apache 2.0 and not gated. The 2511 repo holds the 40.9 GB model, a 16.6 GB text encoder and a 0.3 GB VAE. Quantized builds of 2511: unsloth GGUF in 14 levels from Q2_K (7.74 GB) to Q8_0 (22.35 GB), plus BF16 and F16; fp8 files from lightx2v and Comfy-Org (about 20.5 GB), and Comfy-Org int8; MLX builds from mflux-community (3, 4, 6 and 8-bit); and lightx2v's Lightning LoRAs for 4 or 8 steps (per https://huggingface.co/api/models?search=Qwen-Image-Edit-2511, https://huggingface.co/api/models/unsloth/Qwen-Image-Edit-2511-GGUF and https://huggingface.co/api/models/lightx2v/Qwen-Image-Edit-2511-Lightning, checked 2026-12-24).

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is an image-editing model: a picture and an instruction in, an edited picture out.

> **Why it exists.** Most image models redraw a face a little differently every time. Qwen built its edit model to keep identity. The 2511 card lists "improved character consistency", better multi-person group shots, built-in popular LoRAs such as relighting and new viewpoints, and less "image drift" (per https://huggingface.co/Qwen/Qwen-Image-Edit-2511, checked 2026-12-24).

---

## What it does for a business

**Use it for.** One person or product shown across several scenes: a shop owner at the counter and then outside, a product in different rooms, a brand mascot in a series. Also relighting, new viewpoints and putting two people from separate photos into one shot. Reference photos stay on your computer.

**What it saves.** Apache 2.0, so commercial use is allowed. It replaces reshoots and paid editing services for simple scene changes.

**Your files.** It runs locally in ComfyUI. Only the model download needs the internet.

---

## Stop here if…

- You need pictures fast. On an Apple M4 Pro with 48 GB a picture took 9 to 13 minutes.
- You have 16 GB of memory. Even the GGUF model plus the text encoder is large. Try [[FLUX.2 klein 4B]] for reference edits instead.
- You need readable lettering. It wrote gibberish on a shop door in testing.

---

## Try it in 60 seconds

Not 60 seconds: the files are large. In [[ComfyUI]]:

1. Install the ComfyUI-GGUF nodes (city96, Apache 2.0):
   ```bash
   cd ComfyUI/custom_nodes
   git clone https://github.com/city96/ComfyUI-GGUF
   pip install --upgrade gguf
   ```
   Use the same Python environment as ComfyUI (per https://github.com/city96/ComfyUI-GGUF, checked 2026-12-24).
2. Download a GGUF of the model, for example `qwen-image-edit-2511-Q5_K_M.gguf` (15.4 GB) from https://huggingface.co/unsloth/Qwen-Image-Edit-2511-GGUF. The ComfyUI-GGUF README says to put `.gguf` files in `ComfyUI/models/unet`.
3. Download the text encoder `qwen_2.5_vl_7b.safetensors` (16.6 GB) or `qwen_2.5_vl_7b_fp8_scaled.safetensors` (9.4 GB), and `qwen_image_vae.safetensors` (0.25 GB), from https://huggingface.co/Comfy-Org/Qwen-Image.
4. Optional, for 8 steps: `Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors` (0.85 GB) from https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning into `ComfyUI/models/loras`.
5. Open the `image_qwen_image_edit_2511` template (per https://github.com/Comfy-Org/workflow_templates, checked 2026-12-24) and swap its "Load Diffusion Model" node for "Unet Loader (GGUF)", found under the `bootleg` category.

Sizes per the Hugging Face API, checked 2026-12-24.

---

## Where to get it

- **Maker:** `Qwen/Qwen-Image-Edit-2511`, `Qwen/Qwen-Image-Edit-2509`, `Qwen/Qwen-Image-Edit`
- **GGUF:** `unsloth/Qwen-Image-Edit-2511-GGUF`, `vantagewithai/Qwen-Image-Edit-2511-GGUF`
- **ComfyUI files:** `Comfy-Org/Qwen-Image-Edit` (bf16, fp8mixed, int8), text encoder and VAE in `Comfy-Org/Qwen-Image`
- **Fast steps:** `lightx2v/Qwen-Image-Edit-2511-Lightning` (4 and 8-step LoRAs, and fp8 models with them merged)
- **MLX (Apple Silicon):** `mflux-community/qwen-image-edit-2511-mflux-q4` (also q3, q6, q8)
- **GGUF nodes for ComfyUI:** https://github.com/city96/ComfyUI-GGUF

---

## How fast it runs

9 to 13 minutes a picture on an Apple M4 Pro with 48 GB in ComfyUI, with the Q5_K_M GGUF, the 8-step Lightning LoRA and the `TextEncodeQwenImageEditPlus` node.

---

## Line of Ten verdict

We tested it, and it is the best open model here for keeping a person the same. Given one reference photo of a woman and asked for two new scenes, it kept her face and age in both. [[FLUX.2 klein 4B]] held her in a similar scene but made her look younger when the clothes and light changed.

The cost is time. At 9 to 13 minutes a picture it is a tool for the few shots where identity matters, not for every picture. Its results also looked a little smoother than a photo, and it cannot draw lettering.

On a Mac, run it from GGUF. The fp8 model files failed with "Undefined type Float8_e4m3fn" on Apple's GPU, and the 41 GB bf16 model ran out of memory on 48 GB. The Q5_K_M GGUF with the ComfyUI-GGUF loader worked.

---

## Pairs with

- [[ComfyUI]] - the app it runs in
- [[Z-Image Turbo]] - make the first picture, then edit it here
- [[SeedVR2]] - enlarge the result
- [[rembg]] - cut the person out afterwards

---

## Closest alternatives

- **[[FLUX.2 klein 4B]]** - Apache 2.0, about ten times faster, weaker at keeping a face the same.
- **FLUX.1 Kontext dev** - Black Forest Labs' editing model, under the FLUX.1 dev non-commercial licence. Not tested by Line of Ten yet.
- **Qwen-Image** - the same team's text-to-image model, Apache 2.0. Not tested by Line of Ten yet. [HF](https://huggingface.co/Qwen/Qwen-Image)

---

## Gotchas

- **fp8 fails on a Mac.** The fp8 model files stopped with "Undefined type Float8_e4m3fn" on Apple's GPU. Use GGUF.
- **The full model is 40.9 GB.** Plus a 16.6 GB text encoder in bf16. Pick a GGUF level that fits your memory.
- **Slow.** Minutes, not seconds, per picture. Use the Lightning LoRA and plan for it.
- **Lettering comes out as gibberish.** Paint signs and words in afterwards.
- **Pick the right Qwen licence.** Qwen-Image-Edit and Qwen-Image are Apache 2.0, but Qwen-Image-2.1 and 2.1-Turbo are under the Qwen research licence, which is not for commercial work.
- **Swap the loader.** The stock "Load Diffusion Model" node does not read GGUF. Use "Unet Loader (GGUF)" from ComfyUI-GGUF.

---

## Resources

- **Model card:** https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- **Code:** https://github.com/QwenLM/Qwen-Image
- **GGUF builds:** https://huggingface.co/unsloth/Qwen-Image-Edit-2511-GGUF
- **Lightning LoRAs:** https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- **ComfyUI-GGUF:** https://github.com/city96/ComfyUI-GGUF
- **Demo:** https://huggingface.co/spaces/Qwen/Qwen-Image-Edit-2511
