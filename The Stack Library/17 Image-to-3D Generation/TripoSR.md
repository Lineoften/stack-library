---
id: ATL135
type: Model
title: "TripoSR"
description: "Tripo AI and Stability AI's fast, MIT-licensed model that turns one image into a 3D mesh."
resource: https://huggingface.co/stabilityai/TripoSR
name: TripoSR
homepage: https://www.tripo3d.ai/research/triposr
repo: https://github.com/VAST-AI-Research/TripoSR
license: MIT (code and weights)
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (NVIDIA with CUDA); the official script falls back to CPU without CUDA
ram: about 6GB VRAM for one image with default settings
difficulty: 2
interface: Python script (run.py) + local Gradio app
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [3d, mesh, image-to-3d, stability-ai, tripo, mit]
capabilities: []
---

# TripoSR

> **What it is.** Tripo AI and Stability AI's fast, MIT-licensed model that turns one image into a 3D mesh.

**The family.** One model in one size, shipped as a single checkpoint (`model.ckpt`); the makers publish no quantized builds (per https://huggingface.co/api/models/stabilityai/TripoSR, checked 2026-12-24).

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is an image-to-3D model: a picture in, a mesh out.

> **Why it exists.** Early image-to-3D methods took minutes per object. TripoSR, released in 2024 and built on the Large Reconstruction Model approach, makes a mesh in one forward pass. Its code, weights and demo are all under the MIT licence (per https://github.com/VAST-AI-Research/TripoSR, checked 2026-12-24). It remains one of the most downloaded image-to-3D models: 638,241 downloads on Hugging Face in the last month (per https://huggingface.co/api/models/stabilityai/TripoSR, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Quick 3D drafts from a single product photo or concept image: a rough model to place in a scene, a starting point for clean-up in Blender, or a turntable preview. Running it on your own computer keeps unreleased product images private.

**What it saves.** Free under MIT, including commercial use. Saves outsourcing simple draft models.

**Your files.** Images are processed on your computer. Nothing is uploaded unless you use the online demo instead.

---

## Stop here if…

- You want the best quality. Newer models such as [[Hunyuan3D-2 mini]] and [[TRELLIS]] (not tested by Line of Ten yet) produce better meshes.
- You have no NVIDIA GPU. The official `run.py` uses CUDA and falls back to CPU when CUDA is missing; there is no Apple GPU (MPS) path in the official code, so a Mac runs it on the CPU.
- You want an actively developed project. The repo has no tagged releases and its last push was on 2026-06-04 (per api.github.com, checked 2026-12-24).

---

## Try it in 60 seconds

On a computer with an NVIDIA GPU and Python 3.8 or newer:

```bash
git clone https://github.com/VAST-AI-Research/TripoSR.git
cd TripoSR
python -m venv .venv && source .venv/bin/activate
# install PyTorch for your CUDA version first: https://pytorch.org/get-started/locally/
pip install --upgrade setuptools
pip install -r requirements.txt
python run.py examples/chair.png --output-dir output/
```

The mesh is saved in `output/`. Commands per the README, checked 2026-12-24.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Same steps as above, with the standard PyTorch build. Expect CPU speed, since the official script only uses CUDA. `torchmcubes` is installed from its Git repository and built during `pip install`.

### Windows

Install Python, the CUDA toolkit and a PyTorch build whose CUDA major version matches it, then follow the steps above in PowerShell (activate with `.venv\Scripts\Activate.ps1`). The README stresses that the CUDA versions must match.

### Linux

As above. The same CUDA matching rule applies.

---

## First commands that prove it works

```bash
python run.py examples/chair.png --output-dir output/
python run.py examples/chair.png --output-dir output/ --model-save-format glb --bake-texture
python gradio_app.py     # a local web page for trying images
```

Success looks like `output/0/mesh.obj` (or `.glb`). The default is `.obj` with vertex colours; `--bake-texture` writes a texture instead, and `--texture-resolution` sets its size.

---

## What you can build

- Draft 3D props from product photos, for mock-ups and scene layout
- A batch job that turns a folder of images into meshes (`run.py` takes several image paths at once)
- A starting mesh for clean-up and retopology in Blender
- A teaching demo of single-image 3D reconstruction, with the local Gradio app

---

## Line of Ten verdict

Not tested by Line of Ten yet. TripoSR is for quick, rough 3D drafts from one image, with a licence that allows commercial use. It suits people with an NVIDIA GPU who want something simple and permissive.

What to watch: it is a 2024 model, and newer open models give better meshes. The official code has no Apple GPU support, and the repo is quiet. If you need better quality and the licence suits you, compare [[Hunyuan3D-2 mini]], [[TRELLIS]] and [[Stable Fast 3D]] first (none tested by Line of Ten yet).

---

## Pairs with

- [[ComfyUI]] - make the source image first
- [[Python with uv]] - a clean Python environment for its pinned dependencies
- [[Stable Fast 3D]] - Stability's newer fast model, to compare results

---

## Closest alternatives

- **[[Stable Fast 3D]]** - Stability's newer, faster model, with textured `.glb` output; Stability AI Community License
- **[[Hunyuan3D-2 mini]]** - higher quality, heavier
- **[[TRELLIS]]** - Microsoft's model with mesh, point and splat output, MIT

---

## Gotchas

- **torchmcubes without CUDA.** The README's most common error is `torchmcubes was not compiled with CUDA support`. Match your CUDA and PyTorch versions, upgrade setuptools, then reinstall `torchmcubes` from its Git repo.
- **Pinned old libraries.** `requirements.txt` pins older versions such as `transformers==4.35.0` and `Pillow==10.1.0`. Use a separate virtual environment.
- **Two homes.** The code is at `VAST-AI-Research/TripoSR` on GitHub; the weights are at `stabilityai/TripoSR` on Hugging Face.

---

## Resources

- **Repo:** https://github.com/VAST-AI-Research/TripoSR
- **Weights:** https://huggingface.co/stabilityai/TripoSR
- **Technical report:** https://arxiv.org/abs/2403.02151
- **Blog:** https://www.tripo3d.ai/research/triposr
