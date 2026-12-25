---
id: ATL021
type: Tool
title: "WhisperX"
description: "Whisper transcription plus speaker diarization, word-level timestamps, and forced alignment - all in one tool."
resource: https://github.com/m-bain/whisperX
name: WhisperX
homepage: https://github.com/m-bain/whisperX
repo: https://github.com/m-bain/whisperX
license: BSD-2-Clause
platforms: [macOS, Windows, Linux]
needs-gpu: optional (GPU strongly recommended for speed)
ram: 8GB minimum, 16GB+ comfortable
difficulty: 2
interface: CLI + Python
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [transcription, audio, diarization, documentary]
---

# WhisperX

> **What it is.** Whisper transcription plus speaker diarization, word-level timestamps, and forced alignment - all in one tool.

> **Why it exists.** OpenAI's Whisper is excellent at "audio to text," but it can't tell you *who said what*. For documentary work, interview transcripts, and any multi-speaker recording, that's the difference between "a wall of text" and "a workable transcript." WhisperX adds diarization (via pyannote-audio), word-level timestamps (forced alignment), and a faster Whisper backend (Faster-Whisper). The result is what documentary editors and journalists actually need.

---

## What it does for a business

**Use it for.** Transcripts of interviews, meetings and podcasts, with a name against each speaker and timestamps, plus subtitle files for video.

**What it saves.** Paid transcription services charge by the audio minute and can take days. This is free (BSD-2-Clause) and as fast as your computer.

**Your files.** The audio never leaves your computer. That matters for confidential meetings, interviews and calls.

---

## Stop here if…

- You only ever transcribe single-speaker audio (use whisper.cpp - faster, no diarization overhead)
- You can't accept the HuggingFace token requirement (diarization needs gated model access)
- You need real-time / streaming transcription (use a different tool - WhisperX is batch)

---

## Try it in 60 seconds

```bash
pip install whisperx
whisperx audio.mp3 --diarize --hf_token YOUR_HF_TOKEN
```

The `--hf_token` is a free HuggingFace API token; you also need to accept the user agreement for the pyannote `speaker-diarization-community-1` model (the default diarization model since WhisperX moved to pyannote-audio 4, CC-BY-4.0) on HuggingFace once. Output is a timestamped transcript with `[SPEAKER_01]`, `[SPEAKER_02]` labels.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# create a venv (recommended)
python3 -m venv whisperx-env
source whisperx-env/bin/activate

# install
pip install whisperx

# get HuggingFace token for diarization:
# 1. sign up at https://huggingface.co
# 2. accept the user agreement at https://huggingface.co/pyannote/speaker-diarization-community-1
# 3. create token at https://huggingface.co/settings/tokens
# 4. export it: export HF_TOKEN=hf_xxxxx
```

Apple Silicon uses CPU by default. For Metal acceleration, install via the CTranslate2 Metal backend (newer setups support this).

### Windows

```powershell
# create venv
python -m venv whisperx-env
whisperx-env\Scripts\activate

# install the CUDA toolkit 12.8 first (WhisperX README), then CUDA PyTorch
# (WhisperX 3.8.x pins torch 2.8, which has no cu121 build)
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128

# install WhisperX
pip install whisperx
```

Then follow the HuggingFace token steps above.

### Linux

```bash
python3 -m venv whisperx-env
source whisperx-env/bin/activate

# for NVIDIA: install CUDA-enabled PyTorch (cu128; WhisperX 3.8.x pins torch 2.8)
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128

pip install whisperx
```

For AMD ROCm, install ROCm-compatible PyTorch first.

---

## First commands that prove it works

```bash
# basic transcription (no diarization)
whisperx audio.mp3

# with speaker diarization
whisperx audio.mp3 --diarize --hf_token $HF_TOKEN

# specify model size (default is small; large-v3 for best quality)
whisperx audio.mp3 --model large-v3 --diarize --hf_token $HF_TOKEN

# specify language (auto-detect by default)
whisperx audio.mp3 --language en --diarize --hf_token $HF_TOKEN

# output format: all is the default (SRT, VTT, JSON, TXT, TSV); pick one with e.g. --output_format srt
whisperx audio.mp3 --output_format all --diarize --hf_token $HF_TOKEN
```

Output files appear in the current directory with the same base name as the input audio.

---

## What you can build

- Documentary interview transcripts: clean, timestamped, speaker-labeled
- Podcast transcripts for show notes and search
- Subtitle files (SRT, VTT) for video editing
- Meeting transcripts with speaker attribution
- Searchable archives of audio content
- Pre-processing for [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]] ingestion of audio sources

---

## Line of Ten verdict

In production. Essential for documentary and interview work. The usual choices without it are:
- Paid transcription services ($1.50/audio-min for diarized output, weeks of turnaround)
- Plain Whisper (great words, useless format for editing multi-speaker recordings)

WhisperX gives the best of both: accurate words in a speaker-labelled format, free, local, fast enough, and properly formatted for documentary editing software. Nothing leaves your computer.

The HuggingFace token requirement is annoying for first-time setup but trivial after. In our testing the diarization quality is excellent for 2-4 speaker recordings and gets shakier with 5+ speakers in overlapping conversations.

For single-speaker audio (a single voiceover, a single-host podcast), use whisper.cpp instead: it is faster and doesn't need the diarization overhead.

---

## Pairs with

- [[audio-separator]] - pre-process to clean up noisy field recordings before transcription
- [[Ollama]] - post-process the transcript: clean up disfluencies, summarize, extract quotes
- [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]] - ingest transcripts for searchable interview archives

---

## Closest alternatives

- **OpenAI Whisper** - The base. Slower, no diarization. [Homepage](https://github.com/openai/whisper)
- **whisper.cpp** - Faster, no diarization. [Homepage](https://github.com/ggml-org/whisper.cpp)
- **Faster-Whisper** - The CTranslate2-backed Whisper that WhisperX uses internally. [Homepage](https://github.com/SYSTRAN/faster-whisper)
- **MacWhisper** - Mac GUI, proprietary. [Homepage](https://goodsnooze.gumroad.com/l/macwhisper)
- **NVIDIA Parakeet** - Newer STT model, faster on NVIDIA. Worth testing.

---

## Gotchas

- **HuggingFace token + pyannote license acceptance** is required for diarization. Skip and you'll get a confusing error.
- **Diarization quality degrades with 5+ speakers.** For multi-host podcasts, expect some speaker swaps.
- **Disk space:** the large-v3 model is ~3GB. The pyannote models are smaller but add up.
- **No real-time / streaming.** WhisperX processes complete audio files. For live transcription, look elsewhere.
- **GPU significantly faster than CPU.** A 60-minute interview on a 4090: ~2 minutes. On a Mac CPU: ~20 minutes.
- **Sample format quirks.** Best with clear, 16kHz+ recordings. Field recordings with lots of background noise: pre-process with [[audio-separator]] for vocal isolation.

---

## Resources

- **Repo:** https://github.com/m-bain/whisperX
- **HuggingFace tokens:** https://huggingface.co/settings/tokens
- **pyannote model license:** https://huggingface.co/pyannote/speaker-diarization-community-1 (default since pyannote-audio 4; the older 3.1 pipeline is at https://huggingface.co/pyannote/speaker-diarization-3.1)
- **OpenAI Whisper models on HF:** https://huggingface.co/openai
