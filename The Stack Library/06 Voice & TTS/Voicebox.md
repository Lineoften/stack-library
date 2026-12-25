---
id: ATL122
type: Tool
title: "Voicebox"
description: "A free, open-source desktop voice studio that bundles nine text-to-speech engines, voice cloning, dictation and Whisper or Parakeet transcription, all running on your computer."
resource: https://github.com/jamiepine/voicebox
name: Voicebox
homepage: https://voicebox.sh
repo: https://github.com/jamiepine/voicebox
license: "MIT (source code); the desktop and server binaries are GPL-3.0 because they bundle GPL components; each model's weights keep their own licence, and OmniVoice's are non-commercial"
platforms: [macOS (Apple Silicon; Intel until 0.7), Windows, Linux (x86_64), Docker]
needs-gpu: false (MLX and Metal on Apple Silicon; CUDA on Windows and Linux; ROCm on Linux; CPU installers too)
ram: not published by the project
difficulty: 1
interface: Desktop app (Tauri) + REST API + MCP server
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [tts, voice-cloning, dictation, transcription, desktop-app, mac-native, beginner-friendly, mcp]
---

# Voicebox

> **What it is.** A free, open-source desktop voice studio that bundles nine text-to-speech engines, voice cloning, dictation and Whisper or Parakeet transcription, all running on your computer.

> **Why it exists.** Running local voice models usually means a Python environment per model. Voicebox puts them in one app, as a local alternative to ElevenLabs for speech and to WisprFlow for dictation. Its nine speech engines are Qwen3-TTS, Qwen CustomVoice, Qwen VoiceDesign, LuxTTS, Chatterbox Multilingual, Chatterbox Turbo, HumeAI TADA, Kokoro and OmniVoice. It adds a multi-track stories editor, audio effects, a global dictation hotkey, an OpenAI-compatible speech API and an MCP server so coding agents can speak in a voice you made (per https://github.com/jamiepine/voicebox, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Voiceover and narration from scripts, in a cloned voice or a preset one, without the command line. Dictation into any app. Transcripts of recordings. A local speech server for your own tools through its OpenAI-compatible endpoint. Models, voice samples and recordings stay on your computer, so client scripts stay private.

**What it saves.** The app is free. It replaces a paid voice subscription and a paid dictation app, if the bundled voices are good enough for you.

**Your files.** The README says models, voice data and captures never leave your computer. Dictation refinement can be pointed at an outside model endpoint if you choose.

---

## Stop here if…

- You want to sell audio made with the OmniVoice engine. Its weights are non-commercial (CC-BY-NC). The other engines allow commercial use under their own terms.
- You need to redistribute the app inside a closed product. The binaries are GPL-3.0.
- You are on an Intel Mac and want updates. 0.7 is the last release with an Intel macOS build.
- You want a tested pick. Voicebox is not tested by Line of Ten yet.

---

## Try it in 60 seconds

Download the installer from https://voicebox.sh or https://github.com/jamiepine/voicebox/releases/latest, open it, and pick an engine. The latest release is v0.7.3, 11 December 2026 (per https://github.com/jamiepine/voicebox/releases, checked 2026-12-24). Each engine downloads its model the first time you use it.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

The Apple Silicon DMG runs the models on MLX and Metal. An Intel DMG exists for 0.7.

### Windows

The MSI installer. CUDA and CPU backends are offered.

### Linux

x86_64 with glibc 2.35 or newer: the AppImage (`chmod +x` it and run it) or the `.deb` (`sudo apt install ./Voicebox_<version>_amd64.deb`). CUDA and ROCm backends download as native Linux binaries.

### Docker

```bash
git clone https://github.com/jamiepine/voicebox.git
cd voicebox
docker compose up
```

---

## First commands that prove it works

In the app: create a voice profile from a short recording, type a line, and generate. Then, with the app open, try its OpenAI-compatible endpoint from a terminal. The README's API examples use port 17493:

```bash
curl http://127.0.0.1:17493/v1/models
```

Success is a WAV in your cloned voice, and a JSON list of models from the API.

---

## What you can build

- Narration of scripts and articles in a cloned or preset voice
- Multi-voice conversations and podcast drafts in the stories editor
- A spoken notice from a coding agent when a task finishes, through the MCP tool `voicebox_speak`
- Dictation into any text field, cleaned up by a local model
- An audiobook export as chaptered M4B

---

## Line of Ten verdict

Not tested by Line of Ten yet. Voicebox is for people who want local voice cloning, narration and dictation in one app, without setting up Python. It bundles engines this library covers separately: [[Qwen3-TTS]], [[Kokoro]] and [[OmniVoice]], plus Whisper and [[Parakeet]] for transcription.

What to watch: the licences. The code is MIT, the shipped app is GPL-3.0, and every engine's weights carry their own terms. The README marks which engines allow commercial use, and OmniVoice does not. It moves fast, with several releases a month. It is a young project, so expect changes between versions.

---

## Pairs with

- [[Qwen3-TTS]] - the cloning engine inside it, also usable on its own
- [[Kokoro]] - the small preset-voice engine inside it
- [[Claude Code]], [[Cline]] and other MCP-aware agents - give them a voice
- [[mlx-audio]] - the scriptable route to the same models on a Mac

---

## Closest alternatives

- **[[mlx-audio]]** - the same kinds of models on Apple Silicon, from Python or the command line.
- **[[Qwen3-TTS]]** on its own - fewer moving parts if you only need cloning.
- **[[Meetily]]** - if what you need is meeting transcripts, not speech.
- **ElevenLabs** - the cloud service it aims to replace; paid and closed. [Homepage](https://elevenlabs.io)

---

## Gotchas

- **Per-engine licences.** Read the README's model licence table before commercial use.
- **GPL-3.0 binaries.** The app you download is GPL-3.0, even though the source is MIT.
- **Big downloads.** Each engine fetches its own model.
- **Intel Macs.** Support ends after 0.7.
- **Remote access.** 0.7 tightened the local API against DNS rebinding and cross-site requests; read the 0.7.0 changelog before you put it behind a proxy or on a LAN.

---

## Resources

- **Homepage:** https://voicebox.sh
- **Repo:** https://github.com/jamiepine/voicebox
- **Releases:** https://github.com/jamiepine/voicebox/releases
- **Model licences:** https://github.com/jamiepine/voicebox#model-licences
- **Third-party notices:** https://github.com/jamiepine/voicebox/blob/main/THIRD_PARTY_NOTICES.md
