---
id: ATL024
type: Category Overview
title: "Voice & TTS - Overview"
description: "Turn text into spoken audio."
category: Voice & TTS
tier: Core
last-reviewed: 2026-12-24
tags: [overview, audio, tts, voice]
---

# 06 Voice & TTS - overview

Turn text into spoken audio. The inverse of [[05 Transcription/_ Overview|transcription]].

---

## The problem this category solves

You have text - a script, an article, a notification, a chat message - and you want it spoken. For voiceover, accessibility, audiobooks, scratch tracks, character voices in games or videos.

Cloud TTS (ElevenLabs, Google, Amazon Polly) is excellent but expensive at scale. Local TTS has reached the point where it's good enough for most production work.

---

## The field in 2026

**Two sub-categories: fast/simple and high-quality/cloneable.**

**Fast and simple (Kokoro, native TTS):** Type text, get audio. Pre-trained voices, no cloning. Runs on CPU. Sub-second generation. Perfect for voiceover where you don't need a specific voice.

**High-quality and cloneable ([[Qwen3-TTS]], plus Coqui XTTS, F5-TTS and OpenVoice; XTTS and F5-TTS weights are non-commercial):** Can clone a voice from a short sample (about 3 seconds for Qwen3-TTS, 5-30 seconds for the others). Higher quality. Slower. GPU recommended. Use when you need a specific voice or character.

**[[Kokoro]] is the pick for plain voiceover.** It is dormant (no release since April 2025) but still works. An 82M-parameter model, Apache 2.0 for code and weights, with dozens of built-in voices and Apple Silicon support. It replaces Piper, whose card was removed after the engine moved to a new GPL-3.0 project (OHF-Voice/piper1-gpl).

**[[Qwen3-TTS]] is the pick for voice cloning.** Apache 2.0 for code and weights, it clones a voice from about three seconds of audio in ten languages, and it runs on Apple Silicon through [[mlx-audio]]. Its repo has been quiet since March 2026, but it still works well, and we tested it and recommend it. [[OmniVoice]] is active and covers more than 600 languages, but its weights are non-commercial (CC-BY-NC). Chatterbox was retired by its makers in August 2026.

**[[Orpheus]] is the narration pick.** Eight natural English voices with tags for laughs and sighs. It is stale (no model update since May 2025) and built on Llama 3.2, so read both licences. **[[mlx-audio]]** is the Mac engine for Qwen3-TTS and Orpheus; it can also run Kokoro, though kokoro-onnx is the route we recommend for Kokoro.

**[[Voicebox]]** is a free desktop app that bundles nine speech engines, including Qwen3-TTS, Kokoro and OmniVoice, with dictation and transcription (not tested by Line of Ten yet). Its binaries are GPL-3.0 and each engine keeps its own weights licence.

**[[Moshi]]** from Kyutai is a different kind of voice model: speech in, speech out, in real time, so you can talk with it and interrupt it (tested; English only, CC-BY-4.0 weights).

**XTTS-v2 and F5-TTS** are older cloning options. Neither is free for business use: XTTS-v2 weights are under the Coqui Public Model License, and F5-TTS weights are CC-BY-NC 4.0 (per https://huggingface.co/api/models/coqui/XTTS-v2 and https://huggingface.co/api/models/SWivid/F5-TTS, checked 2026-12-24).

**Bark and Tortoise** were the early stars. Tortoise is high-quality but very slow. Bark is fun but inconsistent. Both have been overtaken by newer options.

**ElevenLabs and similar cloud services** still beat open options on raw quality - especially for emotional nuance. The gap is closing but isn't closed.

---

## Start here

- **Need a voiceover, don't care whose voice?** Use [[Kokoro]]
- **Want to clone a voice (yours, an actor's, a character)?** Use [[Qwen3-TTS]]
- **Want warm, expressive narration in a preset voice?** Use [[Orpheus]]
- **On an Apple Silicon Mac?** Run Qwen3-TTS and Orpheus through [[mlx-audio]]; run Kokoro through kokoro-onnx (see [[Kokoro]])
- **Want all of this in one app, no Python?** Try [[Voicebox]] (not tested by Line of Ten yet)
- **Want to talk with a voice model in real time?** Try [[Moshi]] (tested; English only, wear headphones)
- **Voice cloning for non-commercial use only, in many languages?** [[OmniVoice]] (in-production; its weights are non-commercial), or F5-TTS (homepage below; also non-commercial; not tested by Line of Ten yet)
- **Already happy with cloud TTS?** Skip this category for now. Re-evaluate if your usage costs grow.

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Kokoro]] | 1 | All | Apache 2.0 | In production | Small, fast, many built-in voices; dormant since 2025. |
| [[Qwen3-TTS]] | 3 | Linux (CUDA), macOS via mlx-audio | Apache 2.0 | In production (cloning pick) | Clones a voice from a short sample, ten languages. |
| [[Orpheus]] | 3 | Linux (vLLM), macOS via mlx-audio | Apache 2.0 label; Llama 3.2 base | In production | Natural English narration with emotion tags; stale since 2025. |
| [[mlx-audio]] | 2 | macOS (Apple Silicon) | MIT | In production | The Mac engine for Qwen3-TTS and Orpheus; also runs Kokoro. |
| [[OmniVoice]] | 3 | macOS (Apple Silicon), Windows, Linux | **Non-commercial weights (CC-BY-NC)**; code Apache 2.0 | In production (non-commercial only) | Cloning and voice design in 600+ languages; not for paid work. |
| [[Voicebox]] | 1 | macOS, Windows, Linux, Docker | MIT code; GPL-3.0 binaries; weights vary | On-radar | Desktop voice studio bundling nine engines, dictation and transcription. |
| [[Moshi]] | 3 | macOS (Apple Silicon, MLX), Linux (NVIDIA) | CC-BY-4.0 weights; MIT and Apache 2.0 code | Tested | Real-time speech-to-speech conversation, English only. |
| **Piper** | 1 | All | GPL-3.0 (engine since the move to OHF-Voice; voices vary) | No (no separate card) | Fast, CPU-friendly; now a GPL project. [Homepage](https://github.com/OHF-Voice/piper1-gpl) |
| **Coqui XTTS-v2** | 3 | All | CPML (weights) / MPL-2.0 (code) | On-radar | Voice cloning, mature. Original repo unmaintained since early 2024; maintained fork (`pip install coqui-tts`, v0.28.0, October 2026) at [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS). [Original](https://github.com/coqui-ai/TTS) |
| **F5-TTS** | 3 | All (GPU preferred) | MIT (code) / CC-BY-NC (weights) | On-radar | 2025 high-quality cloning. [Homepage](https://github.com/SWivid/F5-TTS) |
| **OpenVoice** | 3 | All | MIT | No | MyShell's voice cloning. [Homepage](https://github.com/myshell-ai/OpenVoice) |
| **Bark** | 3 | All | MIT | No (inconsistent) | Suno's TTS, fun but unreliable. [Homepage](https://github.com/suno-ai/bark) |
| **Tortoise** | 4 | All (GPU strongly preferred) | Apache 2.0 | No (too slow) | High-quality but very slow. [Homepage](https://github.com/neonbjb/tortoise-tts) |
| **ElevenLabs** | 1 | Cloud only | Proprietary | Excluded (cloud, closed) | Best quality, paid. [Homepage](https://elevenlabs.io) |

---

## Field watch - emerging

- **Parler TTS** - HuggingFace's prompt-controllable TTS ("a female voice, calm, fast")
- **Style-TTS 2** - academic but high-quality, has been integrated into other tools

---

## Last reviewed

2026-12-24.
