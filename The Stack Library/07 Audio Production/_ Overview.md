---
id: ATL026
type: Category Overview
title: "Audio Production - Overview"
description: "AI tools for audio that isn't transcription or text-to-speech: source separation, music generation, sound effects, mastering."
category: Audio Production
tier: Core
last-reviewed: 2026-12-24
tags: [overview, audio, music, production]
---

# 07 Audio Production - overview

AI tools for audio that isn't transcription or text-to-speech: source separation, music generation, sound effects, mastering.

---

## The problem this category solves

You have audio you need to manipulate beyond words. Maybe you want to:
- Pull the vocals out of a song so you can use the instrumental
- Generate background music for a video
- Make sound effects from text descriptions
- Clean up or master a recording

These tools are less famous than image or text generation but mature and useful, especially for video and podcast production.

---

## The field in 2026

**[[audio-separator]] is the separation tool to try first (not tested by Line of Ten yet).** An MIT-licensed Python tool and command line that splits a song into vocals and instruments using the open Ultimate Vocal Remover models (RoFormer, MDX-Net and Demucs models among them). Actively maintained (v0.48.0, October 2026), with Apple Silicon acceleration. Use it to pull clean dialogue out of messy recordings, or isolate background music for clearance. Demucs itself, the model that made this field, now lives on as a fork by its author (https://github.com/adefossez/demucs).

**MusicGen (AudioCraft)** is the open music generation leader. Generate 10-30 second loops or full tracks from text prompts. Quality is "B-roll music" not "hit single," but it's free and license-clean.

**Stable Audio Open** is Stability AI's open music model. Solid alternative to MusicGen for shorter clips.

**AudioGen** generates sound effects from text - "a door creaking" or "footsteps on gravel." Less polished than MusicGen but useful for video work.

**[[DeepFilterNet]] is the voice clean-up pick (tested).** A small MIT or Apache 2.0 model that removes background noise from speech, run as one pre-compiled binary with no Python. It has had no release since 2023, but it still works well. Use it before editing or transcribing a voice track.

**Mastering tools** in the OSS world are mostly classical DSP (RNNoise, sox). The AI-based offerings (LANDR-style mastering, etc.) remain mostly cloud and proprietary.

**[[Audacity]]** is the free, open-source editor to listen to, compare and hand-edit what these tools make (not tested by Line of Ten yet). Audacity 4 is a new interface, and Intel's OpenVINO AI plugins do not yet work with it.

This category is less crowded than the LLM or image categories. Each tool has a clear specialty.

---

## Start here

- **Need to isolate vocals or instruments?** Use [[audio-separator]] (not tested by Line of Ten yet)
- **Need background music for a video?** Use MusicGen (homepage below)
- **Need sound effects from text?** Use AudioGen (in AudioCraft)
- **Need to clean up a noisy voice recording?** Use [[DeepFilterNet]] (tested)
- **Need to remove music from behind a voice?** Use [[audio-separator]] (not tested by Line of Ten yet)
- **Need to record and edit by hand?** Use [[Audacity]] (not tested by Line of Ten yet)

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[audio-separator]] | 2 | All | MIT (code); model licences vary | On-radar | Vocal and instrument separation with the UVR models, Demucs included. |
| [[DeepFilterNet]] | 2 | All | MIT or Apache 2.0 (code and weights) | **Yes - tested** | AI noise removal for speech; one binary, no Python. |
| [[Audacity]] | 1 | Mac / Win / Linux | GPL-3.0 | On-radar | The free multi-track audio editor; version 4 is a new interface. |
| **Demucs** | 2 | All | MIT | No (no separate card) | The original separation model; Meta's repo archived, author's fork maintained. [Homepage](https://github.com/adefossez/demucs) |
| **AudioCraft (MusicGen)** | 3 | All | MIT (code) / CC-BY-NC (weights) | On-radar | Meta's open music generation. [Homepage](https://github.com/facebookresearch/audiocraft) |
| **Stable Audio Open** | 3 | All | Stability AI License | On-radar | Stability AI's open music model. [Homepage](https://huggingface.co/stabilityai/stable-audio-open-1.0) |
| **AudioGen** | 3 | All | MIT (code) / CC-BY-NC (weights) | No | Text-to-SFX, part of AudioCraft. |
| **RNNoise** | 2 | All | BSD-3-Clause | No (classical, not AI) | Real-time noise suppression. [Homepage](https://github.com/xiph/rnnoise) |
| **Spleeter** | 2 | All | MIT | No (newer models are better) | Original source separation, pre-Demucs. [Homepage](https://github.com/deezer/spleeter) |

---

## Field watch - emerging

- **YuE** - open music model with vocals (lyrics), released 2025 (Apache 2.0). YuE2-3B followed in September 2026 under CC-BY-NC-4.0: https://huggingface.co/m-a-p/YuE2-3B
- **DiffRhythm** - text-to-song with vocals, very promising
- **Suno (cloud)** and **Udio (cloud)** are the cloud leaders for music generation - open alternatives are catching up but haven't matched them

---

## Last reviewed

2026-12-24.
