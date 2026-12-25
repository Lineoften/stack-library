---
id: ATL089
type: Tool
title: "Kokoro"
description: "A small, fast, Apache-licensed text-to-speech model (82M parameters) with 54 ready-made voices in eight languages."
resource: https://github.com/hexgrad/kokoro
name: Kokoro
homepage: https://huggingface.co/hexgrad/Kokoro-82M
repo: https://github.com/hexgrad/kokoro
license: "Apache-2.0 (code and weights)"
platforms: [macOS, Windows, Linux]
needs-gpu: false (runs on CPU; CUDA or Apple Silicon GPU optional)
ram: not published by the project; the model is 82M parameters
difficulty: 1
interface: Python + CLI
status: in-production
first-added: 2026-11-11
last-reviewed: 2026-12-24
tags: [tts, text-to-speech, voiceover, narration, audio]
---

# Kokoro

> **What it is.** A small, fast, Apache-licensed text-to-speech model (82M parameters) with 54 ready-made voices in eight languages.

> **Why it exists.** Good open text-to-speech models tend to be large and slow, and small ones tend to sound robotic. Kokoro is an 82-million-parameter model built on the StyleTTS 2 architecture and released with Apache-licensed weights, and its model card says it delivers "comparable quality to larger models" while being faster and cheaper to run. The `kokoro` pip package wraps it in a few lines of Python and a simple command line. It is for anyone who needs clean voiceover or narration from text with the least setup, on an ordinary laptop. It does not clone voices: you pick one of its built-in voices. It is this vault's fast, simple voiceover pick.

---

## What it does for a business

**Use it for.** Voiceovers for explainer and training videos, spoken versions of articles, and read-aloud features, in 54 ready-made voices.

**What it saves.** Apache 2.0 for code and weights, and it runs on an ordinary CPU, so there is no per-character fee or voice subscription.

**Your files.** Scripts are turned into speech on your own computer, so unpublished copy never leaves it.

---

## Stop here if…

- You need to clone a specific person's voice. Kokoro only offers its built-in voices; use [[Qwen3-TTS]] instead.
- You are on Python 3.13 or newer and want the `kokoro` package (0.9.4), which requires Python 3.10 to 3.12. kokoro-onnx supports 3.13; see the verdict.
- You need a language outside its eight: American and British English, Spanish, French, Hindi, Italian, Japanese, Brazilian Portuguese and Mandarin Chinese.
- You want fine control of emotion or delivery. You choose a voice and a speed; there are no emotion controls.

---

## Try it in 60 seconds

```bash
pip install "kokoro>=0.9.4" soundfile
python3 -m kokoro --text "The quick brown fox jumps over the lazy dog." -o hello.wav
```

The first run downloads the model and the default voice (`af_heart`) from Hugging Face. On Linux and Windows, install espeak-ng first (see below).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
python3 -m venv kokoro-env
source kokoro-env/bin/activate
pip install "kokoro>=0.9.4" soundfile
```

Use Python 3.10, 3.11 or 3.12. Kokoro runs on the CPU by default. On Apple Silicon (M1 to M4), the README says to set an environment variable to use the GPU:

```bash
PYTORCH_ENABLE_MPS_FALLBACK=1 python run-your-kokoro-script.py
```

The README gives no macOS step for espeak-ng. The English text processor (misaki) depends on `espeakng-loader`, a package that ships espeak-ng, which may explain why.

### Windows

```powershell
python -m venv kokoro-env
kokoro-env\Scripts\activate
pip install "kokoro>=0.9.4" soundfile
```

Then install espeak-ng, which Kokoro uses as a fallback for unusual English words and for some other languages. The README's steps: go to the espeak-ng releases page, open the latest release, download the `.msi` file for your system and run it.

### Linux

```bash
sudo apt-get install espeak-ng
python3 -m venv kokoro-env
source kokoro-env/bin/activate
pip install "kokoro>=0.9.4" soundfile
```

For Japanese or Mandarin, also install the extra text processing: `pip install "misaki[ja]"` or `pip install "misaki[zh]"`. If you hit dependency problems, the README offers a conda `environment.yml`.

---

## First commands that prove it works

```bash
# speak a line with the default voice (American English, af_heart)
python3 -m kokoro --text "Kokoro is running on this machine." -o test.wav

# a British English voice, reading from a text file
python3 -m kokoro -i script.txt -m bf_emma -o narration.wav

# slower delivery
python3 -m kokoro -i script.txt -m bm_george -s 0.9 -o narration-slow.wav
```

Each command writes a 24 kHz mono WAV. Success is a file that plays back clearly in the chosen voice. The language is taken from the first letter of the voice name (`a` American, `b` British, and so on), or set with `-l`. The full voice list is on the model's VOICES page.

The same thing from Python, as in the README:

```python
from kokoro import KPipeline
import soundfile as sf

pipeline = KPipeline(lang_code='b')  # 'b' = British English; must match the voice
generator = pipeline("Kokoro is running on this machine.", voice='bf_emma')
for i, (gs, ps, audio) in enumerate(generator):
    sf.write(f'{i}.wav', audio, 24000)
```

Long text is split on line breaks and produces one audio chunk per segment.

---

## What you can build

- Voiceover for explainer videos and screen recordings
- Spoken versions of articles and newsletters
- Read-aloud features in an app, served from your own computer
- Placeholder or guide narration while a script is still changing
- Multilingual voice prompts for a kiosk or an internal tool
- Fully offline speech for a local assistant, alongside [[Ollama]]

---

## Line of Ten verdict

In production. Kokoro is our pick for a quick, clean preset voice. Use [[Qwen3-TTS]] when you need a cloned voice and [[Orpheus]] for warmer narration. We recommend running the model through `kokoro-onnx`, an MIT-licensed ONNX runtime wrapper, rather than the `kokoro` package, because it supports Python 3.13 (`>=3.10,<3.14`) and `kokoro` stops at 3.12 (per https://pypi.org/pypi/kokoro-onnx/json and https://github.com/thewh1teagle/kokoro-onnx, checked 2026-12-24). Install it with `pip install -U kokoro-onnx`, then download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from that repo's releases.

It stays the plain-voiceover pick, but the project is dormant. The last PyPI release of `kokoro` is 0.9.4 on 5 April 2025, the GitHub repo has no releases and its last push was on 6 August 2025, and the Hugging Face model last changed on 10 April 2025 (per https://pypi.org/pypi/kokoro/json, https://api.github.com/repos/hexgrad/kokoro and https://huggingface.co/api/models/hexgrad/Kokoro-82M, checked 2026-12-24). It still works. Do not expect fixes.

---

## Pairs with

- [[WhisperX]] - transcribe the result to check every word was read correctly, or to make subtitles
- [[ffmpeg]] - convert the WAV, join segments and lay the voice under video
- [[Ollama]] - draft or tidy a script locally before it is voiced
- [[LTX-2]] - generated footage to put the voiceover on
- [[Python with uv]] - a clean environment on a supported Python version
- [[mlx-audio]] - runs Kokoro on Apple Silicon through MLX
- [[Qwen3-TTS]] - for when you need a cloned voice
- [[Orpheus]] - for warmer, more expressive narration

---

## Closest alternatives

- **Coqui XTTS-v2** - Voice cloning from a short sample, at the cost of a larger model; the weights are under the non-commercial CPML. [Homepage](https://github.com/idiap/coqui-ai-TTS)
- **Kitten TTS** - An even smaller Apache-2.0 model aimed at CPU and edge devices. [Homepage](https://github.com/KittenML/KittenTTS)
- **MeloTTS** - MIT-licensed multilingual TTS from MyShell. [Homepage](https://github.com/myshell-ai/MeloTTS)
- **mlx-audio** - An MLX library for Apple Silicon that runs Kokoro (`mlx-community/Kokoro-82M-bf16`). See [[mlx-audio]]. [Homepage](https://github.com/Neywa-Labs/mlx-audio)
- **kokoro-onnx** - The same Kokoro model on ONNX Runtime, MIT-licensed, Python 3.10 to 3.13. Our recommended route. [Homepage](https://github.com/thewh1teagle/kokoro-onnx)

---

## Gotchas

- **Python version ceiling.** `kokoro` 0.9.4 declares Python 3.10 to 3.12; on 3.13, pip will refuse it or pick an older release.
- **Voice and language must match.** The README warns that `lang_code` must match the voice; the CLI logs a warning if they differ.
- **espeak-ng on Linux and Windows.** Without it, unusual words and some languages fall back badly or fail.
- **Apple Silicon needs the environment variable.** Without `PYTORCH_ENABLE_MPS_FALLBACK=1` it runs on the CPU.
- **Dormant since 2025.** The last PyPI release (0.9.4) was on 5 April 2025, the last push to GitHub on 6 August 2025, and the model (v1.0) dates from 27 January 2025 (checked 2026-12-24).
- **Look-alike websites.** The model card warns that sites with "kokoro" in their domain are not affiliated with the project and are likely scams. Install only from PyPI and Hugging Face.

---

## Resources

- **Homepage:** https://huggingface.co/hexgrad/Kokoro-82M
- **Docs:** https://github.com/hexgrad/kokoro#readme
- **Repo:** https://github.com/hexgrad/kokoro
- **Package:** https://pypi.org/project/kokoro/
- **Voices:** https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md
- **Samples:** https://huggingface.co/hexgrad/Kokoro-82M/blob/main/SAMPLES.md
- **Demo:** https://huggingface.co/spaces/hexgrad/Kokoro-TTS
- **espeak-ng releases:** https://github.com/espeak-ng/espeak-ng/releases
