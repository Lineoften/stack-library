---
id: ATL016
type: Tool
title: "ComfyUI"
description: "A node-based interface for building image-generation pipelines. The most powerful and flexible open source image generation tool."
resource: https://www.comfy.org
name: ComfyUI
homepage: https://www.comfy.org
repo: https://github.com/Comfy-Org/ComfyUI
license: GPL v3
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (Apple Silicon, NVIDIA, or AMD)
ram: 16GB system RAM, 8GB+ VRAM recommended for SDXL/Flux
difficulty: 3
interface: Web (node-based)
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [image-gen, diffusion, node-based, power-user]
---

# ComfyUI

> **What it is.** A node-based interface for building image-generation pipelines. The most powerful and flexible open source image generation tool.

> **Why it exists.** Image generation isn't one operation - it's a chain: load a model, encode the prompt, sample, decode, post-process, save. Traditional UIs (AUTOMATIC1111, Fooocus) hide this behind tabs and sliders. ComfyUI shows it: every step is a visual node you wire together. You can build any workflow imaginable - Flux generation, SDXL upscaling, video frames, custom samplers, batch processing - by connecting nodes on a canvas.

---

## What it does for a business

**Use it for.** Featured images, social cards, header images and product pictures, in your own brand. Save a workflow once, with your colours, composition and logo overlay, and every picture comes out consistent. Batch hundreds, then sharpen and enlarge them with an upscaler.

**What it saves.** No per-image fee and no credits. A designer sets a workflow up once and the team runs it without a seat licence. Check each model's own licence before commercial use.

**Your files.** Nothing is uploaded when you generate. Unreleased products, draft campaigns and brand files stay on your computer, and the models run offline once downloaded. Downloading models and nodes needs the internet.

---

## Stop here if…

- You want to type a prompt and get an image with zero learning curve - use [[Fooocus]]
- You have less than 8GB of VRAM (or 16GB unified memory on Mac) and want Flux quality
- You're allergic to visual programming - nodes really do go everywhere

---

## Try it in 60 seconds

```bash
# macOS / Linux
git clone https://github.com/Comfy-Org/ComfyUI
cd ComfyUI
pip install -r requirements.txt
python main.py
```

(The repo moved from `comfyanonymous/ComfyUI` to `Comfy-Org/ComfyUI`; the old URL redirects. Checked 2026-11-10: latest release v0.45.0. The README now recommends the desktop app at https://www.comfy.org/download for new users.)

Open http://localhost:8188. The default workflow is a basic SD 1.5 generation - click "Queue Prompt" to run it.

(You'll need to download a model into `models/checkpoints/` first; the UI will warn you if no model is found.)

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# clone
git clone https://github.com/Comfy-Org/ComfyUI
cd ComfyUI

# create a venv (recommended)
python3 -m venv venv
source venv/bin/activate

# install requirements (uses MPS for Apple Silicon GPU acceleration automatically)
pip install -r requirements.txt

# download a starter model (SD 1.5 example)
curl -L -o models/checkpoints/v1-5-pruned-emaonly.safetensors \
  https://huggingface.co/runwayml/stable-diffusion-v1-5/resolve/main/v1-5-pruned-emaonly.safetensors

# launch
python main.py
```

Open http://localhost:8188 in your browser.

For a Flux Schnell workflow, also download:
- Flux Schnell model into `models/diffusion_models/`
- T5 and CLIP encoders into `models/text_encoders/`
- VAE into `models/vae/`

### Windows

**Easiest: download the portable Windows build.**
1. Go to https://github.com/Comfy-Org/ComfyUI/releases
2. Download `ComfyUI_windows_portable_nvidia.7z` (there are also `_amd` and `_intel` builds; as of 2026-11-10 the NVIDIA build ships Python 3.13 and PyTorch CUDA 13.0, for 20 series and newer)
3. Extract it
4. Run `run_nvidia_gpu.bat` (NVIDIA) or `run_cpu.bat` (no GPU)

**Manual install (more control):**
```powershell
git clone https://github.com/Comfy-Org/ComfyUI
cd ComfyUI
python -m venv venv
venv\Scripts\activate
pip install torch torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130
pip install -r requirements.txt
python main.py
```

### Linux

```bash
git clone https://github.com/Comfy-Org/ComfyUI
cd ComfyUI
python3 -m venv venv
source venv/bin/activate
pip install torch torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130
pip install -r requirements.txt
python main.py
```

For AMD GPUs, install ROCm-compatible PyTorch instead (the README's stable line uses `https://download.pytorch.org/whl/rocm7.2`). The README says cu130 or newer PyTorch is required on NVIDIA 20 series and above.

---

### Recommended nodes and models

Once ComfyUI runs, add these. An AI assistant following this page sets up the same.

Custom nodes. Clone each into `ComfyUI/custom_nodes`, install its requirements into the same Python environment as ComfyUI, then restart ComfyUI.
- **SeedVR2** (see [[SeedVR2]]): the upscaler. ComfyUI has supported it natively since v0.28.0, so new setups should use the built-in templates; the older ComfyUI-SeedVR2_VideoUpscaler nodes by numz are no longer maintained. The older custom node kept its model files in `ComfyUI/models/SEEDVR2`: the 3B model (about 6.8 GB) and its VAE (about 0.5 GB).
- **ComfyUI-GGUF** by city96 (Apache 2.0): loads GGUF model files, so large models such as Qwen-Image-Edit fit in less memory. The node is `UnetLoaderGGUF`.

Models. Check each one's licence and size before you download it.
- **Z-Image Turbo** (Apache 2.0): the model file, about 12.3 GB, goes in `models/diffusion_models`. A `qwen_3_4b` text encoder, about 8 GB, goes in `models/text_encoders`. A VAE, about 320 MB, goes in `models/vae`.

If a node reports a missing package, install the package it names into the same environment. On a Mac, SeedVR2 can also need omegaconf, diffusers, peft, rotary_embedding_torch, opencv-python, gguf and matplotlib. On a Mac, large fp8 model files can fail, so use the GGUF versions.

Check it worked. Restart ComfyUI, search for the SeedVR2 and GGUF nodes and confirm they appear, then run one picture through Z-Image Turbo at 8 steps.

---

## First commands that prove it works

After install and a model in `models/checkpoints/`:

```bash
python main.py
# server starts on http://localhost:8188
```

In the browser:
1. The default workflow loads automatically
2. Verify your model name appears in the "Load Checkpoint" node
3. Edit the prompt in the "CLIP Text Encode (Positive Prompt)" node
4. Click **Queue Prompt** (top right)
5. Wait for the generation, image appears in the "Save Image" node

---

## What you can build

- Branded featured images for articles (Flux Schnell + custom composite)
- Article hero illustrations from text prompts
- Concept art and mockup variations for design work
- Batch generation for thumbnails, social cards, header images
- Custom multi-stage pipelines (generate, upscale, face-fix, composite)
- Sharper, larger pictures: send a finished image through the SeedVR2 upscaler (see Pairs with)
- A consistent brand look: save a workflow with your colours, composition and logo overlay, and run every image through it
- Video generation when combined with [[LTX-2]] nodes
- ControlNet workflows for precise composition control

---

## Line of Ten verdict

The strongest tool here for production image work. The node graph is a learning curve, but once you have a workflow set up, daily use is just "edit prompt, queue prompt."

For teaching beginners or showing someone quickly, use [[Fooocus]] (simpler interface, similar engine). For production work, ComfyUI wins because:
- It supports Flux models such as Flux Schnell first and best
- Custom workflows (composite, upscale, brand overlay) benefit from the node structure
- The community releases new model integrations as ComfyUI nodes first

The investment in learning the node graph pays back fast for any studio doing >5 images a week.

Two pieces make it stronger. Z-Image Turbo makes the pictures, and SeedVR2 is the last step: it enlarges a finished picture to twice its size and restores skin, hair and cloth well. Both are Apache 2.0, and both run locally on an Apple M4 Pro with 48 GB.

---

## Pairs with

- [[Ollama]] - for prompt generation from article titles or briefs
- [[Segment Anything]] - for background removal and masking on generated images
- [[LTX-2]] - Lightricks' ComfyUI-LTXVideo nodes for the video pipeline
- **SeedVR2** - an upscaler for finished pictures from ComfyUI (see [[SeedVR2]]; native in ComfyUI since v0.28.0). The 3B model is about 7 GB, and it takes about 80 seconds a picture at 2x on an Apple M4 Pro with 48 GB. Use the native SeedVR2 templates; the older custom node kept its model files in `models/SEEDVR2`. Always upscale from the lossless original, not a compressed copy from a website.
- **Z-Image Turbo** - our pick for an everyday image model (Tongyi-MAI, Apache 2.0, 6 billion parameters, built to need only 8 steps). It is a diffusion model, so the file goes in `models/diffusion_models`, with a `qwen_3_4b` text encoder (about 8 GB) and a small VAE (about 320 MB). The model file is about 12.3 GB. Recommended settings: 8 steps, 1456 by 768.

---

## Closest alternatives

- **[[Fooocus]]** - Same engines, drastically simpler UI. Teaching default.
- **AUTOMATIC1111 / Forge** - Tabbed UI, less flexible than nodes. [Homepage](https://github.com/AUTOMATIC1111/stable-diffusion-webui)
- **InvokeAI** - Pro-creative UI, less popular. [Homepage](https://invoke-ai.github.io/InvokeAI/)
- **SwarmUI** - Front-end built on ComfyUI as its backend. Formerly StableSwarmUI (started at Stability AI); now maintained at mcmonkeyprojects, MIT. [Homepage](https://github.com/mcmonkeyprojects/SwarmUI)
- **DiffusionBee** - Mac-only desktop app, low ceiling. [Homepage](https://diffusionbee.com)

---

## Gotchas

- **Model directory structure matters.** Checkpoints, VAEs, LoRAs, embeddings all go in specific subfolders under `models/`. Putting them in the wrong place = they don't appear in the UI.
- **First Flux generation is slow.** The Flux model is large (12GB+ for FP8) and takes time to load. Subsequent generations are fast.
- **Custom nodes can break on update.** ComfyUI is updated frequently. Custom node packs sometimes lag. Pin specific commits if a workflow matters.
- **Mac M-series VRAM is unified memory.** You can run Flux on a 32GB+ Mac but you'll have less for everything else while it's loaded.
- **Workflows aren't always portable between machines.** Different model file names, paths, or node versions can break a shared workflow. Document carefully.
- **`pip install -r requirements.txt`** can pull in conflicting PyTorch versions on Windows. Install PyTorch first with the right CUDA version, then the rest.
- **SeedVR2 does not fix lettering.** It restores faces, hair and cloth, but gibberish text in a generated picture stays gibberish. On a Mac, set `PYTORCH_ENABLE_MPS_FALLBACK=1` before running it.
- **Z-Image Turbo cannot count.** Ask for exactly ten of anything and you will not get ten. Draw the count first, with a layout script or a 3D render, and repaint it image to image.

---

## Resources

- **Homepage:** https://www.comfy.org
- **Repo:** https://github.com/Comfy-Org/ComfyUI
- **Examples & workflows:** https://comfyanonymous.github.io/ComfyUI_examples/
- **ComfyUI Manager (essential plugin):** https://github.com/Comfy-Org/ComfyUI-Manager
- **Discord:** https://discord.com/invite/comfyorg
- **Civitai (community workflows + models):** https://civitai.com
