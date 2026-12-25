---
id: ATL123
type: Tool
title: "DeepFilterNet"
description: "A small open-source noise suppressor for speech: one command takes the hum, hiss and room noise out of a voice recording, on your own computer."
resource: https://github.com/Rikorose/DeepFilterNet
name: DeepFilterNet
homepage: https://github.com/Rikorose/DeepFilterNet
repo: https://github.com/Rikorose/DeepFilterNet
license: "MIT or Apache-2.0, at your choice (code and model weights)"
platforms: [macOS, Windows, Linux]
needs-gpu: false (the deep-filter binary runs on the CPU; the Python version can use a GPU through PyTorch)
ram: not published by the project
difficulty: 2
interface: CLI (deep-filter binary or deepFilter in Python) + Python + LADSPA plugin
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [audio, noise-suppression, speech-cleanup, voice-cleanup, podcast, cli]
---

# DeepFilterNet

> **What it is.** A small open-source noise suppressor for speech: one command takes the hum, hiss and room noise out of a voice recording, on your own computer.

> **Why it exists.** Classical noise reduction leaves a watery sound, and the good AI cleaners are paid plugins or cloud services. DeepFilterNet is a low-complexity speech clean-up model for full-band 48 kHz audio, from published research. It ships as a pre-compiled `deep-filter` binary with no Python, a Python package, and a LADSPA plugin for live noise reduction on a microphone through PipeWire on Linux (per https://github.com/Rikorose/DeepFilterNet, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Cleaning the voice in podcasts, interviews, talking-head videos and voice notes before you edit or publish. Cleaning audio before transcription, so the words and their timings come out better. Nothing leaves your computer, so client recordings stay private.

**What it saves.** MIT or Apache 2.0 for code and weights, so no plugin licence or per-file fee.

**Your files.** Everything runs on your computer. The binary has the model built in and needs no download beyond itself.

---

## Stop here if…

- You want to separate music from a voice, or split a song into stems. Use [[audio-separator]] (not tested by Line of Ten yet).
- You need a graphical editor. Use [[Audacity]] (not tested by Line of Ten yet) or your video editor's own noise tools.
- You need active development. The last release was v0.5.6 in August 2023.

---

## Try it in 60 seconds

```bash
# make a 48 kHz WAV (the binary only reads 48 kHz WAV)
ffmpeg -i voice.m4a -ar 48000 voice48.wav

# run the pre-compiled binary for your system from the releases page
./deep-filter voice48.wav -o cleaned
```

The cleaned file lands in `cleaned/`. Binaries for Apple Silicon and Intel Macs, Windows x64 and Linux are on https://github.com/Rikorose/DeepFilterNet/releases (v0.5.6, 31 August 2023, checked 2026-12-24). On a Mac, the downloaded binary may need `chmod +x deep-filter` first.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Download `deep-filter-0.5.6-aarch64-apple-darwin` (Apple Silicon) or `deep-filter-0.5.6-x86_64-apple-darwin` (Intel) from the releases page, rename it `deep-filter` and make it executable. Or use Python:

```bash
python3 -m venv dfn && source dfn/bin/activate
pip install torch torchaudio
pip install deepfilternet
deepFilter voice48.wav --output-dir cleaned
```

### Windows

Download `deep-filter-0.5.6-x86_64-pc-windows-msvc.exe` from the releases page, or use the same `pip` steps as macOS.

### Linux

Download the binary for your processor (x86_64, aarch64 or armv7), or use `pip`. For live noise reduction on your microphone, use the LADSPA plugin with PipeWire, as the repo's `ladspa/README.md` explains.

---

## First commands that prove it works

```bash
# compensate the model's small delay, so the cleaned file lines up with the original
./deep-filter -D voice48.wav -o cleaned

# keep some room sound: cap the noise reduction (in dB)
./deep-filter -D -a 18 voice48.wav -o cleaned

# every option
./deep-filter --help
```

From Python:

```python
from df import enhance, init_df
model, df_state, _ = init_df()          # loads DeepFilterNet3
cleaned = enhance(model, df_state, noisy_audio)
```

Success is a WAV of the same length with the background noise gone and the voice intact.

---

## What you can build

- A clean-up step before every podcast or video edit
- Cleaner input for transcription and word timings
- A batch job that cleans a folder of interview recordings
- Live noise suppression on a Linux microphone

---

## Line of Ten verdict

Tested, and we recommend it for voice clean-up. We ran the 0.5.6 `deep-filter` binary on an Apple Silicon Mac to clean a talking-head voice track before taking word timings with [[whisper.cpp]], and it gave a clean voice with no Python to install. It is the simplest good noise remover we have found.

Two pieces of advice. Use `-D` so the cleaned track lines up with your video. And if the result sounds too dry, use `-a` to limit how much noise it takes out. The project has had no release since 2023, but the binary still works.

---

## Pairs with

- [[ffmpeg]] - convert to 48 kHz WAV before, and put the clean track back under the video after
- [[whisper.cpp]] - transcribe the cleaned voice
- [[WhisperX]] - speaker-labelled transcripts of cleaned interviews
- [[Audacity]] - listen, compare and edit by hand

---

## Closest alternatives

- **RNNoise** - classical real-time noise suppression, BSD-3-Clause. [Homepage](https://github.com/xiph/rnnoise)
- **[[audio-separator]]** - splits voice from music, not noise from voice.

---

## Gotchas

- **48 kHz WAV only** for the binary. Convert with ffmpeg first.
- **The README is out of date on the default model.** It says DeepFilterNet2, but the code loads DeepFilterNet3 by default.
- **Delay.** Without `-D` the output is slightly late against the original.
- **Quiet project.** No release since August 2023 and little code change since October 2024.
- **Over-cleaning.** Full suppression can make a voice sound dry. Lower the `-a` limit (the default, 100 dB, means no limit).

---

## Resources

- **Repo:** https://github.com/Rikorose/DeepFilterNet
- **Releases:** https://github.com/Rikorose/DeepFilterNet/releases
- **Package:** https://pypi.org/project/deepfilternet/
- **Latest paper:** https://arxiv.org/abs/2305.08227
- **Demo:** https://huggingface.co/spaces/hshr/DeepFilterNet2
