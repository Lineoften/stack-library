---
id: ATL094
type: Tool
title: "Qwen3-VL"
description: "Alibaba's Qwen3-VL family of open-weight vision-language models, from 2B to 235B, that read images, documents and video and can drive a computer or phone screen."
resource: https://github.com/QwenLM/Qwen3-VL
name: Qwen3-VL
homepage: https://github.com/QwenLM/Qwen3-VL
repo: https://github.com/QwenLM/Qwen3-VL
license: Apache 2.0 (code and weights)
platforms: [macOS, Windows, Linux]
needs-gpu: optional for 2B to 8B (Apple Silicon or a mid-range GPU is enough); required for 30B and up
ram: 8GB for 2B and 4B, 16GB for 8B, 32GB+ for 30B-A3B and 32B
difficulty: 2
interface: Ollama, MLX (mlx-vlm), Transformers, vLLM, SGLang
status: on-radar
first-added: 2026-11-11
last-reviewed: 2026-11-11
tags: [vision, multimodal, vlm, document, ocr, video, gui-agent, qwen]
capabilities: [vision, tool-use]
---

# Qwen3-VL

> **What it is.** Alibaba's Qwen3-VL family of open-weight vision-language models, from 2B to 235B, that read images, documents and video and can drive a computer or phone screen.

**The family.** Six sizes: 2B (2.13B parameters), 4B (4.44B), 8B (8.77B) and 32B (33.36B) are dense; 30B-A3B (31.07B total, about 3B active) and 235B-A22B (235.67B total, about 22B active) are mixture-of-experts. Each size comes as an Instruct and a Thinking edition. Quantized builds: Qwen's own FP8 and GGUF repos for all 12 editions; Ollama Q4_K_M, Q8_0 and BF16 tags for all 12; and LM Studio GGUF and MLX builds of the 2B, 4B, 8B, 30B and 32B (per https://huggingface.co/api/models?author=Qwen&search=Qwen3-VL, https://ollama.com/library/qwen3-vl/tags and https://lmstudio.ai/models/qwen3-vl, checked 2026-12-24).

**Capabilities.** Vision · Tool use (per https://lmstudio.ai/models/qwen/qwen3-vl-8b and the other Qwen3-VL pages, checked 2026-12-24). The Thinking editions add step-by-step reasoning; LM Studio's builds are the Instruct editions.

> **Why it exists.** Qwen3-VL is the Qwen team's successor to [[14 Vision & Multimodal/Qwen2.5-VL|Qwen2.5-VL]]. It was released between September and October 2025 in dense sizes (2B, 4B, 8B, 32B) and mixture-of-experts sizes (30B-A3B, 235B-A22B), each as an Instruct and a Thinking edition, with FP8 versions. The README lists a native 256K-token context (expandable to 1M with YaRN), OCR in 32 languages, document parsing with layout, 2D and 3D grounding, long-video understanding and GUI agent use. It is for anyone who wants a capable open vision model they can run locally and use commercially.

---

## What it does for a business

**Use it for.** Pulling fields from invoices, receipts and forms, making scans searchable in many languages, summarising long videos, and drafting alt text for an image library. Run locally, the scans and photos never leave your computer.

**What it saves.** Apache 2.0 for code and weights, so there is no per-page extraction fee.

**Your files.** Runs on your own computer, so scans and photos are not uploaded.

---

## Stop here if…

- You want the newest Qwen vision model. Qwen4-35B-A3B (Apache 2.0, December 2026, text and image input, on Ollama as `qwen4`) is the newest; Qwen3.6 (April 2026) also reads images. Compare before committing to Qwen3-VL (checked 2026-12-24).
- You only need "click to mask" segmentation. That is [[14 Vision & Multimodal/Segment Anything|Segment Anything]] territory, not a VLM.
- You plan to run the 235B model at home. The README's vLLM command for it is written for H100/H200-class GPUs, and the FP8 checkpoint needs NVIDIA H100 or newer with CUDA 12+.
- You are on Ollama older than 0.12.7, which Ollama's library page lists as the minimum for Qwen3-VL.

---

## Try it in 60 seconds

If [[01 Local LLM Runtimes/Ollama|Ollama]] 0.12.7 or newer is running, pull the 8B model (a 6.2GB download, per Ollama's library page) and give it an image path in the prompt.

```bash
ollama run qwen3-vl:8b "Describe this image: ./photo.jpg"
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

The easiest route is Ollama, which runs on Apple Silicon with Metal:

```bash
ollama run qwen3-vl:4b
ollama run qwen3-vl:8b
```

For MLX on Apple Silicon, mlx-vlm supports the model family and mlx-community publishes converted weights:

```bash
pip install -U mlx-vlm
mlx_vlm.generate --model mlx-community/Qwen3-VL-8B-Instruct-4bit --max-tokens 100 --prompt "Describe this image." --image photo.jpg
```

Intel Macs can run the small sizes on CPU through Ollama, slowly.

### Windows

Install Ollama for Windows, then:

```powershell
ollama run qwen3-vl:8b
```

With an NVIDIA GPU, Ollama uses CUDA automatically. For Python work, use the Transformers route in the Linux section.

### Linux

Ollama works as on the other platforms. For Python and serving, the README gives:

```bash
pip install "transformers>=4.57.0"
pip install accelerate
pip install qwen-vl-utils==0.0.14

# optional, for serving and speed
uv pip install -U vllm
pip install -U flash-attn --no-build-isolation
```

The README's minimums are transformers 4.57.0, vLLM 0.11.0 and qwen-vl-utils 0.0.14. Its Transformers example loads the model with `AutoModelForImageTextToText.from_pretrained(..., dtype="auto", device_map="auto")`; swap the 235B model id in that example for a size your GPU can hold, such as `Qwen/Qwen3-VL-8B-Instruct`. The official Docker image is:

```bash
docker run --gpus all --ipc=host --network=host --rm --name qwen3vl -it qwenllm/qwenvl:qwen3vl-cu128 bash
```

---

## First commands that prove it works

```bash
# describe an image
ollama run qwen3-vl:8b "Describe this image: ./photo.jpg"

# read text out of a scanned page
ollama run qwen3-vl:8b "Transcribe all the text in this image: ./invoice.png"

# MLX on Apple Silicon
mlx_vlm.generate --model mlx-community/Qwen3-VL-8B-Instruct-4bit --max-tokens 200 --prompt "List every item and price on this receipt." --image receipt.jpg
```

Success looks like a plain-language description, or the page's text, printed in the terminal. The first run of each model downloads the weights, so allow time.

---

## What you can build

- Invoice, receipt and form extraction into structured fields, without a cloud OCR service
- Searchable text from scans and photos in many languages
- Alt text drafts for an image library, kept on your own computer
- Video summaries and "find the moment where..." search over long recordings
- A screen-reading agent that operates a desktop or phone app, using the project's computer-use and mobile-agent cookbooks

---

## Line of Ten verdict

Not tested by Line of Ten yet. It is for reading scans, documents, screenshots and video on your own computer, in many languages, with an Apache 2.0 licence for commercial use. The 4B and 8B sizes are the ones to try on an ordinary laptop.

What to watch: newer Qwen models (Qwen 3.6 and Qwen 4) also read images, so compare before you commit. The README's examples default to the 235B model, which most computers cannot run. The sources show Apache 2.0 code and Apache 2.0 weights across the sizes checked on Hugging Face, with official support in Ollama and community MLX conversions. Repo activity has been light since January 2026, which fits a model family that has been released and is now being superseded.

---

## Pairs with

- [[01 Local LLM Runtimes/Ollama|Ollama]] - the easiest way to serve the model locally
- [[01 Local LLM Runtimes/MLX|MLX]] - Apple Silicon route through mlx-vlm
- [[02 LLM Chat UIs/Open WebUI|Open WebUI]] - browser chat with image upload, the natural front end
- [[12 Document & OCR/Marker|Marker]] - PDF to Markdown for long documents, alongside the VLM for scans and photos
- [[19 AI Platforms/Hugging Face|Hugging Face]] - where the official weights and the conversions live

---

## Closest alternatives

- **Qwen2.5-VL** - the previous generation, still widely supported. See [[14 Vision & Multimodal/Qwen2.5-VL|Qwen2.5-VL]].
- **Qwen4** - the newest Qwen generation (35B-A3B, Apache 2.0, December 2026), reads images. [Hugging Face](https://huggingface.co/Qwen/Qwen4-35B-A3B) / [Ollama](https://ollama.com/library/qwen4)
- **Gemma 4** - Google's open-weight models with image input, now under Apache 2.0, sizes up to 31B. [Hugging Face](https://huggingface.co/google/gemma-4-31B-it) / [Ollama](https://ollama.com/library/gemma4)

---

## Gotchas

- **Size names hide memory needs.** The 30B-A3B model only activates about 3B parameters per token, but all 30B must still fit in memory (Ollama lists it as a 20GB download).
- **Image resolution drives memory.** The README advises setting pixel budgets to suit your GPU memory; large images and long videos use far more than a single photo.
- **The README's examples default to the 235B model.** Copying them as they are will try to download a model most machines cannot run.
- **Benchmarks are shown only as images** in the README, so there are no figures here. Check the Qwen team's tables and paper directly.
- **Video sampling defaults to 2 frames per second** in the README's settings; long videos produce a lot of tokens.

---

## Resources

- **Homepage:** https://github.com/QwenLM/Qwen3-VL
- **Docs and cookbooks:** https://github.com/QwenLM/Qwen3-VL/tree/main/cookbooks
- **Repo:** https://github.com/QwenLM/Qwen3-VL
- **Weights:** https://huggingface.co/collections/Qwen/qwen3-vl-68d2a7c1b8a8afce4ebd2dbe
- **Ollama:** https://ollama.com/library/qwen3-vl
- **MLX (mlx-vlm):** https://github.com/Blaizzy/mlx-vlm
- **Paper:** https://arxiv.org/abs/2511.21631
- **Community:** GitHub issues on the repo
