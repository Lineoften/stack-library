---
id: ATL096
type: Tool
title: "Qwen3-TTS"
description: "Alibaba's Apache-licensed text-to-speech models that clone a voice from a short sample, design a voice from a description, or speak in preset voices, in ten languages."
resource: https://github.com/QwenLM/Qwen3-TTS
name: Qwen3-TTS
homepage: https://huggingface.co/collections/Qwen/qwen3-tts
repo: https://github.com/QwenLM/Qwen3-TTS
license: "Apache-2.0 (code and weights)"
platforms: [macOS (via mlx-audio), Linux]
needs-gpu: true for the official package (examples use an NVIDIA CUDA GPU); on a Mac, Apple Silicon through mlx-audio
ram: not published by the project; the 1.7B Base model in MLX bf16 is a 4.5 GB download
difficulty: 3
interface: Python + web demo; CLI through mlx-audio
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [tts, text-to-speech, voice-cloning, voiceover, narration, audio]
---

# Qwen3-TTS

> **What it is.** Alibaba's Apache-licensed text-to-speech models that clone a voice from a short sample, design a voice from a description, or speak in preset voices, in ten languages.

> **Why it exists.** Good voice cloning used to mean a paid cloud service or open weights under a non-commercial licence. The Qwen team released Qwen3-TTS on 22 January 2026 in two sizes, 0.6B and 1.7B, with code and weights under Apache 2.0 (per https://github.com/QwenLM/Qwen3-TTS and https://huggingface.co/api/models/Qwen/Qwen3-TTS-12Hz-1.7B-Base, checked 2026-12-24). The Base models clone a voice from about three seconds of audio. The CustomVoice models speak in nine preset voices and take style instructions. The 1.7B VoiceDesign model makes a new voice from a written description. It is this vault's voice-cloning pick.

---

## What it does for a business

**Use it for.** Narration in your own voice, or a presenter's, without booking a studio. Consistent character voices across a series. Voiceover in ten languages. In our testing it cloned a voice well from a short clip.

**What it saves.** Apache 2.0 for code and weights, so there is no per-character fee and no voice-cloning subscription.

**Your files.** The voice sample and the scripts stay on your computer. Nothing is sent to Alibaba.

---

## Stop here if…

- You only need a clean voice and do not care whose. [[Kokoro]] is smaller, faster and simpler.
- You have no NVIDIA GPU and no Apple Silicon Mac. The official examples load the model on `cuda:0`.
- You need a language outside its ten: Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish and Italian.
- You cannot get consent from the person whose voice you clone. Do not clone a voice without it.

---

## Try it in 60 seconds

On an Apple Silicon Mac, through [[mlx-audio]]:

```bash
pip install -U mlx-audio
mlx_audio.tts.generate --model mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
  --text 'Hello, world!' --voice Ryan --lang_code English
```

The first run downloads the model from Hugging Face. `Ryan` and `Aiden` are the English preset voices (per https://github.com/Neywa-Labs/mlx-audio/blob/main/mlx_audio/tts/models/qwen3_tts/README.md, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

The official package targets CUDA, so on a Mac use [[mlx-audio]] (Apple Silicon, Python 3.11 or newer):

```bash
python3 -m venv qwen-tts-env
source qwen-tts-env/bin/activate
pip install -U mlx-audio
```

mlx-audio converts the Qwen models to MLX under `mlx-community/`. For cloning, use a **Base** model: `mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16` (higher quality) or `mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16` (faster). Both are Apache 2.0 (per https://huggingface.co/api/models/mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16, checked 2026-12-24).

### Windows

The Qwen README does not name an operating system. Its examples assume an NVIDIA GPU. The same `pip` steps as Linux are the place to start; we have not tried them on Windows.

### Linux

The README recommends a fresh Python 3.12 environment:

```bash
conda create -n qwen3-tts python=3.12 -y
conda activate qwen3-tts
pip install -U qwen-tts
# optional, to cut GPU memory use on supported NVIDIA cards
pip install -U flash-attn --no-build-isolation
```

`qwen-tts` is at 0.1.1, released 6 February 2026 (per https://pypi.org/pypi/qwen-tts/json, checked 2026-12-24). If your computer has less than 96 GB of RAM and many CPU cores, the README says to build flash-attn with `MAX_JOBS=4`. vLLM-Omni also runs Qwen3-TTS, for offline inference only so far.

---

## First commands that prove it works

Clone a voice on a Mac with mlx-audio. Record 20 to 30 seconds of clean speech as `ref.wav` and write down the exact words spoken in it:

```bash
mlx_audio.tts.generate --model mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16 \
  --text "This is my cloned voice, running on this Mac." \
  --ref_audio ref.wav --ref_text "The exact words spoken in ref.wav."
```

The same thing from Python:

```python
from mlx_audio.tts.utils import load_model

model = load_model("mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16")
for result in model.generate(
    text="This is my cloned voice, running on this Mac.",
    ref_audio="ref.wav",
    ref_text="The exact words spoken in ref.wav.",
):
    audio = result.audio  # an mx.array waveform
```

Do not pass a `voice` name when you pass `ref_audio` and `ref_text`. The mlx-audio README warns that it causes a configuration conflict.

On Linux with the official package, the call is `generate_voice_clone` on `Qwen3TTSModel`, and `qwen-tts-demo Qwen/Qwen3-TTS-12Hz-1.7B-Base --ip 0.0.0.0 --port 8000` starts a web demo. Success is a WAV in the cloned voice that reads every word.

---

## What you can build

- Narration of articles, newsletters and video scripts in your own voice
- A consistent character voice for a series: design it once with VoiceDesign, then reuse it as a clone prompt
- Voiceover in ten languages from one speaker
- A private voice app on a Mac, with no network calls
- Audiobook drafts read in the author's voice

---

## Line of Ten verdict

In production. On a Mac, our recommended setup is [[mlx-audio]] with the 1.7B Base model in bf16. It is the cloning pick because the weights are Apache 2.0, it runs well on Apple Silicon, and a short sample is enough.

The repo is quiet. Its last push was on 17 March 2026 and it has no GitHub releases (per https://api.github.com/repos/QwenLM/Qwen3-TTS, checked 2026-12-24). The models still work. Watch for a successor.

---

## Pairs with

- [[mlx-audio]] - runs it on Apple Silicon
- [[Kokoro]] - for plain voiceover when you do not need a cloned voice
- [[Orpheus]] - preset narration voices with emotion tags
- [[WhisperX]] - transcribe the reference clip to get exact `ref_text`, and check the output
- [[ffmpeg]] - trim the reference clip, join pieces and lay the voice under video
- [[LTX-2]] - generated footage to put the voiceover on

---

## Closest alternatives

- **Coqui XTTS-v2** - Mature voice cloning; the weights are under the non-commercial CPML. [Homepage](https://github.com/idiap/coqui-ai-TTS)
- **[[OmniVoice]]** - Cloning in many languages and runs in mlx-audio, but its weights are non-commercial.
- **F5-TTS** - High-quality cloning, with CC-BY-NC weights. [Homepage](https://github.com/SWivid/F5-TTS)
- **Orpheus** - Expressive preset voices; its cloning is not reliable. See [[Orpheus]].

---

## Gotchas

- **Cloning needs a Base model.** CustomVoice and VoiceDesign models do not clone.
- **`ref_text` must match the clip.** Give the exact words spoken in the reference audio. A wrong transcript makes the clone drift.
- **CUDA-first official package.** The Qwen examples use `device_map="cuda:0"` and FlashAttention 2. On a Mac, go through mlx-audio.
- **Quiet repo.** No push since 17 March 2026, and the last PyPI release was 0.1.1 on 6 February 2026.
- **Consent.** Only clone a voice you own or have written permission to use, and label the result as AI-made.

---

## Resources

- **Homepage:** https://huggingface.co/collections/Qwen/qwen3-tts
- **Repo:** https://github.com/QwenLM/Qwen3-TTS
- **Package:** https://pypi.org/project/qwen-tts/
- **Paper:** https://arxiv.org/abs/2601.15621
- **Base model (1.7B):** https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- **MLX on a Mac:** https://github.com/Neywa-Labs/mlx-audio/blob/main/mlx_audio/tts/models/qwen3_tts/README.md
