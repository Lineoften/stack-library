---
id: ATL066
type: Tool
title: "Stable Fast 3D"
description: "Stability AI's lightweight, fast image-to-3D model. One billion parameters, single image in, textured .glb mesh out in under a second on a fast GPU."
resource: https://stability.ai/news-updates/introducing-stable-fast-3d
name: Stable Fast 3D
homepage: https://stability.ai/news-updates/introducing-stable-fast-3d
repo: https://github.com/Stability-AI/stable-fast-3d
license: Stability AI Community License
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (8GB+ VRAM)
ram: 8GB+ VRAM (NVIDIA), 16GB+ unified (Apple Silicon)
difficulty: 2
interface: Python + ComfyUI nodes + HF Space
status: on-radar
first-added: 2026-05-19
last-reviewed: 2026-11-10
tags: [3d, mesh, stability-ai, fast, lightweight, image-to-3d]
---

# Stable Fast 3D

> **What it is.** Stability AI's lightweight, fast image-to-3D model. One billion parameters, single image in, textured `.glb` mesh out in under a second on a fast GPU.

> **Why it exists.** Most image-to-3D models trade speed for quality. Stable Fast 3D goes the other way: smaller model, faster generation, quality that's "good enough for iteration and production drafts." When you want to try ten variants of a 3D asset and pick the best, Hunyuan3D-2 mini takes 10+ minutes total; Stable Fast 3D does it in well under a minute. Different tool for a different moment.

---

## What it does for a business

**Use it for.** Quick 3D versions of product photos: concept variants, catalogue thumbnails and mockups, from a folder of images.

**What it saves.** Replaces outsourced modelling for simple assets. The Stability community licence is free for businesses under 1 million dollars of annual revenue. Above that you need a separate enterprise licence.

**Your files.** Photos are processed on your computer and are not uploaded.

---

## Stop here if…

- You need top-tier quality on the first generation - use [[Hunyuan3D-2 mini]] or [[TRELLIS]] (Hunyuan3D-2 mini, TRELLIS: not tested by Line of Ten yet)
- You only have CPU and no GPU at all (it'll work but very slowly)
- You need Gaussian splats - Stable Fast 3D outputs meshes only

---

## Try it in 60 seconds

Two equally fast paths:

**HuggingFace Space (browser, no install):**
Visit https://huggingface.co/spaces/stabilityai/stable-fast-3d, drag an image in, get a mesh.

**Local Python:**
```bash
# there is no stable-fast-3d package on PyPI; install from the repo (see Full install)
python run.py your_image.png --output-dir output/
```

The weights are gated on Hugging Face: request access at https://huggingface.co/stabilityai/stable-fast-3d, then log in with a read token (`hf auth login`; `huggingface_hub` 2.8 no longer installs `huggingface-cli`). Repo last commit 2025-01-22.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
git clone https://github.com/Stability-AI/stable-fast-3d
cd stable-fast-3d
python3 -m venv venv
source venv/bin/activate
# install PyTorch for your platform first, then:
pip install -U setuptools==69.5.1
pip install wheel
pip install -r requirements.txt
# model weights download on first run (gated: accept the licence on Hugging Face and log in first)
PYTORCH_ENABLE_MPS_FALLBACK=1 python run.py demo_files/examples/chair1.png --output-dir output/
```

The README marks MPS (Apple Silicon) support as experimental: it needs the OpenMP runtime and `PYTORCH_ENABLE_MPS_FALLBACK=1`, uses more memory than CUDA, and the README recommends the CPU backend below 32GB unified memory. Expect a few seconds per mesh on M-series.

### Windows

```powershell
git clone https://github.com/Stability-AI/stable-fast-3d
cd stable-fast-3d
python -m venv venv
venv\Scripts\activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
pip install -U setuptools==69.5.1
pip install wheel
pip install -r requirements.txt
```

The README marks Windows support as experimental and requires Visual Studio 2022.

### Linux

```bash
git clone https://github.com/Stability-AI/stable-fast-3d
cd stable-fast-3d
python3 -m venv venv
source venv/bin/activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
pip install -U setuptools==69.5.1
pip install wheel
pip install -r requirements.txt
```

For AMD ROCm: install ROCm-compatible PyTorch first.

### ComfyUI integration

The stable-fast-3d repo itself also ships ComfyUI custom nodes and an example workflow (`demo_files/workflows/sf3d_example.json`): clone the repo into `custom_nodes`.

If you already run ComfyUI, Stable Fast 3D is also available through **ComfyUI-3D-Pack** - a comprehensive 3D node pack that bundles several image-to-3D models:
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/MrForExample/ComfyUI-3D-Pack
```

ComfyUI-3D-Pack has involved dependencies - follow its README for the full setup, or install it via ComfyUI Manager (the smoother path). It bundles Stable Fast 3D alongside other image-to-3D models.

---

## First commands that prove it works

```bash
# basic single-image generation (saves a .glb into output/)
python run.py input.png --output-dir output/

# with texture resolution control
python run.py input.png --texture-resolution 1024 --output-dir output/

# remesh the output (none, triangle, quad)
python run.py input.png --remesh_option triangle --output-dir output/

# all options
python run.py --help
```

The default options take about 6GB VRAM for a single image. Output is a `.glb` - open in Blender, VS Code's glTF viewer, or any browser-based glTF viewer.

---

## What you can build

- Rapid prototyping of 3D assets - generate 10 variants of a concept in the time it takes one Hunyuan run
- Batch generation: turn a folder of product photos into a folder of 3D models
- 3D thumbnails for asset libraries
- Quick mockups for review
- Iteration partner: rough out a 3D scene in Stable Fast 3D, swap key assets to higher quality (Hunyuan or commercial) for final

---

## Line of Ten verdict

Not tested by Line of Ten yet. From its own sources, it is a strong candidate for fast iteration in UI and mockup work. Good jobs to try it on:
1. Quick mockups for review - generate, present, iterate, present again
2. Batch generation for product imagery
3. A quick quality check before committing to a slower model like Hunyuan3D-2 mini

What to watch: quality is draft grade, not final grade. The Stability AI Community License allows commercial use but has revenue thresholds, so read it before shipping at scale.

---

## Pairs with

- [[Hunyuan3D-2 mini]] - Use Stable Fast 3D for iteration, then re-run winner through Hunyuan for the final (Hunyuan3D-2 mini: not tested by Line of Ten yet)
- [[03 Image Generation/ComfyUI|ComfyUI]] - Native nodes available
- [[14 Vision & Multimodal/Segment Anything|Segment Anything]] - Clean cutouts of subjects before generation

---

## Closest alternatives

- **[[Hunyuan3D-2 mini]]** - Higher quality, slower, more hardware.
- **TripoSR** - Older, simpler, comparable speed. [Repo](https://github.com/VAST-AI-Research/TripoSR)
- **[[TRELLIS]]** - More versatile (multi-format), slightly slower than Stable Fast 3D.
- **Apple Sharp** - Newer, Apple-Silicon-optimized, less tested.

---

## Gotchas

- **Stability AI Community License** has revenue thresholds - fine for personal and most small-business work, but read the terms if you're at scale.
- **Quality is "iteration grade," not "production grade."** Use as a draft tool, not for final deliverables that demand maximum mesh fidelity.
- **Foreground extraction matters.** Photos with messy backgrounds give worse results. (Correction 2026-11-10: there is no `--foreground-extraction` flag in the current `run.py`; the related option is `--foreground-ratio`. Cutting the subject out first, for example with [[14 Vision & Multimodal/Segment Anything|Segment Anything]], is the safer route.)
- **Texture resolution defaults are conservative.** Bump up `--texture-resolution` to 1024 or 2048 for nicer textures, but generation slows.

---

## Resources

- **Project page:** https://stability.ai/news-updates/introducing-stable-fast-3d
- **Repo:** https://github.com/Stability-AI/stable-fast-3d
- **HuggingFace Space (try without install):** https://huggingface.co/spaces/stabilityai/stable-fast-3d
- **Model on HF:** https://huggingface.co/stabilityai/stable-fast-3d
- **License terms:** https://stability.ai/community-license-agreement
