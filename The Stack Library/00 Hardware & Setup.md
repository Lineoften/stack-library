---
id: ATL003
type: Guide
title: "Hardware & Setup"
description: "What your computer needs to run local AI tools."
tags: [index, setup, hardware]
---

# Hardware & Setup

What you need before installing anything from the Stack Library. Read this once; it saves you a lot of frustration later.

---

## The short version

For a complete local AI stack on your computer:
- **macOS:** Apple Silicon (M1 or newer), 16GB RAM minimum, 32GB+ recommended
- **Windows / Linux:** NVIDIA GPU with 8GB+ VRAM, 16GB+ system RAM, 32GB+ recommended
- **Disk:** 100GB+ free, ideally on an SSD. Models are big.

If your computer is under spec, you can still run small models and CPU-only tools. Most categories have at least one tool that works on modest hardware.

---

## macOS

### What works well
Apple Silicon (M1 / M2 / M3 / M4 / M5) is the best consumer platform for local AI in 2026. Unified memory means the same RAM serves CPU and GPU work. MLX (Apple's framework) is fast. Ollama, ComfyUI, WhisperX, and most of the Stack Library runs well.

### What doesn't work
- Intel Macs - too slow for most modern models. Avoid for AI work.
- Anything that requires CUDA (NVIDIA-specific). You'll need Linux/Windows for those.

### Recommendations
| RAM | What you can do |
|---|---|
| 8GB | Small models only (1-3B parameters). Whisper for transcription. Light use. |
| 16GB | Most 7B models. ComfyUI for SD 1.5 / SDXL Lightning. Daily use. |
| 32GB | 13B models comfortably. Flux for images. Multi-model workflows. |
| 64GB+ | 70B quantized models. Multiple models loaded at once. Pro studio. |

### Required tools
- **Homebrew** (`brew`) - the package manager. Install: https://brew.sh
- **Git** - `brew install git` (often pre-installed)
- **Python 3.11+** - `brew install python@3.11`

### Recommended tools
- **iTerm2** - better terminal than the default
- **Docker Desktop** - needed for some installs (Open WebUI, OpenHands)
- **VS Code** - for Cline and Kilo Code

---

## Windows

### What works well
NVIDIA GPUs are first-class for AI on Windows. Most tools have native or Docker support. Windows Subsystem for Linux (WSL2) handles tools that are Linux-first.

### What doesn't work
- AMD GPUs - getting better with ROCm but still rough. Some tools won't work.
- Intel/integrated GPUs - too weak for most AI workloads.

### Recommendations
| Setup | What you can do |
|---|---|
| 8GB VRAM (RTX 3060 / 4060) | Most 7B models. SDXL. Daily use. |
| 12GB VRAM (RTX 3060 12GB / 4070) | 13B models. Flux. Comfortable. |
| 24GB VRAM (RTX 3090 / 4090) | 30B+ models. Multi-model workflows. Pro setup. |

### Required tools
- **winget** (built into Windows 10+) - primary package manager
- **PowerShell 7+** - recommended over the old Windows PowerShell
- **Git for Windows** - `winget install Git.Git`
- **Python 3.11+** - `winget install Python.Python.3.11`
- **NVIDIA drivers + CUDA Toolkit** - match the CUDA version your tools need (usually 11.8 or 12.x)

### Recommended tools
- **Windows Terminal** - modern multi-tab terminal
- **Docker Desktop for Windows** - needs WSL2 backend
- **VS Code** - for code editor + extensions

---

## Linux

### What works well
The default platform for serious AI work. Most tools are developed and tested on Linux first. Ubuntu 22.04+ is the path of least resistance.

### Required tools
- **apt** (Debian/Ubuntu) or your distro's package manager
- **git** - `sudo apt install git`
- **Python 3.11+** - `sudo apt install python3.11 python3.11-venv`
- **NVIDIA drivers + CUDA** if using an NVIDIA GPU
- **Docker** - for many tools

### Recommendations
Same VRAM tiers as Windows. Linux often gets a little more out of the same GPU.

---

## GPU compatibility matrix

| GPU | macOS | Windows | Linux |
|---|---|---|---|
| Apple Silicon (M1+) | Native (Metal, MLX) | N/A | N/A |
| NVIDIA RTX (CUDA) | N/A | First-class | First-class |
| AMD Radeon (ROCm) | N/A | Limited | Improving |
| Intel Arc | N/A | Experimental | Experimental |
| Integrated / no GPU | CPU only | CPU only | CPU only |

---

## Storage planning

AI models are big. Some examples:
- Llama 3.2 3B (quantized): ~2GB
- Llama 3.1 8B (quantized): ~5GB
- Stable Diffusion XL: ~7GB
- Flux Schnell (FP8): ~12GB
- Llama 3.1 70B (quantized): ~40GB
- A full image gen setup with 10 models + LoRAs: 100GB+ easily

**Rule of thumb:** budget 200GB free disk space for a serious local AI setup. Keep models on an SSD - loading them from a spinning disk is painfully slow.

---

## RAM vs. VRAM (the most common confusion)

- **RAM** = main system memory. Used by everything.
- **VRAM** = video memory on a discrete GPU. Used by GPU work.
- **Unified memory** (Apple Silicon) = RAM that doubles as VRAM. No separate VRAM. This is why a 32GB M2 can run things that need a 24GB GPU on Windows.

When a tool says "needs 12GB," it usually means VRAM on NVIDIA. On a Mac, you need that much unified memory free *plus* enough left over for the OS and your apps. A 16GB Mac runs out fast.

---

## Network setup (rarely needed)

Most tools run entirely on your computer. A few exceptions:
- **Initial model downloads** - multi-GB downloads from HuggingFace, civitai, etc.
- **Open WebUI, OpenHands** - run a local web server, you connect via `localhost:PORT`
- **API-compatible tools** - some expose an OpenAI-compatible REST API on `localhost`

If you want to access your local AI from your phone or another computer on your network, you'll need to either:
- Bind the service to `0.0.0.0` instead of `127.0.0.1`
- Use Tailscale or similar for secure remote access
- Set up port forwarding on your router (not recommended without a VPN)

---

## Before you install anything

Run through this checklist for your computer:
- [ ] You know your platform (macOS / Windows / Linux)
- [ ] You know your hardware tier (RAM, VRAM, free disk)
- [ ] You have a package manager (Homebrew / winget / apt)
- [ ] You have git installed
- [ ] You have Python 3.11+ installed
- [ ] You have at least 50GB of free disk space
- [ ] You have a stable internet connection (initial downloads are large)

Once those are true, you're ready. Start with [[01 Local LLM Runtimes/Ollama]].
