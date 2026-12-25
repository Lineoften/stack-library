---
id: ATL052
type: Category Overview
title: "Vision & Multimodal - Overview"
description: "AI that sees: image understanding, segmentation, object detection, image-to-text, document reading."
category: Vision & Multimodal
tier: Emerging
last-reviewed: 2026-11-10
tags: [overview, vision, multimodal, segmentation, vlm, document]
---

# 14 Vision & Multimodal - overview

AI that sees: image understanding, segmentation, object detection, image-to-text, document reading. Different from [[03 Image Generation/_ Overview|image generation]] - these tools analyze images rather than create them.

---

## The problem this category solves

You have images, and you want the AI to understand them. Examples:
- "Describe what's in this photo" (vision-language)
- "Cut out the subject from this image" (segmentation)
- "Find all the cars in this video frame" (object detection)
- "Tell me what's in this UI screenshot" (multimodal LLM)

This category is broader than most - it spans pure computer vision (older, well-defined) and modern vision-language models (newer, LLM-style).

---

## The field in 2026

**Segment Anything (SAM) dominates segmentation.** Meta's open model that can cut out any object in an image with a click or text prompt. Line of Ten's pick - invaluable for design work (background removal, mask creation, isolation).

**Qwen2.5-VL is Line of Ten's pick for vision-language work.** Alibaba's open family (3B / 7B / 32B / 72B; Apache 2.0 for 7B and 32B, Qwen's own licences for 3B and 72B). Newer Qwen generations have since come out with vision: [[Qwen3-VL]], Qwen3.6 (April 2026) and Qwen4-35B-A3B (Apache 2.0, December 2026, on Ollama as `qwen4`); Line of Ten has not tested them as vision models yet. The 7B runs comfortably on a computer with 16 GB of memory and handles real document work (CVs, invoices, screenshots). The 32B is close to frontier quality with 48 GB or more.

**InternVL 3** (now InternVL3.5, August 2025) is the document specialist. Often beats Qwen on OCR-heavy work, scanned forms, and dense text. The upgrade you reach for when Qwen struggles on a hard case.

**Llama 4 Scout / Maverick** are Meta's mid-2025 multimodal MoE models. Scout fits a computer with 64 GB. Worth tracking; not tested by Line of Ten yet.

**Pixtral 12B** is Mistral's vision model - smaller than Qwen 32B, clean instruction following. Solid alternative.

**Gemma 4** is Google's multimodal release, now under Apache 2.0, sizes up to 31B. It replaces Gemma 3.

**Florence-2** remains Microsoft's small lightweight vision model. OCR, captioning, grounding (object detection), segmentation in one package. Good for embedding in pipelines where a full VLM is overkill.

**Molmo (Allen AI)** is the pick if you specifically need *pointing/grounding* (where in the image is the thing). Different niche from "describe this image".

**LLaVA** is the original open VLM. Now overtaken. Reference only.

**YOLO and GroundingDINO** are object-detection workhorses. YOLO is fastest (real-time). GroundingDINO accepts text prompts ("find all dogs").

**Line of Ten's picks:** SAM for design cutouts. Qwen2.5-VL 7B via Ollama for any document / CV / screenshot reading - the workhorse. Worth trying, not tested by Line of Ten yet: InternVL 3 as the OCR fallback and Florence-2 inside pipelines. Vision-language models are now the dominant story in this category, not segmentation.

**Capabilities on the cards.** [[Qwen2.5-VL]]: Vision. [[Qwen3-VL]]: Vision · Tool use. [[Segment Anything]]: Vision (masks, not chat). Tags as LM Studio shows them, or from the model card where LM Studio has no page.

---

## Start here

- **Need to cut out / mask objects in images?** Use [[Segment Anything]]
- **Want to read CVs, invoices, screenshots, or "chat with images"?** Use [[Qwen2.5-VL]] via [[01 Local LLM Runtimes/Ollama|Ollama]] (or its successor [[Qwen3-VL]], not tested by Line of Ten yet)
- **Need to read scanned PDFs / forms / dense text accurately?** Use InternVL 3 (homepage below) - fall back to Qwen if InternVL fails
- **Need lightweight vision inside a pipeline?** Use Florence-2 (homepage below)
- **Need to know *where* in an image something is (pointing/grounding)?** Use Molmo (homepage below)
- **Real-time object detection?** Use YOLO (homepage below)

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Segment Anything]] | 3 | All | Apache 2.0 | **Yes - in-production** | Click-to-cutout. Design essential. |
| [[Qwen2.5-VL]] | 2 | All (via Ollama) | Apache 2.0 (7B/32B); Qwen licence (3B/72B) | **Yes - in-production** | Default open VLM. Reads documents, CVs, screenshots. |
| [[Qwen3-VL]] | 2 | All (via Ollama, MLX) | Apache 2.0 | On-radar | Successor to Qwen2.5-VL, 2B to 235B. |
| **InternVL 3** | 3 | All | MIT | On-radar | Document specialist - best on OCR-heavy work. Latest family InternVL3.5 (August 2025). [Homepage](https://github.com/OpenGVLab/InternVL) |
| **Llama 4 Scout** | 3 | All | Llama Community | On-radar | Meta's mid-tier multimodal MoE. [Homepage](https://www.llama.com) |
| **Pixtral 12B** | 3 | All | Apache 2.0 | On-radar | Mistral's vision model. [Homepage](https://huggingface.co/mistralai/Pixtral-12B-2409) |
| **[[Gemma 4]]** | 1 | All (via Ollama or LM Studio) | Apache 2.0 | In production (as a local LLM) | Google's open multimodal, up to 31B. [HF](https://huggingface.co/google/gemma-4-31B-it) |
| **Qwen4-35B-A3B** | 3 | All (via Ollama, MLX) | Apache 2.0 | On-radar | Newest Qwen, text and image, December 2026. [HF](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| **MiniCPM-V 2.6** | 3 | All | Apache 2.0 | On-radar | Tiny, runs anywhere. Current release MiniCPM-V 4.7 (1B, 35B-A3B). [Homepage](https://github.com/OpenBMB/MiniCPM-V) |
| **Molmo** | 3 | All | Apache 2.0 | On-radar | Strong pointing/grounding. Molmo2 released December 2025, Molmo3 (4B, 8B) November and December 2026. [Homepage](https://molmo.allenai.org/) |
| **Florence-2** | 3 | All | MIT | On-radar | Microsoft's lightweight all-rounder. [Homepage](https://huggingface.co/microsoft/Florence-2-large) |
| **YOLO** | 2 | All | AGPL v3 | No | Real-time object detection. [Homepage](https://github.com/ultralytics/ultralytics) |
| **GroundingDINO** | 3 | All | Apache 2.0 | No | Text-prompted object detection. [Homepage](https://github.com/IDEA-Research/GroundingDINO) |
| **DeepSeek-VL2** | 4 | Linux mostly | Custom | No | MoE vision, strong reasoning, less polish. [Homepage](https://github.com/deepseek-ai/DeepSeek-VL2) |
| **LLaVA** | 3 | All | Apache 2.0 | No (overtaken) | Original open VLM. Reference only. [Homepage](https://github.com/haotian-liu/LLaVA) |
| **CLIP** | 3 | All | MIT | No (foundational) | Image-text matching. [Homepage](https://github.com/openai/CLIP) |

---

## Field watch - emerging

- **SAM 2** - successor to SAM, adds video. Already widely used.
- **SAM 3 / SAM 3.1** - Meta's next segmentation release (November 2025; SAM 3.1 on 2026-03-27). Uses the SAM License, not Apache 2.0; weights gated on Hugging Face. [Repo](https://github.com/facebookresearch/sam3)
- **Llama 4 Maverick** - the bigger Llama 4 multimodal. Cloud-only practical for now on consumer hardware.

---

## Last reviewed

2026-11-10.
