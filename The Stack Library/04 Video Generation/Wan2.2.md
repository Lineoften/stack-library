---
id: ATL088
type: Tool
title: "Wan2.2"
description: "Alibaba's Apache-licensed open video models for text-to-video, image-to-video, speech-to-video and character animation."
resource: https://github.com/Wan-Video/Wan2.2
name: Wan2.2
homepage: https://wan.video
repo: https://github.com/Wan-Video/Wan2.2
license: "Apache-2.0 (code and weights)"
platforms: [Linux, Windows]
needs-gpu: true (NVIDIA GPU; 24GB VRAM for TI2V-5B, 80GB for the 14B models on one card)
ram: not published by the project
difficulty: 4
interface: CLI + Python + Diffusers + ComfyUI
status: on-radar
first-added: 2026-11-11
last-reviewed: 2026-11-11
tags: [video-generation, text-to-video, image-to-video, speech-to-video, comfyui, diffusers]
---

# Wan2.2

> **What it is.** Alibaba's Apache-licensed open video models for text-to-video, image-to-video, speech-to-video and character animation.

> **Why it exists.** Wan is Alibaba's open video model family, published by the Wan team under the Wan-AI name on Hugging Face. Wan2.2, first released on 28 July 2025, split the big models into a mixture-of-experts design (a high-noise expert for layout and a low-noise expert for detail, about 14B parameters each, 27B in total with 14B active per step) and added a smaller 5B model with a high-compression VAE so 720p video at 24 fps fits on a single consumer card. Later releases added speech-to-video (S2V-14B, 26 August 2025) and character animation and replacement (Animate-14B, 19 September 2025), followed in 2026 by Wan-Dancer-14B (July) and Wan2.2-Animate-2-14B (August). Code and weights are both Apache-2.0, which makes it one of the least restricted serious video models to build on. It is for people with an NVIDIA GPU who want local video generation without a revenue-threshold licence.

---

## What it does for a business

**Use it for.** Short product and marketing clips from a description, or from a still such as a product photo.

**What it saves.** Apache 2.0 for code and weights, so commercial use is allowed and there is no per-clip fee. The hardware is the cost: the 5B model wants 24 GB of graphics memory and the 14B models 80 GB. We have not tested it.

**Your files.** Runs on your own computer. Leave its prompt extension option off: with the dashscope method it sends your prompt to Alibaba.

---

## Stop here if…

- You have less than 24GB of VRAM. The project's own single-GPU figure for the 5B model is "at least 24GB VRAM (e.g, RTX 4090 GPU)".
- You want the 14B models on one card but have less than 80GB of VRAM. The README states 80GB for its single-GPU 14B commands.
- You are on a Mac. The project does not mention macOS, Apple Silicon or MPS, and its `requirements.txt` lists `flash_attn`, which is built for CUDA.
- You want sound with your video. Wan2.2 generates silent video; S2V-14B takes speech in and animates to it, but does not compose a soundtrack.

---

## Try it in 60 seconds

Not in 60 seconds: there is a large model download. The shortest path is the 5B text-image-to-video model:

```bash
git clone https://github.com/Wan-Video/Wan2.2.git && cd Wan2.2
pip install -r requirements.txt
pip install -U huggingface_hub
hf download Wan-AI/Wan2.2-TI2V-5B --local-dir ./Wan2.2-TI2V-5B
```

Then run the `generate.py` command below.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

The project gives no macOS install path and does not mention Apple Silicon. The reference `generate.py` route depends on `flash_attn`, which targets NVIDIA CUDA, so do not expect it to install on a Mac. The realistic Mac route is [[ComfyUI]], which has an official Wan2.2 tutorial; the Wan team publishes no Mac performance figures, so expect slow results and treat it as an experiment.

### Windows

```powershell
git clone https://github.com/Wan-Video/Wan2.2.git
cd Wan2.2
pip install -r requirements.txt
```

The README has no Windows notes. You need an NVIDIA GPU and torch 2.4.0 or newer. `flash_attn` is the usual sticking point; the README says that if it fails, install the other packages first and `flash_attn` last. Many Windows users take the [[ComfyUI]] route instead, which the README links to.

### Linux

```bash
git clone https://github.com/Wan-Video/Wan2.2.git
cd Wan2.2
# Ensure torch >= 2.4.0
pip install -r requirements.txt
# Only for speech-to-video with CosyVoice speech synthesis:
pip install -r requirements_s2v.txt
```

Linux with an NVIDIA GPU is the main target. Multi-GPU inference (FSDP plus DeepSpeed Ulysses, via `torchrun`) is documented in the README for the 14B models.

### Download a model (all platforms)

```bash
pip install -U huggingface_hub
hf download Wan-AI/Wan2.2-TI2V-5B --local-dir ./Wan2.2-TI2V-5B
```

Swap the model name for `Wan2.2-T2V-A14B`, `Wan2.2-I2V-A14B`, `Wan2.2-S2V-14B` or `Wan2.2-Animate-14B`. Two newer Apache 2.0 models: `Wan-Dancer-14B` (July 2026) and `Wan2.2-Animate-2-14B` (character animation, August 2026, with its own repo at https://github.com/Wan-Video/Wan-Animate-2), both checked on Hugging Face on 2026-12-24. The README also gives a ModelScope route (`pip install modelscope`, then `modelscope download Wan-AI/Wan2.2-T2V-A14B --local_dir ./Wan2.2-T2V-A14B`).

---

## First commands that prove it works

Text-to-video with the 5B model on one 24GB GPU (the README's command):

```bash
python generate.py --task ti2v-5B --size 1280*704 --ckpt_dir ./Wan2.2-TI2V-5B --offload_model True --convert_model_dtype --t5_cpu --prompt "Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage"
```

Image-to-video with the same model: add `--image examples/i2v_input.JPG`. The README notes that 720p for this task is `1280*704` or `704*1280`, not `1280*720`, and that with an image the `--size` sets the area while the aspect ratio follows the input image.

Text-to-video with the 14B model (needs at least 80GB of VRAM on one GPU):

```bash
python generate.py --task t2v-A14B --size 1280*720 --ckpt_dir ./Wan2.2-T2V-A14B --offload_model True --convert_model_dtype --prompt "Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage."
```

Success is a video file written to the repo folder. If you have 80GB or more, the README says you can drop `--offload_model True`, `--convert_model_dtype` and `--t5_cpu` to speed things up.

---

## What you can build

- Short 720p clips from a text prompt, at 24 fps with the 5B model
- Animated versions of stills, product shots or storyboard frames (image-to-video)
- A talking or singing character from one image and an audio track (S2V-14B)
- Character animation and replacement driven by a reference video (Animate-14B)
- Fine-tuned or LoRA-styled video on a licence that allows commercial use without a revenue cap
- Node-based video workflows in [[ComfyUI]], or Python pipelines through Diffusers

---

## Line of Ten verdict

Not tested by Line of Ten yet. Wan2.2 is for local video on an NVIDIA GPU under a licence with no revenue threshold: the sources show Apache-2.0 on both code and weights, and a documented single-card path for the 5B model on 24 GB. Watch three things: there is no Mac support, it makes no soundtrack, and the 14B models need 80 GB of VRAM on one card.

---

## Pairs with

- [[ComfyUI]] - the README's recommended integration, and the most practical route on Windows
- [[ffmpeg]] - join clips, add audio and re-encode
- [[Hugging Face]] - where the weights and the Diffusers versions live
- [[Kokoro]] - make a voiceover to lay over the generated footage, or speech to drive S2V-14B
- [[LTX-2]] - the alternative when you want the soundtrack generated with the picture

---

## Closest alternatives

- **LTX-2** - Generates audio and video together; weights carry a revenue-threshold licence. See [[LTX-2]].
- **HunyuanVideo** - Tencent's open video model, under its own Tencent licence. [Homepage](https://github.com/Tencent-Hunyuan/HunyuanVideo)
- **CogVideoX** - Zhipu AI's open video models, widely used in Diffusers. [Homepage](https://github.com/zai-org/CogVideo)
- **SANA-Video 2.5** - NVIDIA's open video-with-sound model (November 2026, Apache 2.0 base weights; its VAEs carry their own licences). Not yet tested. [HF](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5)

---

## Gotchas

- **`flash_attn` breaks installs.** It is in `requirements.txt`. If it fails to build, install everything else first and `flash_attn` last, as the README says.
- **The README pins nothing for you.** It asks for torch 2.4.0 or newer and leaves the CUDA match to you.
- **720p is not 1280 by 720 for TI2V-5B.** Use `1280*704` or `704*1280`.
- **Memory flags matter on 24GB.** The 5B single-GPU command depends on `--offload_model True --convert_model_dtype --t5_cpu`; drop them and a 24GB card is likely to run out of memory.
- **Prompt extension can call a cloud API.** The README's `--use_prompt_extend` option with the `dashscope` method sends your prompt to Alibaba's DashScope service and needs an API key; a local Qwen model is the documented alternative.
- **No GitHub releases.** The repo publishes no tagged releases; check the "Latest News" list in the README for what changed.
- **`huggingface-cli` is gone.** `huggingface_hub` 2.8 installs only the `hf` command, so use `hf download`; the Wan README still shows `huggingface-cli` (checked 2026-12-24).

---

## Resources

- **Homepage:** https://wan.video
- **Docs:** https://github.com/Wan-Video/Wan2.2#readme
- **Repo:** https://github.com/Wan-Video/Wan2.2
- **Licence:** https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt
- **Model weights:** https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B (and the other `Wan-AI/Wan2.2-*` repos)
- **ComfyUI tutorial:** https://docs.comfy.org/tutorials/video/wan/wan2_2
- **Diffusers weights:** https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
