---
id: ATL087
type: Tool
title: "LTX-2"
description: "Lightricks' open-weight model that generates video and its soundtrack together from text, images, audio or existing video."
resource: https://github.com/Lightricks/LTX-2
name: LTX-2
homepage: https://ltx.io
repo: https://github.com/Lightricks/LTX-2
license: "Apache-2.0 (code); LTX-2.x Community License (LTX-2.5 weights); LTX-2 Community License (LTX-2.3 weights)"
platforms: [Linux, Windows]
needs-gpu: true (NVIDIA CUDA GPU; no VRAM figure published)
ram: not published by the project; the default model download is about 66 GiB
difficulty: 4
interface: CLI + Python + ComfyUI nodes
status: on-radar
first-added: 2026-11-11
last-reviewed: 2026-11-11
tags: [video-generation, audio-generation, text-to-video, image-to-video, comfyui]
---

# LTX-2

> **What it is.** Lightricks' open-weight model that generates video and its soundtrack together from text, images, audio or existing video.

> **Why it exists.** Most open video models give you silent clips, so sound has to be made and synced separately. Lightricks built LTX-2 as one model that produces synchronised audio and video in a single pass. The repository holds the inference pipelines, a trainer for LoRAs and fine-tunes, and the code for the whole LTX-2 family. The current recommended model is LTX-2.5 (22B parameters, open weights released 11 August 2026); LTX-2.3 is kept as a legacy option. It is aimed at people with a serious NVIDIA GPU who want local, scriptable video with sound, and at ComfyUI users through Lightricks' own node pack.

---

## What it does for a business

**Use it for.** Short promotional clips and animated product shots, with matching sound, from a text description or a still.

**What it saves.** It replaces a per-clip fee on hosted video tools. Licence matters: a business with annual revenue of 10 million dollars or more needs a paid agreement for commercial use of the current weights. It needs an NVIDIA graphics card. We have not tested it.

**Your files.** Generation runs on your own computer, so scripts and product stills are not uploaded.

---

## Stop here if…

- You have no NVIDIA GPU. Every optimisation in the README is for CUDA, and the project does not mention Apple Silicon or MPS at all.
- You cannot spare about 66 GiB of disk for the default model download, plus room for outputs.
- You work for an organisation with annual revenue of $10M or more and want to use it commercially. The LTX-2.5 weights licence requires a paid agreement from Lightricks for that.
- You need an OSI-approved open-source licence for the weights. Only the code is Apache-2.0; the weights carry Lightricks' community licence and an acceptable-use policy.
- You are not comfortable with Python environments, Hugging Face tokens and long command lines.

---

## Try it in 60 seconds

It will not take 60 seconds: the model download alone is about 66 GiB. The shortest documented path is clone, install with uv, then download the model (log in to Hugging Face and accept the model terms first).

```bash
git clone https://github.com/Lightricks/LTX-2.git && cd LTX-2
uv sync --extra natten
hf auth login
```

Then run the download and generate commands below.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

The install is the same command on every platform. It needs [[Python with uv]] and Git.

### macOS

```bash
git clone https://github.com/Lightricks/LTX-2.git
cd LTX-2
uv sync --extra natten
```

The README says the `natten` extra is Linux and CUDA only, and that on macOS it is skipped automatically so the same command works. That is a statement about installing, not about generating. The project does not mention Apple Silicon, MPS or Metal anywhere, and publishes no Mac guidance or timings. Treat Mac as unsupported for generation until someone shows otherwise; for video on a Mac, use [[LTX Desktop]] (Apple Silicon, macOS 26 or newer), or try the ComfyUI route below and expect to experiment.

### Windows

```powershell
git clone https://github.com/Lightricks/LTX-2.git
cd LTX-2
uv sync --extra natten
```

As on macOS, the `natten` extra is skipped on Windows and the video decoder falls back to a Triton or eager implementation. You need an NVIDIA GPU with a working CUDA driver. The README names no minimum CUDA version for the core install; its FlashAttention 4 note was verified against torch 2.9.1 with CUDA 12.8.

### Linux

```bash
git clone https://github.com/Lightricks/LTX-2.git
cd LTX-2
uv sync --extra natten
```

Linux with an NVIDIA GPU is the main target and the only platform where the fastest `natten` decoder backend installs. Optional, for datacenter Blackwell GPUs (B200) only:

```bash
uv pip install 'flash-attn-4==4.0.0b9'
```

The README pins that exact beta and warns that newer betas have known issues on consumer Blackwell cards.

### Download the model (all platforms)

```bash
hf auth login
hf download Lightricks/LTX-2.5 \
    diffusion_models/ltx-2.5-22b-distilled-transformer-bf16.safetensors \
    text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors \
    vae/ltx-2.5-video-vae-bf16.safetensors \
    vae/ltx-2.5-audio-vae-bf16.safetensors \
    latent_upscale_models/ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors \
    --local-dir models/ltx-2.5
```

If you get a 401 or 403 error, accept the model terms on the Hugging Face model page and log in with a Read token (fine-grained tokens need the "read gated repos" scope). The text encoder (a Gemma 4 12B fine-tune) is bundled, so no separate Gemma download is needed.

---

## First commands that prove it works

The README's starting point is the distilled pipeline, which it calls the fast option:

```bash
uv run python -m ltx_pipelines.distilled \
    --transformer-path       models/ltx-2.5/diffusion_models/ltx-2.5-22b-distilled-transformer-bf16.safetensors \
    --text-encoder-path      models/ltx-2.5/text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors \
    --video-vae-path         models/ltx-2.5/vae/ltx-2.5-video-vae-bf16.safetensors \
    --audio-vae-path         models/ltx-2.5/vae/ltx-2.5-audio-vae-bf16.safetensors \
    --spatial-upsampler-path models/ltx-2.5/latent_upscale_models/ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors \
    --num-frames 121 \
    --seed 42 \
    --output-path output.mp4 \
    --prompt "A slow dolly shot along a rainy city street at night, neon signs reflecting in puddles, the hiss of rain and distant traffic."
```

Success is an `output.mp4` in the repo folder with both picture and sound. If you run out of GPU memory, the README suggests adding `--quantization fp8-cast --offload cpu` (or `--offload disk`). The Hugging Face repo also holds distilled transformers (fewer steps), plus smaller NVFP4 and ComfyUI int8 (`comfy-int8-convrot`) files for cards with less memory (checked 2026-12-24, https://huggingface.co/Lightricks/LTX-2.5).

For the README's production-quality path (DFR), download the detailing IC-LoRA and run the DFR pipeline with the same model paths plus `--detailing-lora`:

```bash
hf download Lightricks/LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler \
    ltx-2.5-22b-ic-lora-pixel-spatial-upscaler-x2-1.0.safetensors \
    --local-dir models/ltx-2.5/loras
```

The README says DFR is slower, needs more VRAM, and defaults to 1024 by 1536 at 24 fps.

---

## What you can build

- Short clips with matched sound effects and ambience, generated together rather than stitched afterwards
- Image-to-video shots that animate a still or a storyboard frame
- Video driven by an existing audio track (the audio-to-video pipeline)
- Retakes of one section of an existing clip without regenerating the whole thing
- Custom styles or characters, trained with the bundled LoRA trainer
- Node-based video workflows inside [[ComfyUI]] through Lightricks' ComfyUI-LTXVideo nodes

---

## Line of Ten verdict

Not tested by Line of Ten yet. LTX-2 is for local, scriptable video with matching sound on an NVIDIA GPU, with a LoRA trainer and ComfyUI nodes alongside. The sources show an actively maintained codebase (release v1.6.1 on 5 November 2026) with a wide set of pipelines. Watch two things: the weights licence has a revenue threshold, and the project documents no Apple Silicon path. On a Mac, use [[LTX Desktop]] instead.

---

## Pairs with

- [[LTX Desktop]] - Lightricks' own app for running LTX models, including on Apple Silicon Macs
- [[ComfyUI]] - run LTX-2 as nodes instead of long command lines
- [[ffmpeg]] - trim, join, re-encode and pull audio from the generated clips
- [[Hugging Face]] - where the gated weights live and where you accept the terms
- [[Python with uv]] - the install uses `uv sync`
- [[Wan2.2]] - the Apache-licensed alternative to compare against
- [[Kokoro]] - add a clean voiceover over the generated footage

---

## Closest alternatives

- **Wan2.2** - Apache-2.0 weights and a 5B model that runs on a 24GB card, but no generated audio track. See [[Wan2.2]].
- **HunyuanVideo** - Tencent's large open video model, under its own Tencent licence. [Homepage](https://github.com/Tencent-Hunyuan/HunyuanVideo)
- **CogVideoX** - Zhipu AI's open video models, a common choice inside Diffusers. [Homepage](https://github.com/zai-org/CogVideo)
- **SANA-Video 2.5** - NVIDIA's open video-with-sound model (November 2026, Apache 2.0 base weights, but it uses the LTX-2.5 video VAE and the MiniMax-H3 audio VAE, which carry their own licences). Not yet tested. [HF](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5)

---

## Gotchas

- **Two weight licences.** LTX-2.5 uses the LTX-2.x Community License; legacy LTX-2.3 uses the LTX-2 Community License. Both require a paid licence for entities with $10M or more in annual revenue, and both carry an acceptable-use policy that, among other things, bars removing watermarks and making unlabelled deepfakes.
- **Files are not interchangeable.** LTX-2.5 and LTX-2.3 checkpoints differ, and a LoRA only works with the model it was trained on.
- **Frame counts are constrained.** The model card says the frame count must be one more than a multiple of 8 (for example 121), and width and height must be divisible by 32.
- **The fastest decoder backend is Linux only.** On Windows and macOS the `natten` extra is skipped and decoding uses a slower fallback.
- **FP8 options depend on the card.** `fp8-cast` works with the bf16 checkpoints; `fp8-scaled-mm` is for Hopper-class GPUs and FP8 checkpoints.
- **No VRAM figures.** The project publishes no minimum VRAM, so budget time to find what your card can handle with quantisation and offloading.
- **Gated download.** Without accepting the terms and using a Read token, `hf download` fails with 401 or 403.

---

## Resources

- **Homepage:** https://ltx.io
- **Docs:** https://github.com/Lightricks/LTX-2/tree/main/packages/ltx-pipelines/docs
- **Repo:** https://github.com/Lightricks/LTX-2
- **Releases:** https://github.com/Lightricks/LTX-2/releases
- **Model weights:** https://huggingface.co/Lightricks/LTX-2.5
- **Weights licence:** https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- **ComfyUI nodes:** https://github.com/Lightricks/ComfyUI-LTXVideo
- **Paper:** https://arxiv.org/abs/2601.03233
- **Prompting guide:** https://ltx.io/blog/prompting-guide-for-ltx-2
- **Community:** Discord, https://discord.gg/ltxplatform
