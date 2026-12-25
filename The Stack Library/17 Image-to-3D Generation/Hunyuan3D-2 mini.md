---
id: ATL065
type: Tool
title: "Hunyuan3D-2 mini"
description: "Tencent's lightweight image-to-3D model. Single image in, textured polygonal mesh out, runs on consumer hardware."
resource: https://github.com/Tencent-Hunyuan/Hunyuan3D-2
name: Hunyuan3D-2 mini
homepage: https://github.com/Tencent-Hunyuan/Hunyuan3D-2
repo: https://github.com/Tencent-Hunyuan/Hunyuan3D-2
license: Tencent Hunyuan Community License
platforms: [macOS, Windows, Linux]
needs-gpu: true
ram: 16GB+ VRAM (NVIDIA) or 32GB+ unified (Apple Silicon)
difficulty: 3
interface: Python + ComfyUI nodes
status: on-radar
first-added: 2026-05-19
last-reviewed: 2026-11-10
tags: [3d, mesh, hunyuan, tencent, image-to-3d]
---

# Hunyuan3D-2 mini

> **Note (checked 2026-11-10):** the repo moved from `Tencent/Hunyuan3D-2` to `Tencent-Hunyuan/Hunyuan3D-2` (old URL redirects); last commit 2025-10-28. Tencent has since published Hunyuan3D-2.1 (June 2025) and Hunyuan3D-Omni and Hunyuan3D-Part (September 2025), all under the Tencent Hunyuan Community licence. Source: https://huggingface.co/tencent

> **What it is.** Tencent's lightweight image-to-3D model. Single image in, textured polygonal mesh out, runs on consumer hardware.

> **Why it exists.** The full Hunyuan3D-2 produces excellent results but needs 24+ GB of VRAM - fine for enterprise GPUs, unfriendly to consumers. Tencent released the `mini` variant as the consumer-accessible version: same architecture family, smaller model, runs on a single mid-range NVIDIA GPU or Apple Silicon with 32+ GB unified memory. The quality-to-hardware tradeoff makes it the best open option for personal/studio image-to-3D work.

---

## What it does for a business

**Use it for.** Turning a single product photo into a 3D model for a website, a catalogue or a 3D print.

**What it saves.** Replaces outsourced 3D modelling for simple assets. The Tencent community licence does not apply in the European Union, the United Kingdom or South Korea, so a business there cannot use the model under it. Check this before you rely on it.

**Your files.** Runs on your own computer, so unreleased product photos are not uploaded.

---

## Stop here if…

- You have less than 16 GB of GPU memory or 32 GB Apple Silicon unified memory - generation will OOM or fall back to slow CPU
- You need photoreal quality (this gives stylized/clean meshes, not Hollywood-grade scans)
- You need real-time generation (per-image generation is seconds to a minute, not interactive)
- You only need a *Gaussian splat* output - Hunyuan outputs meshes; use TRELLIS or DreamGaussian for splats (TRELLIS: not tested by Line of Ten yet)

---

## Try it in 60 seconds

The fastest path on Mac/Windows/Linux is via ComfyUI nodes (assuming you already have ComfyUI installed - see [[03 Image Generation/ComfyUI]]):

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/kijai/ComfyUI-Hunyuan3DWrapper
cd ..
pip install -r custom_nodes/ComfyUI-Hunyuan3DWrapper/requirements.txt
# restart ComfyUI; download the workflow JSON from the wrapper repo
# drag the workflow onto the ComfyUI canvas
```

Then load any image, hit Queue Prompt, get a `.glb` mesh.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS (Apple Silicon)

ComfyUI wrapper is the smoothest path:
```bash
# inside your existing ComfyUI folder
cd ComfyUI/custom_nodes
git clone https://github.com/kijai/ComfyUI-Hunyuan3DWrapper
cd ..
source venv/bin/activate
pip install -r custom_nodes/ComfyUI-Hunyuan3DWrapper/requirements.txt
# model weights auto-download on first use
```

Standalone (Python only, no ComfyUI):
```bash
git clone https://github.com/Tencent-Hunyuan/Hunyuan3D-2
cd Hunyuan3D-2
python3 -m venv venv
source venv/bin/activate
pip install -e .
# follow the project README for the mini-variant inference example
```

Apple Silicon notes: PyTorch MPS handles most operations; some custom kernels may fall back to CPU, slowing generation noticeably. Plan for ~1-2 minutes per mesh on M-series vs. ~15 seconds on a 4090.

### Windows

```powershell
cd ComfyUI\custom_nodes
git clone https://github.com/kijai/ComfyUI-Hunyuan3DWrapper
cd ..
venv\Scripts\activate
pip install -r custom_nodes\ComfyUI-Hunyuan3DWrapper\requirements.txt
```

CUDA 12.x recommended. Use the portable Windows ComfyUI build for least friction.

### Linux

Same as Windows but with `venv/bin/activate`. AMD ROCm: install ROCm-compatible PyTorch first; expect more friction than NVIDIA.

---

## First commands that prove it works

Via ComfyUI:
1. Restart ComfyUI after installing the wrapper
2. Drag an example workflow JSON from `custom_nodes/ComfyUI-Hunyuan3DWrapper/example_workflows/` onto the canvas
3. Load any image into the input node (a product photo, a character shot, an object on a clean background works best)
4. Click **Queue Prompt**
5. Wait (15s NVIDIA, 1-2min Apple Silicon)
6. Resulting `.glb` mesh appears in the workflow's output node - open in Blender, threeJS viewer, or any 3D tool

Via standalone Python: follow the inference snippet in the official repo's README.

---

## What you can build

- 3D models of products from a single product photo for e-commerce or marketing
- Game-ready meshes from concept art
- 3D-printable models from photos of physical objects
- Architectural mockups from photos of building exteriors
- Documentary B-roll: generate 3D versions of locations or objects from archival photos
- UI/UX work: 3D versions of designed objects for AR/VR mockups

---

## Line of Ten verdict

Not tested by Line of Ten yet. The documentation and Hugging Face benchmarks are strong. It is for turning one image into a clean mesh: a product shot, a B-roll asset, a mockup object. The ComfyUI wrapper is the easiest way in.

What to watch:
- Compare it with [[Stable Fast 3D]] for speed and [[TRELLIS]] for versatility before you choose.
- On Apple Silicon, expect generation slower than NVIDIA but workable.
- For batch generation, rented cloud GPU time (RunPod or similar) is the practical route.
- Check the licence territory limits in "What it does for a business" above.

---

## Pairs with

- [[03 Image Generation/ComfyUI|ComfyUI]] - the primary interface; the wrapper makes everything easier
- [[03 Image Generation/Fooocus|Fooocus]] or other image gen - to create the input image first
- [[14 Vision & Multimodal/Segment Anything|Segment Anything]] - to isolate the subject from a busy background before 3D generation (cleaner input = cleaner mesh)

---

## Closest alternatives

- **[[Stable Fast 3D]]** - Faster, smaller, slightly less quality. Better for iteration.
- **[[TRELLIS]]** - Microsoft's more versatile model (mesh + splats + text input).
- **TripoSR** - Older but well-supported. Lower hardware bar. [Repo](https://github.com/VAST-AI-Research/TripoSR)
- **Hunyuan3D-2 full** - Same model, larger, needs 24GB+ VRAM.
- **InstantMesh** - Earlier-generation rival, less actively maintained. [Repo](https://github.com/TencentARC/InstantMesh)

---

## Gotchas

- **License is Tencent Hunyuan Community,** not pure OSS. It allows personal and commercial use outside the European Union, the United Kingdom and South Korea, and has clauses around very-large-scale deployment. Read it if you're shipping at scale.
- **Mac performance varies widely.** The wrapper handles MPS fallback transparently but some workflows hit slow paths. Expect inconsistent generation times.
- **Input image quality matters a lot.** Clean subject, simple background, even lighting gives a good mesh. Cluttered background gives confused topology.
- **Output meshes need post-processing** for most production uses. The raw output is usable but Blender clean-up improves results significantly.
- **First generation downloads the model** (~3-4 GB). Plan for it.

---

## Resources

- **Main repo:** https://github.com/Tencent-Hunyuan/Hunyuan3D-2
- **Hunyuan3D-2.1 (newer):** https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1
- **ComfyUI wrapper (recommended path):** https://github.com/kijai/ComfyUI-Hunyuan3DWrapper
- **HuggingFace model:** https://huggingface.co/tencent/Hunyuan3D-2
- **Hunyuan3D-2 mini variant:** https://huggingface.co/tencent/Hunyuan3D-2mini
- **Discord (Tencent Hunyuan):** check repo README for current invite
