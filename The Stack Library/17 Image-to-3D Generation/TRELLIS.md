---
id: ATL067
type: Tool
title: "TRELLIS"
description: "Microsoft's open multi-format 3D generator. Accepts image OR text input; outputs polygonal meshes, point clouds, OR Gaussian splats - your pick per generation."
resource: https://trellis3d.github.io
name: TRELLIS
homepage: https://trellis3d.github.io
repo: https://github.com/microsoft/TRELLIS
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: true
ram: 16GB+ VRAM (NVIDIA) recommended; partial Mac support
difficulty: 3
interface: Python + ComfyUI nodes + HF Space
status: on-radar
first-added: 2026-05-19
last-reviewed: 2026-11-10
tags: [3d, mesh, gaussian-splat, microsoft, multi-format, image-to-3d, text-to-3d]
---

# TRELLIS

> **What it is.** Microsoft's open multi-format 3D generator. Accepts image OR text input; outputs polygonal meshes, point clouds, OR Gaussian splats - your pick per generation.

> **Why it exists.** Other open image-to-3D models output one format (usually mesh). TRELLIS unifies the field: same model, three output representations, two input modalities. When you don't yet know whether your project needs a mesh (for game engines), point cloud (for analysis), or splat (for cinematic rendering), TRELLIS lets you defer that decision. The latest TRELLIS.2 4B (December 2025) is the most capable open model of its kind. TRELLIS.2 has its own repo at https://github.com/microsoft/TRELLIS.2 (MIT).

---

## What it does for a business

**Use it for.** Making 3D models from a picture or a text description, for a game engine, a website viewer or a product visual.

**What it saves.** Free (MIT), so no per-model fee. It needs a capable graphics card.

**Your files.** Runs on your own computer, so source pictures stay with you.

---

## Stop here if…

- You only need meshes and never want splats, use [[Hunyuan3D-2 mini]] or [[Stable Fast 3D]] for simpler workflows (Hunyuan3D-2 mini, Stable Fast 3D: not tested by Line of Ten yet)
- You're strictly on Apple Silicon with no fallback option - TRELLIS is CUDA-first; Mac support is partial and slower
- You have less than 16 GB of VRAM and no Apple Silicon unified memory - heavy model

---

## Try it in 60 seconds

Easiest path: try the HuggingFace Space first to see if you like the output style.

https://huggingface.co/spaces/trellis-community/TRELLIS (the old `microsoft/TRELLIS` Space URL redirects here)

Drag an image in, pick output format, get a result.

For local install:
```bash
git clone --recurse-submodules https://github.com/microsoft/TRELLIS
cd TRELLIS
. ./setup.sh --new-env --basic --xformers --flash-attn --diffoctreerast --spconv --mipgaussian --kaolin --nvdiffrast
python example.py
```

The README requires an NVIDIA GPU with at least 16GB and says the code is tested only on Linux. Run `. ./setup.sh --help` for the options.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS (Apple Silicon)

Microsoft's official setup script targets CUDA. For Mac, the ComfyUI wrapper is the smoother path:

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/if-ai/ComfyUI-IF_Trellis
cd ..
source venv/bin/activate
pip install -r custom_nodes/ComfyUI-IF_Trellis/requirements.txt
```

Honest note: some TRELLIS operations rely on CUDA-specific kernels that PyTorch MPS doesn't yet support. Expect CPU fallbacks for some steps, which slow generation significantly. On Apple Silicon, a single generation may take several minutes vs. ~30 seconds on a 4090.

### Windows

Correction 2026-11-10: there is no official Windows setup script. The README says the code is tested only on Linux and points Windows users to community notes in [issue #3](https://github.com/microsoft/TRELLIS/issues/3) (not fully tested). Expect to build the CUDA extensions by hand; Visual Studio Build Tools are needed for some compilation steps.

### Linux

```bash
git clone --recurse-submodules https://github.com/microsoft/TRELLIS
cd TRELLIS
. ./setup.sh --new-env --basic --xformers --flash-attn --diffoctreerast --spconv --mipgaussian --kaolin --nvdiffrast
python example.py
```

The official setup script handles dependencies for NVIDIA + Ubuntu. For other distros, follow the steps manually from `setup.sh`.

---

## First commands that prove it works

Via ComfyUI:
1. Restart ComfyUI after installing the wrapper
2. Drag the example workflow JSON from `custom_nodes/ComfyUI-IF_Trellis/example_workflows/` onto the canvas
3. Load an image OR enter a text prompt (TRELLIS supports both)
4. Select output format in the workflow: `mesh`, `point_cloud`, or `gaussian_splat`
5. Click Queue Prompt
6. Wait - output appears in the save node

Via Python (Linux/Windows, NVIDIA):
```bash
python example.py  # uses bundled example image
```

The repo's `example.py` is the cleanest starting point.

---

## What you can build

- Polygonal meshes for game engines (Unity, Unreal, Blender)
- Gaussian splats for cinematic rendering and exploration (Three.js viewers, splat-native renderers)
- Point clouds for analysis, measurement, or scientific visualization
- Text-to-3D pipelines (skipping the intermediate image-generation step)
- Multi-format asset libraries - same source, three exportable formats per asset

---

## Line of Ten verdict

Not tested by Line of Ten yet. The multi-format flexibility is the draw. Good jobs to try it on:
1. Image input to mesh on a product photo (compare quality vs Hunyuan3D-2 mini)
2. Text input to mesh on a concept object (the text-to-3D path)
3. Image input to Gaussian splat for a cinematic feel in motion graphics

What to watch: the CUDA-heavy install is the friction point. On Apple Silicon, the ComfyUI wrapper is the realistic path - and even then, expect slower generation than NVIDIA. For batch work, rented cloud GPU time (RunPod or similar) is the practical fallback.

MIT license is the cleanest of the major 3D models - no community-license clauses to read.

---

## Pairs with

- [[03 Image Generation/ComfyUI|ComfyUI]] - primary interface via the wrapper
- [[Hunyuan3D-2 mini]] - TRELLIS for multi-format flexibility; Hunyuan for peak mesh quality
- [[Stable Fast 3D]] - TRELLIS for the final asset; Stable Fast 3D for iteration drafts
- [[14 Vision & Multimodal/Segment Anything|Segment Anything]] - Pre-process images for cleaner 3D input

---

## Closest alternatives

- **[[Hunyuan3D-2 mini]]** - Higher peak mesh quality, mesh-only output.
- **[[Stable Fast 3D]]** - Faster, lighter, mesh-only.
- **DreamGaussian** - Dedicated Gaussian splat tool, narrower scope. [Repo](https://github.com/dreamgaussian/dreamgaussian)
- **TripoSR** - Older, simpler, mesh-only. [Repo](https://github.com/VAST-AI-Research/TripoSR)

---

## Gotchas

- **CUDA-first design.** Mac support exists via ComfyUI wrapper but expect rough edges. NVIDIA is the smooth path.
- **`setup.sh` does a lot.** Reads through it before running - installs many dependencies, downloads several GB of weights.
- **Three output formats means three sets of considerations.** Each format has different post-processing needs (mesh: topology cleanup; splat: viewer compatibility; point cloud: sampling).
- **Text-to-3D quality varies more than image-to-3D.** Complex scenes confuse the model. Single-object prompts work best.
- **Gaussian splat output is `.ply` format** by default - for web viewing, convert to `.splat` or `.spz` with a separate tool (e.g., supersplat).

---

## Resources

- **Project page:** https://trellis3d.github.io
- **Repo:** https://github.com/microsoft/TRELLIS
- **ComfyUI wrapper (Mac-friendly path):** https://github.com/if-ai/ComfyUI-IF_Trellis
- **HuggingFace Space (try without install):** https://huggingface.co/spaces/trellis-community/TRELLIS
- **TRELLIS.2 4B on HF:** https://huggingface.co/microsoft/TRELLIS.2-4B
- **TRELLIS.2 repo:** https://github.com/microsoft/TRELLIS.2
- **Paper:** https://arxiv.org/abs/2412.01506
