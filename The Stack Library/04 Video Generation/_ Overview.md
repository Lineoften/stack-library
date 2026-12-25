---
id: ATL020
type: Category Overview
title: "Video Generation - Overview"
description: "Generate short video clips from text prompts or input images."
category: Video Generation
tier: Core
last-reviewed: 2026-12-24
tags: [overview, video, diffusion]
---

# 04 Video Generation - overview

Generate short video clips from text prompts or input images. The newest mature category in local AI.

---

## The problem this category solves

You want short video clips - for B-roll, motion graphics, mockup demos, social media. Cloud tools (Runway, Pika, Sora) are powerful but expensive. Local tools have caught up enough that 5-10 second clips at decent quality are achievable on consumer GPUs.

Typical jobs are mini-documentary B-roll, transition shots and product demo clips.

---

## The field in 2026

**LTX-2 and Wan2.2 are the two front-runners.**

**[[LTX-2]]** from Lightricks makes video and its sound in one pass. The current model is LTX-2.5 (August 2026). The code is Apache 2.0; the weights use the LTX-2.x Community License, which asks organisations with $10M or more in annual revenue for a paid licence. It needs a serious NVIDIA GPU. It replaces the older LTX-Video 0.9, which Lightricks no longer develops.

**[[Wan2.2]]** from Alibaba leads on open quality (not tested by Line of Ten yet), Apache 2.0 for code and weights. Its 5B text-and-image-to-video model is the one to try first on a single consumer GPU; the 14B models want more. It succeeds Wan2.1.

**AnimateDiff** is the older animation-from-Stable-Diffusion approach. Works well, integrates with ComfyUI, but the field has largely moved past it for serious video work.

**Stable Video Diffusion** was the first major open video model. Still works, but the Wan models have overtaken it.

**CogVideoX** is an excellent open model. Heavier hardware requirements, slower iteration. (Mochi-1 is no longer listed: its GitHub repo and Hugging Face page are gone.)

**[[HyperFrames]]** is a different kind of tool. It does not generate footage. It renders an HTML page with animation into an MP4, the same every time, and coding agents can write the HTML. Use it for explainers, titles, charts and captions. Apache 2.0; tested, and we recommend it for motion graphics written as code.

**On Mac:** all of these generative models are slow. Apple Silicon can run them but workflows that take minutes on a 4090 take hours on an M-series. Video gen is the one category where NVIDIA still has a clear advantage.

---

## Start here

- **First time, want a quick clip with sound?** Use [[LTX Desktop]] (tested), or [[LTX-2]] on an NVIDIA GPU (not tested by Line of Ten yet)
- **Need maximum quality, willing to wait?** Try [[Wan2.2]] (start with the 5B model; not tested by Line of Ten yet)
- **Already using ComfyUI for images?** Use either; both have ComfyUI support
- **Want motion graphics, titles, charts or captions written as code, or by a coding agent?** Use [[HyperFrames]] (tested; renders HTML to MP4, not generative)
- **Want an app, not a command line, or on an Apple Silicon Mac?** Use [[LTX Desktop]] (needs 100 GB of disk; 48 GB of memory recommended on a Mac, macOS 26 or newer). LTX-2 and Wan2.2 themselves do not support Apple Silicon officially; ComfyUI is the place to experiment with them.

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[LTX-2]] | 4 | Linux, Windows (NVIDIA) | Apache 2.0 code; LTX-2.x Community License weights | On-radar | Video with synchronised sound in one pass. |
| [[LTX Desktop]] | 2 | macOS (Apple Silicon, macOS 26+), Windows, Linux (NVIDIA) | Apache 2.0 app; model licences apply | Tested | Lightricks' desktop app for LTX models; the easiest way to run LTX on a Mac. |
| [[HyperFrames]] | 3 | macOS, Windows, Linux (Node.js 22.19+, FFmpeg) | Apache 2.0 | Tested | HTML to MP4, deterministic, built for coding agents. Not a generative model. |
| [[Wan2.2]] | 4 | Linux, Windows (NVIDIA) | Apache 2.0 | On-radar | Highest open quality; 5B model fits one consumer GPU. |
| **Wan2.1** | 3 | All (NVIDIA preferred) | Apache 2.0 | No (superseded by Wan2.2) | Previous Wan release. [Homepage](https://github.com/Wan-Video/Wan2.1) |
| **AnimateDiff** | 3 | All | Apache 2.0 | No | Older approach, ComfyUI native. [Homepage](https://github.com/guoyww/AnimateDiff) |
| **Stable Video Diffusion** | 3 | All | OpenRAIL | No (overtaken) | First major open video model. [Homepage](https://github.com/Stability-AI/generative-models) |
| **CogVideoX** | 4 | NVIDIA primarily | Apache 2.0 | No (heavy) | Excellent quality, heavy hardware. [Homepage](https://github.com/zai-org/CogVideo) |

---

## Field watch - emerging

- **HunyuanVideo** - Tencent's open video model, very large but excellent quality. HunyuanVideo-1.5 released November 2025 under the Tencent Hunyuan Community licence. [Repo](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5)
- **Open-Sora** - community-driven, ongoing development
- **SANA-Video 2.5** - NVIDIA, November 2026. Video with synchronised stereo sound, 5 to 15 seconds at 1344x768, a 14B video stream and a 2B audio stream. Base weights Apache 2.0, but it uses the LTX-2.5 video VAE and the MiniMax-H3 audio VAE, which carry their own licences. A rival to [[LTX-2]]. Not yet tested. [HF](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5)

The category will shift fast. Re-review every 3 months.

---

## Last reviewed

2026-12-24. Re-review by 2027-03-24 (this field moves fast).
