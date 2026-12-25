---
id: ATL098
type: Tool
title: "mlx-audio"
description: "An MIT-licensed Python library that runs text-to-speech, speech-to-text and other audio models on Apple Silicon, using Apple's MLX."
resource: https://github.com/Neywa-Labs/mlx-audio
name: mlx-audio
homepage: https://neywa-labs.github.io/mlx-audio/
repo: https://github.com/Neywa-Labs/mlx-audio
license: MIT
platforms: [macOS]
needs-gpu: false (needs an Apple Silicon Mac; uses its built-in GPU through MLX)
ram: not published by the project; depends on the model
difficulty: 2
interface: CLI + Python + OpenAI-compatible REST API
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [tts, stt, audio, mac-native, apple-silicon, mlx, openai-compatible]
---

# mlx-audio

> **What it is.** An MIT-licensed Python library that runs text-to-speech, speech-to-text and other audio models on Apple Silicon, using Apple's MLX.

> **Why it exists.** Most open voice models ship with code for NVIDIA GPUs. On a Mac they either fall back to the CPU or do not run. mlx-audio ports dozens of audio models to [[MLX]], Apple's own machine-learning framework, and gives them one install, one command line and one Python call (per https://github.com/Neywa-Labs/mlx-audio, checked 2026-12-24). Its text-to-speech list includes Kokoro, Qwen3-TTS, OmniVoice, Dia, CSM, Chatterbox and Voxtral TTS, and it also runs Whisper, Parakeet and other speech-to-text models. It is for anyone with an M-series Mac who wants local voice work without an NVIDIA card.

---

## What it does for a business

**Use it for.** The engine under local voiceover, voice cloning and transcription on a Mac. It is our pick for running [[Qwen3-TTS]] and [[Orpheus]] on Apple Silicon.

**What it saves.** MIT-licensed and free. A Mac you already own does the work that would otherwise need a GPU server or a cloud voice subscription.

**Your files.** Everything runs on the Mac. Models download from Hugging Face once; after that it can run offline.

---

## Stop here if…

- You are not on an Apple Silicon Mac (M1 or newer). It does not run on Intel Macs, Windows or Linux.
- Your Python is older than 3.11.
- You want an app with buttons. mlx-audio is a library and a command line; its web interface needs a separate Node.js setup.

---

## Try it in 60 seconds

```bash
pip install -U mlx-audio
mlx_audio.tts.generate --model mlx-community/Kokoro-82M-bf16 \
  --text 'Hello, world!' --voice af_heart --play
```

The first run downloads the model from Hugging Face. Kokoro also needs `pip install misaki` for its text processing (per the README, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
python3 -m venv mlx-audio-env
source mlx-audio-env/bin/activate
pip install -U mlx-audio
brew install ffmpeg   # needed to save MP3, FLAC, OGG or Opus
```

Or install only the command-line tools with uv:

```bash
uv tool install --force mlx-audio --prerelease=allow
```

The latest release is v0.6.13, published 21 December 2026. It needs Python 3.11 or newer (per https://pypi.org/pypi/mlx-audio/json and https://api.github.com/repos/Neywa-Labs/mlx-audio/releases, checked 2026-12-24).

### Windows

Not supported. MLX runs only on Apple Silicon.

### Linux

Not supported.

---

## First commands that prove it works

```bash
# text to speech with a preset voice, saved to a folder
mlx_audio.tts.generate --model mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
  --text 'Hello!' --voice Ryan --lang_code English --output_path ./my_audio

# clone a voice from a clip and its exact transcript (Qwen3-TTS Base models only)
mlx_audio.tts.generate --model mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16 \
  --text 'Testing my own voice.' --ref_audio ref.wav --ref_text 'The exact words in ref.wav.'

# Orpheus narration with a long enough token cap
mlx_audio.tts.generate --model mlx-community/orpheus-3b-0.1-ft-bf16 \
  --text 'Welcome back.' --voice tara --temperature 0.6 --max_tokens 3500

# join several generated segments into one file
mlx_audio.tts.generate --model mlx-community/Kokoro-82M-bf16 \
  --text $'Hello!\nHow are you?' --voice af_heart --join_audio
```

By default, text that produces several segments is saved as numbered files such as `audio_000.wav`. `--join_audio` writes one file. Success is a WAV that plays back in the chosen voice.

To serve it to other tools, start the OpenAI-compatible server and call it:

```bash
mlx_audio.server --host 127.0.0.1 --port 8000

curl -X POST http://localhost:8000/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model": "mlx-community/Kokoro-82M-bf16", "input": "Hello!", "voice": "af_heart"}' \
  --output speech.wav
```

The README's example binds to `0.0.0.0`, which opens the server to your whole network. Use `127.0.0.1` unless you mean to share it.

---

## What you can build

- A private voice app on a Mac, with Qwen3-TTS and Orpheus on mlx-audio behind one interface
- A local OpenAI-style speech endpoint for other tools to call
- Transcription of recordings on the Mac with Whisper or Parakeet
- Batch voiceover of a folder of scripts from a shell loop

---

## Line of Ten verdict

In production. mlx-audio is the Mac engine we recommend for [[Qwen3-TTS]] and [[Orpheus]]. To build it into an app, use the Python route: `mlx_audio.tts.utils.load_model`, then `model.generate`. It is very active: three releases in December 2026 alone (per https://api.github.com/repos/Neywa-Labs/mlx-audio/releases, checked 2026-12-24). Pin the version in a project that must not change under you.

---

## Pairs with

- [[Qwen3-TTS]] - voice cloning on a Mac
- [[Orpheus]] - narration voices on a Mac
- [[Kokoro]] - fast preset voices
- [[MLX]] - the framework it is built on
- [[ffmpeg]] - needed for compressed audio formats
- [[Python with uv]] - a clean environment, or `uv tool install` for the commands only

---

## Closest alternatives

- **kokoro-onnx** - Runs only Kokoro, on ONNX Runtime, on any OS. [Homepage](https://github.com/thewh1teagle/kokoro-onnx)
- **parakeet-mlx** - MLX speech-to-text only. [Homepage](https://github.com/senstella/parakeet-mlx)
- **Each model's own package** - such as `qwen-tts` or `orpheus-speech`, which target NVIDIA GPUs.

---

## Gotchas

- **The repo moved.** It was `Blaizzy/mlx-audio` and is now `Neywa-Labs/mlx-audio`. GitHub redirects the old address, and the README and `pyproject.toml` still link to the old one.
- **Not every model is in the README table.** Orpheus runs through the Llama model code but is not listed.
- **Some models need extras.** Kokoro needs `misaki`; MP3 and other compressed formats need ffmpeg.
- **Fast-moving.** Several releases a month. Model loading code and flags can change between versions.
- **Cloning varies by model.** On Qwen3-TTS it works with the Base models only, and the Orpheus code warns that cloning is not reliable.

---

## Resources

- **Repo:** https://github.com/Neywa-Labs/mlx-audio
- **Docs:** https://neywa-labs.github.io/mlx-audio/
- **Package:** https://pypi.org/project/mlx-audio/
- **Releases:** https://github.com/Neywa-Labs/mlx-audio/releases
- **Qwen3-TTS on MLX:** https://github.com/Neywa-Labs/mlx-audio/blob/main/mlx_audio/tts/models/qwen3_tts/README.md
- **MLX models:** https://huggingface.co/mlx-community
