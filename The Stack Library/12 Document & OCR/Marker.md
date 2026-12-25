---
id: ATL046
type: Tool
title: "Marker"
description: "A tool that converts PDFs (and other documents) into clean markdown. Handles equations, tables, formatting, and layout."
resource: https://github.com/datalab-to/marker
name: Marker
homepage: https://github.com/datalab-to/marker
repo: https://github.com/datalab-to/marker
license: Apache 2.0 (code) / modified OpenRAIL-M (weights; free for research, personal use and startups under $5M funding or revenue)
platforms: [macOS, Windows, Linux]
needs-gpu: optional (GPU faster but CPU works)
ram: 8GB minimum, 16GB comfortable
difficulty: 2
interface: CLI + Python
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [ocr, document, pdf, markdown, research]
---

# Marker

> **Correction 2026-11-10.** The repo moved to https://github.com/datalab-to/marker (old VikParuchuri links redirect). The code is now Apache 2.0, not GPL v3; the model weights use a modified OpenRAIL-M licence, free for research, personal use and startups under $5M funding or revenue, paid above that (README, "Commercial usage"). Marker 2.1.0 (29 October 2026) runs OCR and layout through a surya vision model served by a local inference server: llama.cpp on CPU and Apple Silicon, vLLM in Docker on NVIDIA. Commands below are updated to match.

> **What it is.** A tool that converts PDFs (and other documents) into clean markdown. Handles equations, tables, formatting, and layout.

> **Why it exists.** PDFs are designed for printing, not for machines. Extracting text with naive tools (pdftotext, PyPDF2) produces broken output - columns mashed together, tables destroyed, equations garbled. Marker uses AI-driven layout detection to do this right: preserves headings, tables become markdown tables, equations become LaTeX, code blocks stay together. The result is markdown that downstream AI tools (RAG, summaries, analysis) can actually use.

---

## What it does for a business

**Use it for.** Turning PDFs into clean, searchable text with tables and equations intact: archives of reports, contracts and papers, ready for search or a document assistant.

**What it saves.** Replaces a per-page cloud document service. The code is Apache 2.0. The model weights are free for personal use, research and startups under 5 million dollars in funding or revenue, so check them if you are larger.

**Your files.** Documents are converted on your computer. They are not uploaded, which suits contracts and confidential reports.

---

## Stop here if…

- You only ever work with already-clean text files - Marker is overkill
- You need real-time / streaming processing - Marker is batch
- You need extraction of *form fields* specifically - Marker focuses on prose/document content

---

## Try it in 60 seconds

```bash
pip install marker-pdf
marker_single your_document.pdf --output_dir .
```

Output appears in `./your_document/`: clean markdown plus any extracted images. Without `--output_dir` it goes to a `conversion_results` folder inside the marker install.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# create a venv (recommended)
python3 -m venv marker-env
source marker-env/bin/activate

# install (needs Python 3.10+)
pip install marker-pdf

# OCR needs the llama.cpp server binary on CPU / Apple Silicon
brew install llama.cpp
```

### Windows

```powershell
python -m venv marker-env
marker-env\Scripts\activate

# install PyTorch with CUDA first if you want GPU acceleration
# (marker 2.x needs torch 2.7 or newer, which has no cu121 build)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128

pip install marker-pdf
```

For OCR on NVIDIA, marker spawns a vLLM server in Docker (needs Docker plus the NVIDIA Container Toolkit); on CPU it uses llama.cpp's `llama-server` from https://github.com/ggml-org/llama.cpp/releases.

### Linux

```bash
python3 -m venv marker-env
source marker-env/bin/activate

# CUDA PyTorch for NVIDIA (marker 2.x needs torch 2.7 or newer)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128

pip install marker-pdf
```

OCR on NVIDIA runs through vLLM in Docker (Docker plus the NVIDIA Container Toolkit); on CPU, install llama.cpp's `llama-server`.

---

## First commands that prove it works

```bash
# convert one PDF
marker_single document.pdf

# convert a folder
marker pdfs_folder/ output_folder/

# specify output format (markdown is default; also json, html, chunks)
marker_single document.pdf --output_format json

# OCR is multilingual automatically; the old --languages flag is gone
# fast mode is the default on CPU/MPS, balanced on GPU
marker_single document.pdf --mode balanced

# enable LLM-enhanced cleanup (Gemini by default; Claude, OpenAI, Ollama and others via --llm_service)
marker_single document.pdf --use_llm --llm_service=marker.services.claude.ClaudeService --claude_api_key YOUR_KEY

# verbose output for debugging
marker_single document.pdf --debug
```

Output structure for a single file:

```
document/
├── document.md            # clean markdown
├── document_meta.json     # metadata
└── *.png                  # extracted images, referenced from the markdown
```

---

## What you can build

- A PDF-to-markdown pipeline for research processing
- Pre-processing for [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]] (cleaner input = much better RAG)
- An archive converter: turn a folder of PDFs into searchable markdown
- A LaTeX export for academic papers (Marker preserves equations)
- A document summarizer pipeline (Marker, then LLM)
- A scraping post-processor: convert downloaded PDF reports into manipulable text

---

## Line of Ten verdict

A quiet workhorse. Make it the first step whenever a folder of research PDFs goes into [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]] or into an LLM's context. RAG answers get much better than with AnythingLLM's built-in PDF extraction.

For documentary research (extracting quotes and facts from reports), Marker turns "wrestling with the PDF" into "reading the markdown." Time savings compound.

The optional `--use_llm` mode (calls Claude or GPT to clean up tough cases like fuzzy scanned text) is worth the cost for difficult documents. For batch processing, leave it off and trust the default pipeline.

Vik Paruchuri (the author, also of [Surya](https://github.com/datalab-to/surya)) is a credible OCR maintainer. Active project, regular updates.

---

## Pairs with

- [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]] - pre-process PDFs with Marker before ingesting
- [[Ollama]] - feed the markdown into local LLMs for summary, extraction, Q&A
- Surya - Marker uses Surya internally for OCR/layout

---

## Closest alternatives

- **Surya** - The OCR engine Marker uses internally. Use Surya directly if you only need OCR. [Homepage](https://github.com/datalab-to/surya)
- **Docling (IBM)** - Supports more formats (PowerPoint, Word). [Homepage](https://github.com/docling-project/docling)
- **MinerU** - Academic paper specialist. [Homepage](https://github.com/opendatalab/MinerU)
- **Unstructured** - Many-format library. [Homepage](https://unstructured.io)
- **Reducto / LlamaParse (cloud)** - Commercial leaders, higher quality on complex docs.
- **Tesseract** - Classic OCR, no layout intelligence. [Homepage](https://github.com/tesseract-ocr/tesseract)

---

## Gotchas

- **Processing time is significant on CPU.** A 50-page document can take 5+ minutes on a CPU. With GPU, much faster.
- **Licence (corrected 2026-11-10; this line used to say GPL v3).** Code is Apache 2.0. The model weights are under a modified OpenRAIL-M licence: free for research, personal use and startups under $5M funding or revenue; larger commercial use needs a paid licence from Datalab.
- **Equations are LaTeX-ified.** Great for academic use, requires LaTeX renderer downstream to display.
- **Scanned PDFs vs native PDFs.** Marker handles both, but scanned-only PDFs lean harder on the OCR layer and quality varies more.
- **Image extraction can produce many files.** A long PDF with figures generates dozens of PNGs alongside the markdown.
- **The `--use_llm` mode** is excellent but adds cost per page (API calls). Use selectively for difficult documents.

---

## Resources

- **Repo:** https://github.com/datalab-to/marker
- **Companion: Surya (the OCR engine):** https://github.com/datalab-to/surya
- **Companion: datalab (web UI, paid):** https://www.datalab.to
- **Issues / discussions:** https://github.com/datalab-to/marker/issues
