---
id: ATL022
type: Category Overview
title: "Transcription (STT) - Overview"
description: "Turn audio into text."
category: Transcription (STT)
tier: Core
last-reviewed: 2026-12-24
tags: [overview, audio, transcription, whisper]
---

# 05 Transcription (STT) - overview

Turn audio into text. The most mature "boring useful" category in open source AI.

---

## The problem this category solves

You have audio - an interview, a podcast, a meeting recording, a documentary clip - and you need text. For search. For subtitling. For analysis. For quoting.

OpenAI's Whisper model (open-weights, released 2022) made this category essentially solved. Most tools here use Whisper or a derivative; [[Parakeet]] and [[Omnilingual ASR]] are the exceptions.

---

## The field in 2026

**Almost everything is Whisper underneath.** The competition isn't in the model - it's in the runtime, the speed, the extras (diarization, word-level timestamps, GUI).

*This is less true than it was. Non-Whisper open models now sit beside it: [[Parakeet]] (NVIDIA, CC-BY-4.0, not tested by Line of Ten yet), [[Omnilingual ASR]] (Meta, Apache 2.0, more than 1,600 languages, tested), Qwen3-ASR (Apache 2.0, https://github.com/QwenLM/Qwen3-ASR) and NVIDIA Nemotron 3.5 Transcribe (October 2026, NVIDIA's own licence, https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B). Qwen3-ASR and Nemotron 3.5 Transcribe are not tested by Line of Ten yet.*

**WhisperX is Line of Ten's pick.** Adds **speaker diarization** - "Speaker 1 said X, Speaker 2 said Y." This is the difference between transcription and a workable interview record. For documentary work, this is non-negotiable.

**[[whisper.cpp]]** is the fastest pure-transcription runtime, and in production. C/C++ port, runs everywhere, lightweight, with a local server and word timings. No real diarization. The right pick if you don't need speaker labels. It now lives at ggml-org/whisper.cpp (v1.9.6, November 2026).

**[[faster-whisper]]** is the Python ecosystem's speed leader (tested). CTranslate2-backed. Used by WhisperX internally.

**[[mlx-whisper]]** is the simplest Whisper on an Apple Silicon Mac (tested; Apple Silicon only): one `pip install`, word timings from Python.

**[[Omnilingual ASR]]** is Meta's model family for more than 1,600 languages (tested). Use it for languages Whisper handles badly, and have a native speaker check the result.

**[[Meetily]]** is a desktop meeting note taker that records, transcribes with Whisper or Parakeet, and summarises with a local model (not tested by Line of Ten yet).

**Distil-Whisper** is a distilled (smaller, faster) version of Whisper. 6x faster, slight quality drop. Worth knowing for batch processing.

**MacWhisper** is a paid Mac GUI app, not open source. Listed for awareness - people ask about it.

**Quality-wise:** Whisper large-v3 (the current best Whisper model) is excellent across languages. Word error rate competitive with paid services. For English, almost human-level on clean audio.

---

## Start here

- **Doing documentary or interview work?** Use [[WhisperX]] (you need diarization)
- **Single-speaker audio, want fastest?** Use [[whisper.cpp]] (in production)
- **Have multi-speaker podcast files?** Use [[WhisperX]]
- **Batch processing large archives?** Use [[faster-whisper]] (tested)
- **On an Apple Silicon Mac, from Python?** Use [[mlx-whisper]] (tested), or [[Parakeet]] through `parakeet-mlx` (not tested by Line of Ten yet)
- **A language Whisper does not cover, such as Igbo?** Use [[Omnilingual ASR]] (tested)
- **Want meeting notes in an app?** Try [[Meetily]] (not tested by Line of Ten yet)

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[WhisperX]] | 2 | All | BSD-2-Clause | **Yes - in-production** | Adds diarization. Documentary-essential. |
| [[whisper.cpp]] | 2 | All | MIT | **Yes - in-production** (WhisperX is the pick for speaker labels) | Fastest pure transcription, with a local server and word timings. |
| [[faster-whisper]] | 2 | All | MIT | Tested (used inside WhisperX) | CTranslate2-backed, fast on CPU and NVIDIA. |
| [[mlx-whisper]] | 2 | Mac (Apple Silicon only) | MIT | Tested | Whisper on MLX, one pip install. |
| [[Omnilingual ASR]] | 3 | All (GPU recommended for large models) | Apache 2.0 | Tested | Meta's models for 1,600+ languages. |
| [[Parakeet]] | 2 | Mac (via parakeet-mlx), Win, Linux | CC-BY-4.0 (v3) | On-radar | NVIDIA's fast model, English and 24 European languages. |
| [[Meetily]] | 1 | Mac (Apple Silicon), Win, Linux | MIT (Community Edition) | On-radar | Local meeting notes app; PRO is paid. |
| **OpenAI Whisper** | 2 | All | MIT | No (slower than alternatives) | The original. [Homepage](https://github.com/openai/whisper) |
| **Distil-Whisper** | 2 | All | MIT | No (slight quality drop) | 6x faster, less accurate. [Homepage](https://github.com/huggingface/distil-whisper) |
| **MacWhisper** | 1 | Mac | Proprietary | Excluded (not OSS) | Slick Mac GUI but closed. [Homepage](https://goodsnooze.gumroad.com/l/macwhisper) |

---

## Field watch - emerging

- **Kyutai STT** - Kyutai's streaming speech-to-text models (CC-BY-4.0), from the team behind [[Moshi]]. [Repo](https://github.com/kyutai-labs/delayed-streams-modeling)
- **whisper-timestamped** - older project for word-level timestamps. Less actively maintained than WhisperX.

---

## Last reviewed

2026-12-24.
