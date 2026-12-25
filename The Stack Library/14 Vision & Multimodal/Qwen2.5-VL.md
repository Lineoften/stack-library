---
id: ATL050
type: Tool
title: "Qwen2.5-VL"
description: "Alibaba's open vision-language model family. Sizes 3B / 7B / 32B / 72B. Reads images, screenshots, PDFs, charts, and handwritten text. Apache 2.0 license for the 7B and 32B sizes; the 3B and 72B sizes use Qwen's own licences. Good at vision Q&A, document reading and code-friendly structured output. Newer Qwen generations (Qwen3-VL, Qwen4) have since come out."
resource: https://qwenlm.github.io/blog/qwen2.5-vl/
name: Qwen2.5-VL
homepage: https://qwenlm.github.io/blog/qwen2.5-vl/
repo: https://github.com/QwenLM/Qwen3-VL
license: Apache 2.0 for 7B and 32B; Qwen's own licences for 3B and 72B
platforms: [macOS, Windows, Linux]
needs-gpu: optional (GPU/MPS recommended for 32B+)
ram: 8GB for 3B, 16GB for 7B, 48GB+ for 32B at Q4
difficulty: 2
interface: Ollama, llama.cpp, MLX, Transformers, vLLM
status: in-production
first-added: 2026-05-26
last-reviewed: 2026-11-10
tags: [vision, multimodal, vlm, document, ocr, cv, qwen]
capabilities: [vision]
---

# Qwen2.5-VL

> **Note (checked 2026-11-10):** the GitHub repo `QwenLM/Qwen2.5-VL` now redirects to `QwenLM/Qwen3-VL`. The successor Qwen3-VL family (Apache 2.0, from October 2025) is in the Ollama library as `qwen3-vl` (2b, 4b, 8b, 30b, 32b, 235b). The `qwen2.5vl` Ollama tags (3b, 7b, 32b, 72b) are still listed. Sources: https://github.com/QwenLM/Qwen3-VL, https://ollama.com/library/qwen3-vl

> **What it is.** Alibaba's open vision-language model family. Sizes 3B / 7B / 32B / 72B. Reads images, screenshots, PDFs, charts, and handwritten text. Apache 2.0 license for the 7B and 32B sizes; the 3B and 72B sizes use Qwen's own licences. Good at vision Q&A, document reading and code-friendly structured output. Newer Qwen generations (Qwen3-VL, Qwen4) have since come out.

**The family.** Four sizes: 3B (3.75B parameters), 7B (8.29B), 32B (33.45B) and 72B (73.41B), counted with the vision encoder. Quantized builds: Qwen's own AWQ build for each size, lmstudio-community GGUF builds for each size, mlx-community MLX builds, and Ollama Q4_K_M, Q8_0 and FP16 tags for each size (per https://huggingface.co/api/models?author=Qwen&search=Qwen2.5-VL, https://huggingface.co/api/models?author=lmstudio-community&search=Qwen2.5-VL and https://ollama.com/library/qwen2.5vl/tags, checked 2026-12-24).

**Capabilities.** Vision (per https://lmstudio.ai/models/qwen2.5-vl, checked 2026-12-24). LM Studio does not tag it for tool use or reasoning.

> **Why it exists.** Most "chat with images" workflows still bounce through GPT-4V or Claude because open models lagged on document understanding and structured output. Qwen2.5-VL closed that gap. The 7B variant runs on a computer with 16 GB of memory and handles real document work (CVs, invoices, reports, screenshots) competently. The 32B is closer to frontier quality and runs on a computer with 48 GB or more. Critical for anyone who wants document-aware AI without sending the document to a cloud API.

---

## What it does for a business

**Use it for.** Reading invoices, receipts, forms, CVs, screenshots and charts into structured data; turning PDF pages into text; and writing alt-text for a folder of images. Images and documents never leave your computer, so private paperwork stays private.

**What it saves.** Replaces a per-page cloud OCR or extraction service. The 7B and 32B models are Apache 2.0. The 3B and 72B models use Qwen's own licences, so check those before commercial use.

**Your files.** Images and documents stay on your computer when you run it locally.

---

## Stop here if…

- You only need image generation - this model analyzes images, it doesn't create them
- You're on under 16GB RAM and don't want to use the 3B (which is real but rougher)
- Your only use case is "click to mask" - that's [[Segment Anything]] territory, not a VLM
- You need true file editing (open a docx, edit it, save it back). A VLM is part of the loop but you still need a runner that knows how to write files - Open WebUI's code interpreter, Cline, aider, or similar

---

## Try it in 60 seconds

If you already have [[01 Local LLM Runtimes/Ollama|Ollama]] running:

```bash
ollama pull qwen2.5vl:7b
ollama run qwen2.5vl:7b "describe this image" < /path/to/image.jpg
```

That's the entire setup. Image goes in via stdin (or use the Ollama desktop app for drag-and-drop). The model returns text.

For document work specifically:

```bash
ollama run qwen2.5vl:7b "extract every job title and date range from this CV as a JSON array" < cv.png
```

If the CV is a PDF, convert one page at a time first: `magick -density 200 cv.pdf cv-%d.png` (ImageMagick) or `pdftoppm` (poppler).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

The easy path is Ollama:

```bash
brew install ollama          # if not already installed
ollama pull qwen2.5vl:7b     # ~6GB Q4 quant
# or for higher quality on bigger Macs:
ollama pull qwen2.5vl:32b    # ~21GB Q4, needs 32GB+ RAM realistically
```

For Apple Silicon native (faster, lower memory) use MLX:

```bash
pip3 install mlx-vlm
python3 -m mlx_vlm.generate \
  --model mlx-community/Qwen2.5-VL-7B-Instruct-4bit \
  --image cv.png \
  --prompt "extract the candidate's work history"
```

MLX is meaningfully faster than llama.cpp on M-series for VLMs because vision encoders benefit from Apple's unified memory layout.

### Windows

```powershell
# Ollama desktop installer:
# https://ollama.com/download/windows
ollama pull qwen2.5vl:7b
```

For CUDA-native via Transformers (faster on NVIDIA):

```powershell
pip install transformers torch accelerate qwen-vl-utils
```

Then a 20-line Python script per the HuggingFace model card.

### Linux

Same as macOS for Ollama. For raw performance via vLLM on a GPU server:

```bash
pip install vllm
vllm serve Qwen/Qwen2.5-VL-7B-Instruct --port 8000
```

That gives you an OpenAI-compatible API endpoint you can point any client at.

---

## First commands that prove it works

**Plain image Q&A:**
```bash
ollama run qwen2.5vl:7b
>>> /image ./desk-photo.jpg what objects are on this desk
```

**Document structure extraction:**
```bash
ollama run qwen2.5vl:7b
>>> /image ./invoice.png return this invoice as JSON with fields: vendor, date, line_items (array of {description, qty, price}), total
```

**CV reading:**
```bash
ollama run qwen2.5vl:7b
>>> /image ./resume.png list every job title, employer, and dates. format as markdown table
```

**UI screenshot triage:**
```bash
ollama run qwen2.5vl:7b
>>> /image ./error-screenshot.png what is the error and what likely caused it
```

If you get a coherent answer for each of these, the model is working. The CV/document outputs are where it earns its keep.

---

## What you can build

- **CV/resume rewriting pipelines.** Vision reads the existing CV, LLM rewrites a section, code interpreter regenerates the docx. The model is one piece of a 3-step loop.
- **Invoice and receipt extraction** into structured JSON, then into a spreadsheet.
- **Screenshot-driven bug reports.** Drop a screenshot, get a written description of what's broken.
- **PDF to markdown conversion** for ingestion into Obsidian or a RAG pipeline.
- **Form digitisation** - handwritten or printed forms into structured fields.
- **Compliance review** - scan a contract, surface specific clauses or anomalies.
- **Visual QA over generated images** - "does this UI match the design spec?"
- **Documentation captioning** - generate alt-text for a folder of screenshots in batch.

---

## Line of Ten verdict

This is the model to hand people when they ask "what local AI can I actually use for work?" It crosses the line from "tech demo" to "I'd use this every day." The 7B at Q4 on a 16 GB computer runs at a usable speed, reads real documents accurately, and follows structured-output instructions reliably enough to feed into downstream code.

For document work specifically, Qwen2.5-VL + Open WebUI + the code interpreter is the practical local stack as of mid-2026. The model reads the document. The interpreter executes whatever python-docx, reportlab, or pandoc operation the model writes. The user sees the finished file. No cloud, no subscription, no data leaving your computer.

The 32B is meaningfully smarter on long, dense documents (multi-page reports, contracts) and worth the upgrade if your computer has 48 GB or more. The jump from 7B to 32B is bigger than the jump from 32B to 72B for typical document work.

It is not the pick for pure chat (text-only models are faster) or for design work (SAM and image generators do different jobs). But for any workflow where the input is "a picture of something" and the output is "structured information about it", this is the default.

---

## Pairs with

- [[01 Local LLM Runtimes/Ollama|Ollama]] - the easiest way to serve the model locally
- [[02 LLM Chat UIs/Open WebUI|Open WebUI]] - browser UI with code interpreter, the natural front-end
- **MLX** - Apple Silicon native, faster than Ollama on M-series for VLMs
- **vLLM** - if you have a CUDA box, this is the high-throughput server
- **Cline** / **aider** - agentic coding tools that can drive the model to actually edit docx/pdf files
- [[Marker]] - PDF to markdown conversion, runs cleaner side-by-side than asking the VLM to do it

---

## Closest alternatives

- **InternVL 3** - Document-focused VLM family from OpenGVLab. Often beats Qwen2.5-VL on OCR-heavy tasks and scanned forms. 8B / 38B / 78B sizes. Succeeded by InternVL3.5 (August 2025). [Homepage](https://github.com/OpenGVLab/InternVL)
- **Llama 4 Scout / Maverick** - Meta's mid-2025 multimodal MoE models. Strong, big context. Scout fits a 64 GB computer at Q4. [Homepage](https://www.llama.com)
- **Pixtral 12B** - Mistral's vision model. Clean instruction following, smaller than Qwen 32B. [Homepage](https://huggingface.co/mistralai/Pixtral-12B-2409)
- **Gemma 4** - Google's multimodal, now Apache 2.0, sizes up to 31B (replaces Gemma 3). [Hugging Face](https://huggingface.co/google/gemma-4-31B-it)
- **MiniCPM-V 2.6** - 8B, very efficient, decent quality. The "runs on a phone" option. The current release is MiniCPM-V 4.7 (1B and 35B-A3B). [Homepage](https://github.com/OpenBMB/MiniCPM-V)
- **Molmo 7B / 72B** - Allen AI. Strong on pointing and grounding (telling you *where* in the image something is). Molmo2 followed in December 2025, and Molmo3 (4B and 8B, Apache 2.0) in November and December 2026. [Homepage](https://molmo.allenai.org/) / [Molmo2 repo](https://github.com/allenai/molmo2) / [Molmo3 8B](https://huggingface.co/allenai/Molmo3-8B)
- **DeepSeek-VL2** - MoE vision model, strong reasoning. [Homepage](https://github.com/deepseek-ai/DeepSeek-VL2)

For CV / document editing specifically: Qwen2.5-VL is the all-rounder default. InternVL 3 is the upgrade if you hit Qwen on a hard OCR case.

---

## Gotchas

- **The model reads images, not files directly.** A docx or pdf must be rendered to PNG first. Open WebUI does this automatically when you drag in a PDF; raw Ollama CLI does not.
- **Big images get downscaled.** Default max is ~1280px on the long edge. Tiny text on a high-DPI scan can drop below the legibility threshold. Crop to the relevant region for dense documents.
- **Multi-page PDFs:** the model handles one page at a time. For a long CV or report, split first and either run page-by-page or stitch pages into one tall image.
- **Q4 quants are visibly worse on dense text.** If a CV has small fonts or two-column layouts, jump to Q5_K_M or Q8 before assuming the model can't read it.
- **Ollama's `qwen2.5vl` tag tracks the latest revision.** Pin to a specific tag (`qwen2.5vl:7b-q4_K_M`) for reproducibility.
- **JSON-mode is reliable but not perfect.** For high-stakes extraction (financials, legal) validate the schema downstream and re-prompt on schema failures.
- **The model is not a layout engine.** It cannot tell you "this text is at pixel (340, 220)" reliably - Molmo is better at grounding/pointing. Qwen2.5-VL tells you *what* is in the image, not exactly *where*.
- **On Apple Silicon under Ollama**, MLX is faster than the default llama.cpp backend for VLMs. Worth setting up if you use the model daily.

---

## Resources

- **Model card (7B):** https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- **Model card (32B):** https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- **Ollama library page:** https://ollama.com/library/qwen2.5vl
- **MLX community builds:** https://huggingface.co/mlx-community?search_models=Qwen2.5-VL
- **GitHub repo (now Qwen3-VL, old URL redirects):** https://github.com/QwenLM/Qwen3-VL
- **Blog announcement:** https://qwenlm.github.io/blog/qwen2.5-vl/
- **Cookbooks (vision Q&A patterns):** https://github.com/QwenLM/Qwen3-VL/tree/main/cookbooks
