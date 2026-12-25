---
id: ATL018
type: Category Overview
title: "Image Generation - Overview"
description: "The category that turns text (and other inputs) into images."
category: Image Generation
tier: Core
last-reviewed: 2026-11-10
tags: [overview, image, diffusion]
---

# 03 Image Generation - overview

The category that turns text (and other inputs) into images. The most mature creative-AI category in open source.

---

## The problem this category solves

You want to generate images locally - for design, content, mockups, art, or just play. Cloud tools (Midjourney, DALL-E) are slick but cost monthly. Local tools are free per image, private, and offer levels of control cloud tools simply don't provide.

---

## The field in 2026

**Two camps: node-based and traditional.**

**ComfyUI** rules the node-based camp. You build image-generation pipelines as visual graphs - every step (model, sampler, prompt, post-process) is a node. It's the most powerful and the most flexible. It's also the most complex. It's the Line of Ten pick for production work.

**AUTOMATIC1111 (now mostly Forge)** rules the traditional camp. Tabs, sliders, dropdowns. The fastest way to "type prompt, get image." Less flexible than ComfyUI but far less to learn.

**Fooocus** is the simplification of both. One-prompt-box, no nodes, very Midjourney-feeling. The right tool for teaching beginners and demoing to newcomers. Note: its README (checked 2026-11-10) says it is in limited LTS with bug fixes only, SDXL-based, no new model support.

**InvokeAI and SD.Next** are alternative front-ends. Active, capable, less popular than the big three. Worth knowing but not where most attention is.

**Model-wise:** the FLUX family (from FLUX.1 Dev and Schnell up to FLUX.2 and FLUX.3 klein) and Z-Image lead the open field; see Field watch for licences. SDXL is still excellent. SD 1.5 is old but light. Every UI in this category supports all of them.

---

## Start here

- **New to image gen, want to make pictures *now*?** Use [[Fooocus]]
- **Running production workflows, want maximum control?** Use [[ComfyUI]]
- **Want sliders and tabs, no nodes?** Use AUTOMATIC1111 / Forge (homepage below)
- **Want an everyday image model in ComfyUI?** Use [[Z-Image Turbo]]
- **Want quick edits from a reference picture?** Use [[FLUX.2 klein 4B]]
- **Need the same person in several scenes?** Use [[Qwen-Image-Edit]]
- **Need a finished picture larger?** Use [[SeedVR2]]
- **Need a cut-out with no background?** Use [[rembg]]
- **Want branded featured images for articles?** Use [[ComfyUI]] with a saved [[Z-Image Turbo]] workflow

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[ComfyUI]] | 3 | All | GPL v3 | **Yes - in-production** | Most powerful, node-based. Production tool. |
| [[Fooocus]] | 1 | All | GPL v3 | **Yes - tested** | Easiest to use. Teaching default. |
| [[Z-Image Turbo]] | 3 | All (in ComfyUI) | Apache 2.0 | **Yes - in-production** | 6B image model, 8 steps, photo-real. The everyday pick. |
| [[FLUX.2 klein 4B]] | 3 | All (in ComfyUI) | Apache 2.0 (the 9B is non-commercial) | **Yes - in-production** | Small, fast, takes reference pictures. |
| [[Qwen-Image-Edit]] | 4 | All (in ComfyUI, GGUF on a Mac) | Apache 2.0 | **Yes - tested** | Keeps a person the same across scenes. Slow. |
| [[FLUX.1 Schnell]] | 3 | All (in ComfyUI) | Apache 2.0 | **Yes - tested** | The older 12B FLUX model for paid work. Overtaken. |
| [[SeedVR2]] | 3 | All (in ComfyUI) | Apache 2.0 | **Yes - in-production** | Upscaler for finished pictures and video. |
| [[rembg]] | 2 | All | MIT (default model needs a paid licence for commercial use) | **Yes - in-production** | Background removal from the command line or Python. |
| **AUTOMATIC1111** | 3 | All | AGPL v3 | No (Forge is better-maintained) | The original webui. Last commit July 2024 (v1.10.1). [Homepage](https://github.com/AUTOMATIC1111/stable-diffusion-webui) |
| **Forge** | 3 | All | AGPL v3 | No | A1111 fork, faster. Last commit June 2025, so no longer clearly active. [Homepage](https://github.com/lllyasviel/stable-diffusion-webui-forge) |
| **InvokeAI** | 2 | All | Apache 2.0 | No | Pro-creative UI, active (v6.14.4, November 2026). [Homepage](https://invoke-ai.github.io/InvokeAI/) |
| **SD.Next** | 3 | All | Apache 2.0 | No | A1111 fork with more model support. [Homepage](https://github.com/vladmandic/sdnext) |

---

## Field watch - emerging

- **SwarmUI** - Formerly StableSwarmUI (started at Stability AI), now maintained at mcmonkeyprojects under MIT; ComfyUI backend, active (0.9.8-Beta). Could become the new default. [Homepage](https://github.com/mcmonkeyprojects/SwarmUI)
- **DiffusionBee** - Mac-only desktop app. Easy install. Lower ceiling than Fooocus.
- **Newer open-weight models:** [[FLUX.2 klein 4B]] (Apache 2.0, January 2026; the 9B sibling is gated and under the FLUX non-commercial licence), which ran at about 70 seconds a picture on an Apple M4 Pro with 48 GB, and Qwen-Image (Apache 2.0, August 2025), not tested by Line of Ten yet. FLUX.2 dev (November 2025) is under the FLUX non-commercial licence.
- **Newer still (checked on Hugging Face 2026-12-24):** FLUX.3 image klein (Black Forest Labs, October 2026; gated, under BFL's own licence, so read the terms before commercial use; not tested by Line of Ten yet). [HF](https://huggingface.co/black-forest-labs/flux-3-image-klein). Qwen-Image-2512 (Apache 2.0, December 2025). [HF](https://huggingface.co/Qwen/Qwen-Image-2512). Qwen-Image-2.1 and Qwen-Image-2.1-Turbo (September and October 2026) are under the **Qwen research licence**, not Apache, so not for commercial work. [HF](https://huggingface.co/Qwen/Qwen-Image-2.1). Z-Image base model (Apache 2.0, January 2026), the full model behind Z-Image Turbo. [HF](https://huggingface.co/Tongyi-MAI/Z-Image)
- **Our picks:** [[Z-Image Turbo]] (Apache 2.0) as the image model in ComfyUI, and [[SeedVR2]] (Apache 2.0) as the upscaler for finished pictures. Each now has its own card.

---

## Last reviewed

2026-11-10.
