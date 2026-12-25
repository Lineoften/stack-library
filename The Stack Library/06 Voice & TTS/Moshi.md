---
id: ATL120
type: Model
title: "Moshi"
description: "Kyutai's open speech-to-speech model: you talk, it listens and answers out loud at the same time, in real time, on your own computer."
resource: https://github.com/kyutai-labs/moshi
name: Moshi
homepage: https://kyutai.org
repo: https://github.com/kyutai-labs/moshi
license: "CC-BY-4.0 (weights); MIT (Python code and web client) and Apache-2.0 (Rust backend)"
platforms: ["macOS (Apple Silicon, via MLX)", "Linux (NVIDIA)"]
needs-gpu: true (Apple Silicon through MLX, or an NVIDIA GPU; the PyTorch version needs about 24 GB of GPU memory)
ram: MLX downloads are 5.2 GB (4-bit), 8.6 GB (8-bit) and 15.8 GB (bf16)
difficulty: 3
interface: Python (moshi_mlx, moshi) with a command line and a local web UI; Rust server
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, speech-to-speech, voice-agent, full-duplex, real-time, mlx, mac-native]
capabilities: []
---

# Moshi

> **What it is.** Kyutai's open speech-to-speech model: you talk, it listens and answers out loud at the same time, in real time, on your own computer.

**The family.** One model size: a 7B temporal transformer with a small depth transformer, 7.69B parameters in all, plus Mimi, Kyutai's streaming speech codec. It comes in two voices, Moshika (female) and Moshiko (male). Every voice has quantized builds: MLX 4-bit and 8-bit (and bf16) for Apple Silicon, Candle 8-bit (and bf16) for the Rust server, and an experimental PyTorch 8-bit next to bf16. Kyutai also publishes MoshiVis, which adds about 600M parameters so Moshi can talk about an image, and MoshiRAG, which looks facts up while it talks (per https://github.com/kyutai-labs/moshi and https://huggingface.co/api/models?author=kyutai&search=moshi, checked 2026-12-24).

**Capabilities.** Moshi itself has none of the LM Studio tags (Vision, Tool use, Reasoning). The separate MoshiVis variant adds image input.

> **Why it exists.** Most voice assistants chain three models: speech to text, a language model, then text to speech. That adds delay and loses tone. Moshi is one model that hears two audio streams, yours and its own, and speaks while it listens, so you can interrupt it. It also predicts the text of its own speech as an "inner monologue", which improves what it says. Kyutai gives a theoretical delay of 160 ms and about 200 ms in practice on an NVIDIA L4 (per https://github.com/kyutai-labs/moshi, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Trying out a real-time voice conversation on your own computer: a demo of a talking assistant, a prototype for a voice product, or a study of how full-duplex speech feels. Nothing leaves your computer, so what you say stays private.

**What it saves.** CC-BY-4.0 weights allow commercial use with credit to Kyutai, with no per-minute fee.

**Your files.** The MLX version runs fully on your computer. Kyutai's hosted demo site is not reliably online, so plan to run Moshi yourself.

---

## Stop here if…

- You need a language other than English. Moshi only speaks English (per Kyutai's FAQ).
- You need correct answers. Kyutai's model card says it is for research only and not for advice or professional work. Its knowledge is limited.
- You want your own voice or a custom persona. Changing the voice needs fine-tuning.
- You want a long session. On MLX and Rust it stops talking after about 5 minutes, because it uses a fixed buffer.
- You have an older or smaller Apple Silicon Mac. Kyutai's FAQ says they do not think it runs on an M1 or on small GPUs.

---

## Try it in 60 seconds

On an Apple Silicon Mac, with headphones on:

```bash
uv venv --python 3.12 moshi-env && source moshi-env/bin/activate
uv pip install moshi_mlx
python -m moshi_mlx.local_web -q 8 --hf-repo kyutai/moshika-mlx-q8
# open http://localhost:8998 and talk
```

Always match `-q` to the repo: `-q 4` with a `-q4` repo, `-q 8` with a `-q8` repo. `moshi_mlx` is at 0.3.0 (MIT) and works best with Python 3.12 (per https://pypi.org/pypi/moshi-mlx/json and the README, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
uv venv --python 3.12 moshi-env && source moshi-env/bin/activate
uv pip install moshi_mlx
```

On other Python versions, installing `moshi_mlx` or its `rustymimi` dependency can fail; install the Rust toolchain or use Python 3.12.

### Windows

Kyutai does not support Windows officially.

### Linux

With an NVIDIA GPU (about 24 GB for the PyTorch version):

```bash
pip install -U moshi
python -m moshi.server --hf-repo kyutai/moshika-pytorch-bf16
# web UI on http://localhost:8998
```

Or the Rust server, which runs the 8-bit model with CUDA: from the repo's `rust` folder, `cargo run --features cuda --bin moshi-backend -r -- --config moshi-backend/config-q8.json standalone`. `moshi` is at 0.2.13 (per https://pypi.org/pypi/moshi/json, checked 2026-12-24).

---

## First commands that prove it works

```bash
# terminal client, 8-bit
python -m moshi_mlx.local -q 8 --hf-repo kyutai/moshika-mlx-q8

# 4-bit, a smaller download
python -m moshi_mlx.local -q 4 --hf-repo kyutai/moshika-mlx-q4

# the male voice
python -m moshi_mlx.local -q 8 --hf-repo kyutai/moshiko-mlx-q8
```

Success is Moshi greeting you and answering when you speak, without waiting for you to press a key. Kyutai recommends the web UI (`moshi_mlx.local_web`) because it adds echo cancellation.

---

## What you can build

- A live demo of a full-duplex voice assistant that runs offline
- A prototype to test how people talk to a voice product before you build it
- Research on speech-to-speech models, with Kyutai's fine-tuning repo

---

## Line of Ten verdict

Tested, not yet in production. We ran the Moshika MLX builds on an Apple M4 Pro with 48 GB, on recorded audio and live with a microphone. Real time needs 12.5 steps a second. The 4-bit build ran at 15.8 and the 8-bit at 13.1, so both keep up, and the 8-bit answered better. Use the 8-bit.

Wear headphones. With a speaker, the microphone hears Moshi and it starts answering itself in a loop. It is impressive as a live conversation, but its answers are shallow and it is English only, so treat it as a demo and a research model, not an assistant for real work.

---

## Pairs with

- [[MLX]] - the framework under `moshi_mlx`
- [[Python with uv]] - a clean Python 3.12 environment
- [[Kokoro]] - make test lines to play into it

---

## Closest alternatives

- **A three-part pipeline** - [[whisper.cpp]] for listening, a local model in [[Ollama]] or [[LM Studio]] for thinking, and [[Kokoro]] or [[Qwen3-TTS]] for speaking. Slower to answer, but smarter and in more languages.
- **Kyutai Unmute** - Kyutai's own pipeline that wraps any text model with its speech-to-text and text-to-speech. [Homepage](https://github.com/kyutai-labs/unmute)

---

## Gotchas

- **Headphones.** Without them it hears itself.
- **About 5 minutes per session** on MLX and Rust.
- **Match `-q` and `--hf-repo`.** A 4-bit flag with an 8-bit repo fails.
- **English only.**
- **Microphone over plain http works only on localhost.** For a remote server, tunnel port 8998 with ssh.
- **Weights from 2024.** The model files have not changed since September 2024; the code repo was last pushed in September 2026.

---

## Resources

- **Repo:** https://github.com/kyutai-labs/moshi
- **FAQ:** https://github.com/kyutai-labs/moshi/blob/main/FAQ.md
- **Paper:** https://arxiv.org/abs/2410.00037
- **Models:** https://huggingface.co/collections/kyutai/moshi-v01-release-66eaeaf3302bef6bd9ad7acd
- **Kyutai:** https://kyutai.org
- **Fine-tuning:** https://github.com/kyutai-labs/moshi-finetune
