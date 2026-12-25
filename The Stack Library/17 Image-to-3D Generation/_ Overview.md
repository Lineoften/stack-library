---
id: ATL068
type: Category Overview
title: "Image-to-3D Generation - Overview"
description: "Tools that turn a 2D image (or sometimes a text prompt) into a 3D representation - mesh, point cloud, or Gaussian splat."
category: Image-to-3D Generation
tier: Emerging
last-reviewed: 2026-12-24
tags: [overview, 3d, mesh, gaussian-splat, image-to-3d]
---

# 17 Image-to-3D Generation - overview

Tools that turn a 2D image (or sometimes a text prompt) into a 3D representation - mesh, point cloud, or Gaussian splat. The youngest meaningful category in the Stack Library; jumped from "research demos" to "actually useful" across 2025-2026.

---

## The problem this category solves

You have an image. You want to walk around it, render it from new angles, drop it into a 3D scene, or 3D-print it. Until ~2024, this required either modeling from scratch (Blender, hours of work) or photogrammetry (many photos from many angles, expensive rigs). Modern image-to-3D models do it from one image in seconds to minutes.

Typical uses: documentary B-roll with spatial feel, UI/UX mockups in 3D, product visualizations from a single product shot, motion graphics with depth, fast iteration on concept assets.

---

## The field in 2026

**Tencent's Hunyuan3D-2** is the de facto open quality leader. (Since then Tencent has also released Hunyuan3D-2.1 in June 2025 and Hunyuan3D-Omni and Hunyuan3D-Part in September 2025, same community licence.) The `mini` variant runs on consumer hardware (16 GB+ VRAM or M-series unified memory) and produces meshes good enough for production work. The full version needs enterprise hardware.

**Microsoft's TRELLIS** (latest: TRELLIS.2 4B, December 2025) is the rising challenger - accepts both image AND text input, produces meshes, point clouds, or Gaussian splats. The most versatile single model.

**Stability AI's Stable Fast 3D** is the speed option. Smaller (1B params), faster, lighter - designed for iteration rather than peak quality. Right when you want to try ten variants before committing.

**[[TripoSR]]**, from Tripo AI and Stability AI (2024, MIT), is still one of the most downloaded image-to-3D models: 638,241 downloads on Hugging Face in the last month (per https://huggingface.co/api/models/stabilityai/TripoSR, checked 2026-12-24). Established and permissive, but an older generation, and its repo has been quiet since June 2026.

**Apple's Sharp** (December 2025, code at [apple/ml-sharp](https://github.com/apple/ml-sharp), weights under the Apple ML Research licence) is the new kid - Apple's first major image-to-3D contribution. Worth watching, especially for Apple Silicon optimization.

**DreamGaussian** remains the classic Gaussian-splat approach - different output format than mesh-based tools, more cinematic look.

**The orchestration layer:** [Image-Blaster](https://github.com/neilsonnn/image-blaster) (released May 2026, by Nicholas Neilson of World Labs) chains multiple services together to convert a single image into a full explorable scene (mesh + Gaussian splat + physics + ambient SFX) in under 5 minutes. The toolkit itself is open source (MIT) but depends on cloud APIs (World Labs Marble, FAL, ElevenLabs). Interesting reference for the workflow shape, but not aligned with the Stack Library's local-first thesis.

---

## A note on Mac compatibility

Most image-to-3D models were built CUDA-first. PyTorch MPS (Apple's GPU backend) doesn't yet support every custom CUDA kernel these models use. Expect:

- **Hunyuan3D-2 mini** - works on Apple Silicon via MPS with some fallbacks to CPU; slower than NVIDIA
- **Stable Fast 3D** - works on Apple Silicon, designed for speed
- **TRELLIS** - Mac support is partial; the official path is CUDA-first
- **TripoSR** - the official script uses CUDA and falls back to CPU without it; there is no Apple GPU (MPS) path in the official code

If you have an NVIDIA GPU, every option in this category runs at speed. On Apple Silicon, expect slower iteration than NVIDIA on the heavier models. ComfyUI integrations (when available) handle some of the Mac quirks transparently.

---

## Start here

- **First time, want quality, have NVIDIA or M-series 32GB+?** Use [[Hunyuan3D-2 mini]] (not tested by Line of Ten yet)
- **First time, want speed?** Use [[Stable Fast 3D]] (not tested by Line of Ten yet)
- **Want text-to-3D in addition to image-to-3D?** Use [[TRELLIS]] (not tested by Line of Ten yet)
- **On Apple Silicon specifically, want max compatibility?** Use Apple Sharp (homepage below) or [[Stable Fast 3D]] (Stable Fast 3D: not tested by Line of Ten yet)
- **Want Gaussian splat output instead of polygonal mesh?** Use DreamGaussian or [[TRELLIS]] (TRELLIS: not tested by Line of Ten yet)

---

## The full field

| Tool | Difficulty | Hardware | Output | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|---|
| [[Hunyuan3D-2 mini]] | 3 | 16GB+ VRAM/unified | Mesh (.glb) | Tencent Hunyuan Community | On-radar | Best consumer-tier quality. |
| **Hunyuan3D-2** (full) | 4 | 24GB+ VRAM NVIDIA | Mesh (.glb) | Tencent Hunyuan Community | No (enterprise hw) | Same model, full size. [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) |
| [[TRELLIS]] | 3 | 16GB+ VRAM/unified | Mesh, points, splats | MIT | On-radar | Microsoft's versatile multi-format model. |
| [[Stable Fast 3D]] | 2 | 8GB+ VRAM | Mesh (.glb) | Stability AI License | On-radar | Fastest option. Iterate fast. |
| [[TripoSR]] | 2 | About 6GB VRAM (NVIDIA); CPU otherwise | Mesh (.obj or .glb) | MIT | On-radar | Established and permissive; older generation. |
| **Apple Sharp** | 3 | Apple Silicon optimized | 3D representation | Apple ML Research licence (apple-amlr) | On-radar | New from Apple, Dec 2025. [HF model](https://huggingface.co/apple/Sharp) |
| **Pixal3D** | 3 | Not stated | 3D asset | MIT | On-radar | TencentARC, SIGGRAPH 2026; the May 2026 version is built on a TRELLIS.2 backbone. Weights download without a login; the model card carries an EU-disallowed flag. Not yet tested. [HF](https://huggingface.co/TencentARC/Pixal3D) |
| **Apple FLiTo** | 3 | Apple Silicon (MLX) | Gaussian splat | Apple ML Research licence (apple-amlr) | On-radar | December 2026, one-step image-to-3D, about 3 s on an M5 Max per Apple. Not an open-source licence. [HF](https://huggingface.co/apple/FLiTo) |
| **DreamGaussian** | 3 | NVIDIA preferred | Gaussian splat + mesh | MIT | On-radar | Classic splat approach. [Repo](https://github.com/dreamgaussian/dreamgaussian) |
| **Image-Blaster** | 4 | Cloud-dependent | Scene (mesh + splat + SFX) | MIT (toolkit) | Excluded (cloud APIs) | Workflow orchestrator: single image to full 3D scene. Uses World Labs + FAL + ElevenLabs cloud. [Repo](https://github.com/neilsonnn/image-blaster) |

---

## Field watch - emerging

- **Gaussian Splatting tools** generally - the format is winning over polygonal meshes for many use cases; expect more dedicated OSS tools
- **Text-to-3D direct** is still weaker than image-to-3D in OSS; most projects use intermediate text-to-image (via Flux/SDXL) then image-to-3D
- **Hunyuan3D-3** rumored for late 2026 - significant quality jump expected (not confirmed on Tencent's Hugging Face page as of 2026-11-10; the newest listed there are Hunyuan3D-2.1, Omni and Part)
- **Image-Blaster** worth re-evaluating if/when it adds a local-only mode

---

## Last reviewed

2026-12-24 (TripoSR card added; its Mac note corrected). **Re-review quarterly** - this is the fastest-moving creative category in the Stack Library. Models shift quickly.
