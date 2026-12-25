---
id: ATL118
type: Model
title: "Parakeet"
description: "NVIDIA's open speech recognition models; Parakeet TDT 0.6B v3 transcribes English and 24 European languages with punctuation and word timings, under CC-BY-4.0."
resource: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
name: Parakeet
homepage: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
repo: https://github.com/NVIDIA-NeMo/Speech
license: "CC-BY-4.0 (Parakeet TDT 0.6B v3 and most English models; attribution required); some newer Parakeet models use the NVIDIA Open Model License"
platforms: ["macOS (Apple Silicon, via parakeet-mlx)", Windows, Linux]
needs-gpu: NVIDIA GPU for the official NeMo route; Apple Silicon through parakeet-mlx; CPU through NeMo-Speech.cpp or ONNX builds
ram: not published for local use; the model has 600 million parameters
difficulty: 2
interface: Model weights; run with NeMo (Python), parakeet-mlx (CLI and Python on a Mac) or NeMo-Speech.cpp
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, transcription, stt, nvidia, multilingual, word-timestamps, mac-native]
capabilities: []
---

# Parakeet

> **What it is.** NVIDIA's open speech recognition models; Parakeet TDT 0.6B v3 transcribes English and 24 European languages with punctuation and word timings, under CC-BY-4.0.

**The family.** About fifteen models on NVIDIA's Hugging Face page, in three sizes: 110M to 120M, 0.6B and 1.1B. The flagship is `parakeet-tdt-0.6b-v3` (600M, 25 European languages), which extends the English-only `parakeet-tdt-0.6b-v2`. The English line also has CTC, RNN-T and TDT models at 0.6B and 1.1B, and a 110M TDT-CTC model. There are language models for Japanese, Vietnamese and Danish, a streaming multi-speaker model and a 120M end-of-utterance model for voice agents. Quantized builds: NVIDIA ships a q8_0 GGUF inside the v3 repo for NeMo-Speech.cpp. The MLX Community has bf16 conversions of eleven Parakeet models for Apple Silicon, used by `parakeet-mlx` (per https://huggingface.co/api/models?author=nvidia&search=parakeet, https://huggingface.co/api/models/nvidia/parakeet-tdt-0.6b-v3 and https://huggingface.co/api/models?author=mlx-community&search=parakeet, checked 2026-12-24).

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is a speech-to-text model: audio in, text out.

> **Why it exists.** Whisper is a large encoder-decoder model that writes text one token at a time. NVIDIA's Parakeet models use a FastConformer encoder with a TDT decoder, built for high-throughput transcription. Parakeet TDT 0.6B v3 adds automatic punctuation and capitals, word and segment timings, and long audio: up to 24 minutes with full attention on an A100 80 GB, or up to 3 hours with local attention. NVIDIA states it is ready for commercial and non-commercial use (per https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3, checked 2026-12-24).

Languages for v3: Bulgarian, Croatian, Czech, Danish, Dutch, English, Estonian, Finnish, French, German, Greek, Hungarian, Italian, Latvian, Lithuanian, Maltese, Polish, Portuguese, Romanian, Slovak, Slovenian, Spanish, Swedish, Russian and Ukrainian.

---

## What it does for a business

**Use it for.** Fast transcripts and subtitles of meetings, calls and videos in English and European languages, with punctuation and word timings already in place. Nothing leaves your computer, so private recordings stay private.

**What it saves.** CC-BY-4.0 allows commercial use with credit to NVIDIA, so there is no per-minute fee.

**Your files.** Audio stays on your computer. Models download once from Hugging Face.

---

## Stop here if…

- You need a language outside its 25. Use [[whisper.cpp]] (about a hundred languages) or [[Omnilingual ASR]].
- You need speaker labels. Use [[WhisperX]]. The separate multi-talker model is not covered here.
- You cannot give credit. CC-BY-4.0 requires attribution.
- You want a tested pick. Parakeet is not tested by Line of Ten yet.

---

## Try it in 60 seconds

On an Apple Silicon Mac, with `parakeet-mlx`:

```bash
brew install ffmpeg
uv tool install parakeet-mlx -U      # or: pip install parakeet-mlx -U
parakeet-mlx audio.mp3 --output-format srt
```

The default model is `mlx-community/parakeet-tdt-0.6b-v3`. `parakeet-mlx` is at 0.8.2, released 15 December 2026, under Apache 2.0, and needs Python 3.10 or newer (per https://pypi.org/pypi/parakeet-mlx/json and https://github.com/senstella/parakeet-mlx, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Use `parakeet-mlx` as above. FFmpeg must be installed or the CLI will not read audio.

### Windows

NVIDIA's NeMo toolkit, after a recent PyTorch:

```powershell
pip install -U nemo_toolkit['asr']
```

Or the C++ runtime NeMo-Speech.cpp (Apache 2.0) with the q8_0 GGUF:

```bash
hf download nvidia/parakeet-tdt-0.6b-v3 parakeet-tdt-0.6b-v3.q8_0.gguf --local-dir models
nemo-speech transcribe audio.wav --model models/parakeet-tdt-0.6b-v3.q8_0.gguf
```

### Linux

```bash
pip install -U nemo_toolkit['asr']
```

`nemo_toolkit` is at 3.1.0 and needs Python 3.12 or newer (per https://pypi.org/pypi/nemo-toolkit/json, checked 2026-12-24). NVIDIA's model card says it is built for NVIDIA GPUs.

---

## First commands that prove it works

With NeMo (Python):

```python
import nemo.collections.asr as nemo_asr

asr = nemo_asr.models.ASRModel.from_pretrained(model_name="nvidia/parakeet-tdt-0.6b-v3")
out = asr.transcribe(["audio.wav"], timestamps=True)
print(out[0].text)
for w in out[0].timestamp["word"][:10]:
    print(w)
```

With parakeet-mlx, word timings in the subtitles:

```bash
parakeet-mlx audio.mp3 --output-format srt --highlight-words
```

NeMo wants 16 kHz mono WAV or FLAC. Success is punctuated text with word timings.

---

## What you can build

- Subtitles with word highlighting for your videos
- Fast transcripts of meetings in English and European languages
- The speech-to-text step of a local voice assistant
- Batch transcripts of a folder of recordings

---

## Line of Ten verdict

Not tested by Line of Ten yet. Parakeet TDT 0.6B v3 is for fast, punctuated transcripts in English and 24 European languages, with word timings, at a fraction of Whisper large's size. On a Mac, `parakeet-mlx` is the simple route; on Windows and Linux, NeMo or NeMo-Speech.cpp.

What to watch: it covers 25 languages, not Whisper's hundred. Licences differ across the family: the v3 and English models are CC-BY-4.0, but several newer ones use the NVIDIA Open Model License. NVIDIA's own figures for long audio are on an A100, so long files on your computer may need the chunking that `parakeet-mlx` does by default.

---

## Pairs with

- [[ffmpeg]] - convert audio to 16 kHz mono
- [[MLX]] - the framework under `parakeet-mlx`
- [[Meetily]] and [[Voicebox]] - apps that can run Parakeet for you
- [[WhisperX]] - when you need speaker labels

---

## Closest alternatives

- **[[whisper.cpp]]** - Whisper in C/C++, about a hundred languages.
- **[[faster-whisper]]** - Whisper in Python, fast on NVIDIA.
- **[[mlx-whisper]]** - Whisper on Apple Silicon.
- **Canary-1B-v2** - NVIDIA's larger sibling that also translates, CC-BY-4.0. [Homepage](https://huggingface.co/nvidia/canary-1b-v2)

---

## Gotchas

- **Attribution.** CC-BY-4.0 means you must credit NVIDIA where you ship it.
- **Check each model's licence.** `parakeet-unified-en-0.6b`, the multi-talker, Vietnamese, Danish and end-of-utterance models use the NVIDIA Open Model License, not CC-BY-4.0.
- **25 languages for v3.** Other languages come out wrong. Use Whisper for them.
- **NeMo needs Python 3.12 or newer** and is a large install.
- **The NeMo repo moved.** NVIDIA/NeMo now redirects to NVIDIA-NeMo/Speech.

---

## Resources

- **Model card (v3):** https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- **Technical report:** https://arxiv.org/abs/2509.14128
- **NeMo:** https://github.com/NVIDIA-NeMo/Speech
- **NeMo-Speech.cpp:** https://github.com/NVIDIA/NeMo-Speech.cpp
- **parakeet-mlx (Apple Silicon):** https://github.com/senstella/parakeet-mlx
- **MLX conversions:** https://huggingface.co/collections/mlx-community/parakeet
