---
id: ATL116
type: Tool
title: "mlx-whisper"
description: "Apple's MLX port of Whisper: a small Python package and command line that transcribes speech on the GPU of an Apple Silicon Mac, with word timings."
resource: https://github.com/ml-explore/mlx-examples/tree/main/whisper
name: mlx-whisper
homepage: https://github.com/ml-explore/mlx-examples/tree/main/whisper
repo: https://github.com/ml-explore/mlx-examples
license: MIT (code); Whisper model weights MIT
platforms: [macOS (Apple Silicon only)]
needs-gpu: Apple Silicon (runs on its GPU through MLX)
ram: not published by the project
difficulty: 2
interface: CLI (mlx_whisper) + Python
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [transcription, stt, whisper, mlx, apple-silicon, word-timestamps, mac-native]
---

# mlx-whisper

> **What it is.** Apple's MLX port of Whisper: a small Python package and command line that transcribes speech on the GPU of an Apple Silicon Mac, with word timings.

> **Why it exists.** Whisper's own code runs on PyTorch and leaves the Mac's GPU mostly idle. Apple's machine learning team keeps a Whisper example in its MLX examples repo, packaged as `mlx-whisper` on PyPI. It loads pre-converted Whisper models from the MLX Community on Hugging Face and runs them on Apple Silicon's unified memory (per https://github.com/ml-explore/mlx-examples/tree/main/whisper, checked 2026-12-24).

Apple Silicon only. It needs Apple's MLX, so it will not run on Windows, on Linux or on an Intel Mac.

---

## What it does for a business

**Use it for.** Transcripts and subtitles of interviews, meetings and voice notes on a Mac. Word timings for editing a video to the words. A quick transcript inside a Python script. Nothing leaves your computer, so private recordings stay private.

**What it saves.** MIT, no per-minute fee, and no build step: one `pip install`.

**Your files.** Audio stays on your computer. Models download once from Hugging Face.

---

## Stop here if…

- You are not on an Apple Silicon Mac. Use [[whisper.cpp]] or [[faster-whisper]].
- You need speaker labels. Use [[WhisperX]].
- You want a resident server for other apps to call. [[whisper.cpp]] ships `whisper-server`.

---

## Try it in 60 seconds

```bash
brew install ffmpeg
python3 -m venv mw && source mw/bin/activate
pip install mlx-whisper
mlx_whisper audio.mp3 --model mlx-community/whisper-large-v3-turbo
```

This writes `audio.txt`. Without `--model` it uses `mlx-community/whisper-tiny`, which is fast but rough. mlx-whisper is at 0.4.3, released 29 August 2025, and needs Python 3.8 or newer (per https://pypi.org/pypi/mlx-whisper/json, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install ffmpeg
python3 -m venv mw && source mw/bin/activate
pip install mlx-whisper
```

FFmpeg is required; mlx-whisper uses it to read audio.

### Windows

Not supported. MLX runs on Apple Silicon. Use [[faster-whisper]] or [[whisper.cpp]].

### Linux

Not supported for this package. Use [[faster-whisper]] or [[whisper.cpp]].

---

## First commands that prove it works

```bash
# subtitles, with the large-v3-turbo model
mlx_whisper audio.mp3 --model mlx-community/whisper-large-v3-turbo -f srt

# see every option
mlx_whisper -h
```

Word timings from Python:

```python
import mlx_whisper

result = mlx_whisper.transcribe(
    "audio.mp3",
    path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
    word_timestamps=True,
)
for w in result["segments"][0]["words"]:
    print(w["start"], w["end"], w["word"])
```

Success is a text or SRT file next to the audio, and a list of words with start and end times.

---

## What you can build

- Subtitles for videos you edit on a Mac
- Word-timed transcripts for cutting to the words, or for measuring how fast someone speaks
- A transcription step in a Mac-only Python workflow
- Transcripts of a folder of voice notes

---

## Line of Ten verdict

Tested, and we recommend it on Apple Silicon for quick word timings from Python. We used it to get word-level timings from finished social video clips on an Apple M4 Pro with 48 GB, and it recovered the spoken text with usable timings. It misheard the first words of one clip, where music sat under the voice, so check the opening against the picture.

It is the simplest Whisper on a Mac: no build, one package. The package itself changes slowly; for a server, Core ML or more options, use [[whisper.cpp]].

---

## Pairs with

- [[MLX]] - the framework it runs on
- [[ffmpeg]] - required to read audio
- [[mlx-audio]] - the MLX audio toolkit for text-to-speech on the same Mac
- [[DeepFilterNet]] - clean noisy audio first

---

## Closest alternatives

- **[[whisper.cpp]]** - C/C++, Metal and Core ML, a built-in server, every platform.
- **[[faster-whisper]]** - Python on CTranslate2; CPU and NVIDIA.
- **[[Parakeet]]** - on a Mac through `parakeet-mlx`, for English and 24 European languages.

---

## Gotchas

- **Apple Silicon only.** It depends on MLX.
- **Tiny by default.** Always pass `--model` (CLI) or `path_or_hf_repo` (Python).
- **FFmpeg must be installed.** Without it, audio will not load.
- **Slow package releases.** The last PyPI release was 0.4.3 in August 2025.
- **Music under voice.** Like every Whisper, it can mishear words over a music bed.

---

## Resources

- **Code and README:** https://github.com/ml-explore/mlx-examples/tree/main/whisper
- **Package:** https://pypi.org/project/mlx-whisper/
- **Converted models:** https://huggingface.co/collections/mlx-community/whisper-663256f9964fbb1177db93dc
- **MLX:** https://github.com/ml-explore/mlx
