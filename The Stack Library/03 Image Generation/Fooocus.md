---
id: ATL017
type: Tool
title: "Fooocus"
description: "The simplest serious image generation tool. A single prompt box, one button, beautiful images."
resource: https://github.com/lllyasviel/Fooocus
name: Fooocus
homepage: https://github.com/lllyasviel/Fooocus
repo: https://github.com/lllyasviel/Fooocus
license: GPL v3
platforms: [macOS, Windows, Linux]
needs-gpu: recommended (NVIDIA 4GB+, Apple Silicon, AMD)
ram: 16GB system RAM, 4GB+ VRAM minimum
difficulty: 1
interface: Web (single text box)
status: tested
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [image-gen, diffusion, beginner-friendly, teaching]
---

# Fooocus

> **Project status (checked 2026-11-10):** the README states Fooocus is in "limited long-term support (LTS) with bug fixes only", built on SDXL, and points Flux users to Forge or ComfyUI/SwarmUI. Latest release v2.5.5; last commit 2025-09-02. Not archived. Source: https://github.com/lllyasviel/Fooocus

> **What it is.** The simplest serious image generation tool. A single prompt box, one button, beautiful images.

> **Why it exists.** [[ComfyUI]] is powerful but intimidating. AUTOMATIC1111 has many sliders. Most people just want to type a prompt and get a great image - like Midjourney, but free and local. Fooocus does exactly that. Sensible defaults, hidden complexity, fast results. The right tool for beginners and for teaching.

---

## What it does for a business

**Use it for.** Quick images for blog posts, social posts and presentations by someone who is not a designer: type a description, press a button.

**What it saves.** Free (GPL v3), with no credits to buy. The project is in limited maintenance, with bug fixes only.

**Your files.** Runs on your computer, so prompts and pictures are not sent to anyone.

---

## Stop here if…

- You need fine-grained control over every step of generation - use [[ComfyUI]]
- You need Flux Dev quality (Fooocus targets SDXL and Lightning models primarily)
- You want a node-based workflow

---

## Try it in 60 seconds

```bash
# macOS / Linux
git clone https://github.com/lllyasviel/Fooocus
cd Fooocus
python entry_with_update.py
```

First run downloads ~6GB of models automatically. Opens http://localhost:7865 when ready. Type a prompt, click Generate.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
git clone https://github.com/lllyasviel/Fooocus
cd Fooocus

# create venv
python3 -m venv venv
source venv/bin/activate

# install dependencies and run (Fooocus handles the rest)
python entry_with_update.py
```

First launch downloads SDXL models automatically - patience required. Apple Silicon is supported via PyTorch MPS.

### Windows

**Easiest: download the portable Windows release.**
1. Go to https://github.com/lllyasviel/Fooocus/releases
2. Download the latest `Fooocus_win64_2-x-x.7z` (v2.5.5 as of 2026-11-10)
3. Extract to a folder
4. Run `run.bat`

**Manual:**
```powershell
git clone https://github.com/lllyasviel/Fooocus
cd Fooocus
python -m venv venv
venv\Scripts\activate
python entry_with_update.py
```

### Linux

```bash
git clone https://github.com/lllyasviel/Fooocus
cd Fooocus
python3 -m venv venv
source venv/bin/activate
python entry_with_update.py
```

For AMD GPUs, see the project's README for ROCm-specific instructions.

---

## First commands that prove it works

After launch:

1. Browser opens to http://localhost:7865
2. Big text box. Type something descriptive: *"A photograph of a snow leopard on a mountain ridge at sunset, cinematic lighting, sharp focus, 8k"*
3. Click **Generate**
4. Wait 10-30 seconds (depending on hardware)
5. Image appears

To switch styles or models:
- Click "Advanced" (bottom-left) to reveal optional controls
- Style presets are under the Style tab - pick "Fooocus V2" or "Photography" or "Cinematic"

---

## What you can build

- Beautiful images for blog posts, social media, presentations - no learning curve
- A "first taste" of image generation for a non-technical person
- Variations and explorations on a single prompt
- A teaching artifact for "what is Stable Diffusion?" conversations

---

## Line of Ten verdict

Our teaching default. When introducing someone to image generation, Fooocus is the right tool - they get great results in their first session, no learning curve, no node graphs.

For production work, use [[ComfyUI]], which supports Flux Schnell and custom pipelines. But for any time the user is new to image gen or the use case is "give me some good images quickly," Fooocus wins.

The author (lllyasviel) also created ControlNet, IC-Light, and other major SD ecosystem tools. Trustworthy maintainer.

---

## Pairs with

- [[Ollama]] - to generate creative prompts from briefs or topics
- [[Segment Anything]] - for background removal on generated images

---

## Closest alternatives

- **[[ComfyUI]]** - Vastly more powerful, vastly more complex.
- **AUTOMATIC1111 / Forge** - Middle ground in complexity. [Homepage](https://github.com/AUTOMATIC1111/stable-diffusion-webui)
- **InvokeAI** - Pro-creative UI. [Homepage](https://invoke-ai.github.io/InvokeAI/)
- **DiffusionBee** - Mac-only desktop app, even simpler. [Homepage](https://diffusionbee.com)
- **DrawThings** - Mac-only app with Flux support. [Homepage](https://drawthings.ai)

---

## Gotchas

- **First launch takes 10-30 minutes** to download models. Plan accordingly.
- **Fooocus only supports SDXL-family models** by default. No Flux Dev or Schnell without custom modifications. If you need Flux, use [[ComfyUI]].
- **Limited fine control.** Style presets are great but bypass per-parameter tuning. That's the point, but it can frustrate power users.
- **Output folder fills up fast** if you don't manage it. Default is `outputs/` in the Fooocus directory.
- **Apple Silicon is slower than expected** due to PyTorch MPS limitations on some SD operations.

---

## Resources

- **Repo:** https://github.com/lllyasviel/Fooocus
- **Wiki / Advanced features:** https://github.com/lllyasviel/Fooocus/wiki
- **Issues (active community):** https://github.com/lllyasviel/Fooocus/issues
