---
id: ATL009
type: Tool
title: "MLX"
description: "Apple's machine learning framework, designed from scratch for Apple Silicon's unified memory architecture."
resource: https://ml-explore.github.io/mlx/
name: MLX
homepage: https://ml-explore.github.io/mlx/
repo: https://github.com/ml-explore/mlx
license: MIT
platforms: [macOS, Linux]
needs-gpu: false
ram: 16GB recommended (32GB+ for larger models)
difficulty: 2
interface: Python library + CLI
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [mac-native, apple-silicon, fast, python]
---

# MLX

> **What it is.** Apple's machine learning framework, designed from scratch for Apple Silicon's unified memory architecture.

> **Why it exists.** Generic ML frameworks (PyTorch, TensorFlow) treat the Mac as a second-class citizen - they were built for NVIDIA GPUs with separate VRAM. MLX is Apple's answer: a framework that uses unified memory natively, eliminates CPU-GPU copies, and runs models 30-50% faster than equivalent PyTorch code on the same Mac. Combined with the `mlx-lm` package, it's the fastest way to run LLMs on Apple Silicon.

---

## What it does for a business

**Use it for.** Running AI models faster on an Apple Silicon Mac you already own: a private assistant, drafting and summarising, and batch jobs such as transcribing a backlog of recordings. Nothing leaves the computer.

**What it saves.** It uses the Mac's own memory, so there are no per-token charges. It runs models 30 to 50 percent faster than the usual PyTorch route on the same Mac, which shortens long batch jobs.

**Your files.** Everything runs on the Mac. Models download once; after that nothing needs the internet and nothing is sent anywhere.

---

## Stop here if…

- You're not on Apple Silicon (M1, M2, M3, M4 or newer) running macOS 14 or newer. MLX won't run on Intel Macs or Windows. (MLX also ships Linux packages, a CUDA backend and a CPU-only build, but the Apple Silicon speed story in this card is Mac-only.)
- You're happy with [[Ollama]]'s speed. MLX is faster but requires more setup. For most users, Ollama is sufficient.
- You're allergic to Python. MLX is Python-first; using it well means writing some code.

---

## Try it in 60 seconds

```bash
pip install mlx-lm
mlx_lm.generate --model mlx-community/Llama-3.2-3B-Instruct-4bit --prompt "Write a haiku about silicon."
```

The model downloads on first run, then generates. You'll feel the speed difference if you've used Ollama on the same Mac.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Apple Silicon required on Mac, with macOS 14 or newer and a native Python 3.10 or newer (per the install docs, checked 2026-11-10).

```bash
# install via pip (use a venv ideally)
python3 -m venv mlx-env
source mlx-env/bin/activate
pip install mlx mlx-lm
```

Verify:
```bash
python -c "import mlx.core as mx; print(mx.default_device())"
# should print: Device(gpu, 0)
```

### Windows

Not supported. MLX requires Apple Silicon.

### Linux

Supported for MLX itself: `pip install mlx[cuda12]` (or `mlx[cuda13]`) for NVIDIA GPUs, `pip install mlx[cpu]` for CPU-only. Needs glibc 2.35+ and Python 3.10+. Source: https://ml-explore.github.io/mlx/build/html/install.html. Not tested by Line of Ten.

---

## First commands that prove it works

```bash
# generate text from a pre-converted MLX model
mlx_lm.generate \
  --model mlx-community/Llama-3.2-3B-Instruct-4bit \
  --prompt "Explain unified memory in one paragraph." \
  --max-tokens 200

# serve a model as an OpenAI-compatible API
mlx_lm.server --model mlx-community/Llama-3.2-3B-Instruct-4bit

# then in another terminal, hit it like ChatGPT:
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "default",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

The `mlx-community` HuggingFace org hosts pre-converted models. Browse them: https://huggingface.co/mlx-community

---

## What you can build

- A faster local chat backend than Ollama on Apple Silicon
- A fine-tuning pipeline for specialized models (MLX supports LoRA training out of the box)
- Custom inference workflows in Python with direct GPU memory access
- Whisper transcription faster than [[WhisperX]] in some cases (via `mlx-whisper`)
- Stable Diffusion at speed (via `mlx-examples/stable_diffusion`)

---

## Line of Ten verdict

The pick when speed matters on Apple Silicon. Use [[LM Studio]] for an easy local server, MLX when speed wins, and [[Ollama]] as the open-source choice. For batch transcription jobs, or anything where you'd let an LLM grind for hours, MLX cuts the total time by 30-50% on Apple Silicon.

The trade-off: more setup. Python environments, model conversion (or downloading pre-converted ones from `mlx-community`). For one-off chat, Ollama wins. For production workflows, MLX wins.

---

## Pairs with

- [[Ollama]] - when convenience matters more than speed
- [[02 LLM Chat UIs/Open WebUI|Open WebUI]] - can point at MLX's OpenAI-compatible server
- [[WhisperX]] - `mlx-whisper` is a faster alternative for the transcription step on Apple Silicon
- [[Aider]] - can be configured to call MLX's API endpoint

---

## Closest alternatives

- **[[Ollama]]** - Easier to use, slightly slower on Apple Silicon. The default for most users.
- **llama.cpp with Metal backend** - Lower level, more control. [Homepage](https://github.com/ggml-org/llama.cpp)
- **PyTorch with MPS backend** - Generic but slower than MLX. [Homepage](https://pytorch.org)

---

## Gotchas

- **Built for the Mac.** The unified-memory speed advantage is Apple Silicon only. Linux CUDA and CPU builds now exist, but Windows is not supported.
- **Python ecosystem dependencies.** You'll deal with venvs, pip, occasional package conflicts. Use `uv` for faster installs.
- **Model conversion overhead.** Some models you want aren't on `mlx-community` and need converting. Possible but adds friction.
- **Less polish than Ollama.** No tray icon, no GUI, no auto-restart. It's a library and a CLI.
- **Memory usage isn't always intuitive.** Activity Monitor shows GPU memory under the unified pool. Some workflows leak; restart the Python process if you see RAM not freeing.

---

## Resources

- **Homepage:** https://ml-explore.github.io/mlx/
- **Repo:** https://github.com/ml-explore/mlx
- **mlx-lm (for LLMs):** https://github.com/ml-explore/mlx-lm
- **mlx-examples (Whisper, SD, more):** https://github.com/ml-explore/mlx-examples
- **mlx-community models on HF:** https://huggingface.co/mlx-community
- **Discussions:** https://github.com/ml-explore/mlx/discussions
