---
id: ATL115
type: Tool
title: "faster-whisper"
description: "A Python reimplementation of Whisper on the CTranslate2 engine: up to four times faster than OpenAI's own code for the same accuracy, with less memory."
resource: https://github.com/SYSTRAN/faster-whisper
name: faster-whisper
homepage: https://github.com/SYSTRAN/faster-whisper
repo: https://github.com/SYSTRAN/faster-whisper
license: MIT (code); Whisper model weights MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (CPU with int8 works well; NVIDIA GPU with CUDA 12 and cuDNN 9 for the most speed)
ram: about 1.5 GB for the small model in int8 on CPU; about 2.9 GB of VRAM for large-v2 in int8 on GPU (per the README benchmarks)
difficulty: 2
interface: Python library
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [transcription, stt, whisper, python, ctranslate2, batch]
---

# faster-whisper

> **What it is.** A Python reimplementation of Whisper on the CTranslate2 engine: up to four times faster than OpenAI's own code for the same accuracy, with less memory.

> **Why it exists.** OpenAI's `whisper` package is the reference, but it is slow and memory-hungry. SYSTRAN rebuilt Whisper inference on CTranslate2, a fast engine for Transformer models, and added 8-bit quantization on CPU and GPU, batched transcription, word timestamps and a built-in voice activity filter. It decodes audio with PyAV, so you do not need FFmpeg installed (per https://github.com/SYSTRAN/faster-whisper, checked 2026-12-24). [[WhisperX]] uses it inside.

---

## What it does for a business

**Use it for.** Transcribing meetings, interviews and voiceovers from a Python script. Batch jobs over a folder of recordings. Word timings for editing a voiceover. A transcription step inside your own app. Nothing leaves your computer, so private recordings stay private.

**What it saves.** MIT, no per-minute fee. In our test it transcribed a 7 minute 10 second meeting recording in 44 seconds on the CPU of an Apple M4 Pro with 48 GB, about ten times faster than real time, with the small model in int8 and a peak of about 1.4 GB of memory.

**Your files.** Audio stays on your computer. Models download once from Hugging Face; after that it runs offline (set `HF_HUB_OFFLINE=1` to be sure).

---

## Stop here if…

- You do not write Python. Use [[whisper.cpp]] from the command line, or an app such as [[Meetily]] (not tested by Line of Ten yet).
- You need speaker labels. Use [[WhisperX]], which builds on faster-whisper.
- You want the GPU on an Apple Silicon Mac. faster-whisper's README documents NVIDIA only; use [[mlx-whisper]] or [[whisper.cpp]] on a Mac.

---

## Try it in 60 seconds

```bash
python3 -m venv fw && source fw/bin/activate
pip install faster-whisper
python - <<'EOF'
from faster_whisper import WhisperModel
model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe("audio.mp3")
for s in segments:
    print(f"[{s.start:.1f}s -> {s.end:.1f}s] {s.text}")
EOF
```

The first run downloads the model. faster-whisper is at 1.2.1, released 31 October 2025, and needs Python 3.9 or newer (per https://pypi.org/pypi/faster-whisper/json, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
python3 -m venv fw && source fw/bin/activate
pip install faster-whisper
```

Runs on the CPU. Use `compute_type="int8"`.

### Windows

```powershell
python -m venv fw
fw\Scripts\activate
pip install faster-whisper
```

For an NVIDIA GPU you also need cuBLAS for CUDA 12 and cuDNN 9 for CUDA 12. The README points to Purfview's whisper-standalone-win archive as one way to get them.

### Linux

```bash
python3 -m venv fw && source fw/bin/activate
pip install faster-whisper
# NVIDIA libraries through pip (Linux only)
pip install nvidia-cublas-cu12 nvidia-cudnn-cu12==9.*
```

Then set `LD_LIBRARY_PATH` as the README shows, before you start Python. Older CUDA 11 or cuDNN 8 setups need an older `ctranslate2`, per the README.

---

## First commands that prove it works

```python
from faster_whisper import WhisperModel, BatchedInferencePipeline

model = WhisperModel("turbo", device="cuda", compute_type="float16")  # or device="cpu", compute_type="int8"

# word timings and the voice activity filter
segments, _ = model.transcribe("audio.mp3", word_timestamps=True, vad_filter=True)
for s in segments:
    for w in s.words:
        print(f"{w.start:.2f} {w.end:.2f} {w.word}")

# batched, for long files on a GPU
batched = BatchedInferencePipeline(model=model)
segments, info = batched.transcribe("audio.mp3", batch_size=16)
```

`segments` is a generator: transcription runs as you loop over it. Success is text with timings printed line by line.

---

## What you can build

- A meeting-notes script: transcribe, then summarise with a local model
- Word-timed transcripts for cutting a voiceover
- A batch job over an archive of recordings
- The speech-to-text step of your own app, in Python

---

## Line of Ten verdict

Tested, and we recommend it when you work in Python. We ran it on the CPU of an Apple M4 Pro with 48 GB with the `small` model in int8, on a scripted seven-minute meeting with known answers. It ran about ten times faster than real time, the word error rate was about 2% with numbers set aside, and the transcript held 27 of the 29 facts we planted. The two it missed were names, so check names by hand.

The small model is a good default on a laptop CPU. On an NVIDIA GPU, step up to `turbo` or `large-v3` with batching. On a Mac, if you want the GPU, use [[whisper.cpp]] or [[mlx-whisper]] instead.

---

## Pairs with

- [[WhisperX]] - adds speaker labels on top of faster-whisper
- [[DeepFilterNet]] - clean noisy audio before you transcribe
- [[Ollama]] or [[LM Studio]] - summarise the transcript with a local model
- [[Python with uv]] - a clean environment for it

---

## Closest alternatives

- **[[whisper.cpp]]** - C/C++, no Python, Metal on Apple Silicon.
- **[[mlx-whisper]]** - Python on MLX, Apple Silicon only.
- **OpenAI Whisper** - the original Python package, slower. [Homepage](https://github.com/openai/whisper)
- **[[Parakeet]]** - a non-Whisper model from NVIDIA.

---

## Gotchas

- **Lazy segments.** Nothing is transcribed until you iterate over `segments`. Wrap it in `list()` if you need it all at once.
- **CUDA versions matter.** Current `ctranslate2` wants CUDA 12 and cuDNN 9. Mismatches fail at load.
- **No Apple GPU in the docs.** CTranslate2 now has an experimental Apple Metal backend (`device="mps"`), but faster-whisper's README does not document it (per https://github.com/OpenNMT/CTranslate2, checked 2026-12-24). We ran on the CPU.
- **Slow releases.** The last release was 1.2.1 in October 2025, though the repo is still active.
- **Names and numbers.** Like every Whisper, it can mishear names. Check them.

---

## Resources

- **Repo:** https://github.com/SYSTRAN/faster-whisper
- **Package:** https://pypi.org/project/faster-whisper/
- **Engine:** https://github.com/OpenNMT/CTranslate2
- **Models:** https://huggingface.co/Systran
