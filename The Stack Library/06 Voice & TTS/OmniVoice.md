---
id: ATL121
type: Model
title: "OmniVoice"
description: "A text-to-speech model from the k2-fsa team that clones a voice or designs one from a description, in more than 600 languages. Its weights are non-commercial."
resource: https://github.com/k2-fsa/OmniVoice
name: OmniVoice
homepage: https://zhu-han.github.io/omnivoice
repo: https://github.com/k2-fsa/OmniVoice
license: "Weights NON-COMMERCIAL: CC-BY-NC (per the maintainers), and the bundled Higgs Audio v2 tokenizer is under the Boson Higgs Audio 2 Community License. Code Apache-2.0."
platforms: [macOS (Apple Silicon), Windows, Linux]
needs-gpu: recommended (NVIDIA CUDA, Apple Silicon through PyTorch mps or mlx-audio, or Intel Arc)
ram: not published by the project; the model repo is a 3.3 GB download
difficulty: 3
interface: Python + CLI (omnivoice-infer) + local web demo (omnivoice-demo)
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, tts, text-to-speech, voice-cloning, voice-design, multilingual, non-commercial]
capabilities: []
---

# OmniVoice

> **What it is.** A text-to-speech model from the k2-fsa team that clones a voice or designs one from a description, in more than 600 languages. Its weights are non-commercial.

**The family.** One released model, `k2-fsa/OmniVoice`, with 613M parameters on a Qwen3-0.6B backbone, plus `k2-fsa/OmniVoice-Emilia`, a research checkpoint trained only on Chinese and English for reproducing the paper. The makers publish no quantized builds. Community builds exist: GGUF files at Q8_0 and Q4_K_M, ONNX int8 conversions, and MLX bf16 conversions for [[mlx-audio]] (per https://huggingface.co/api/models/k2-fsa/OmniVoice and https://huggingface.co/api/models?search=OmniVoice, checked 2026-12-24).

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is a text-to-speech model: text and an optional voice sample in, speech out.

> **Why it exists.** Most open voice-cloning models cover a few major languages. OmniVoice uses a diffusion language model style of decoding to reach more than 600 languages, with three modes: clone a voice from a short clip, design a voice from attributes such as "female, low pitch, british accent", or let it pick a voice. It also takes non-verbal tags such as `[laughter]` and pronunciation fixes in pinyin or phonemes. The makers report a real-time factor as low as 0.025 on a single H100 (per https://github.com/k2-fsa/OmniVoice, checked 2026-12-24).

**The licence, plainly.** The code is Apache 2.0, but the trained weights are not. The maintainers say the pre-trained model may only be used under CC-BY-NC because of its training data, that "the CC-BY-NC license does not allow any commercial usage", and that there is no commercially usable checkpoint yet (per https://github.com/k2-fsa/OmniVoice/issues/211 and https://github.com/k2-fsa/OmniVoice/issues/258, checked 2026-12-24). The bundled audio tokenizer adds the Boson Higgs Audio 2 Community License. The Hugging Face page currently shows no licence tag, so do not take the Apache 2.0 badge on GitHub as covering the weights.

---

## What it does for a business

**Use it for.** Non-commercial work only: personal projects, research, and drafts and tests in languages other voice models do not cover. Short lines in a designed voice that does not belong to a real person. Nothing leaves your computer, so scripts and voice samples stay private.

**What it saves.** Nothing for paid work, because you cannot use it commercially. For non-commercial work, no per-character fee.

**Your files.** Scripts and reference clips stay on your computer. If you leave out `ref_text`, it loads Whisper locally to transcribe your clip.

---

## Stop here if…

- **You will make money from the audio, or use it in a business. The weights are non-commercial (CC-BY-NC).** Use [[Qwen3-TTS]] (Apache 2.0) for cloning or [[Kokoro]] for preset voices.
- You need long reads such as full articles. In our tests it mispronounced and repeated words on long text.
- You need it faster than real time on a Mac. On Apple Silicon through PyTorch it ran slower than real time for us.
- You cannot get consent from the person whose voice you clone.

---

## Try it in 60 seconds

On an Apple Silicon Mac:

```bash
python3 -m venv ov && source ov/bin/activate
pip install torch==2.8.0 torchaudio==2.8.0
pip install omnivoice
omnivoice-infer --model k2-fsa/OmniVoice \
  --text "This is a test for text to speech." \
  --instruct "female, low pitch, british accent" \
  --output hello.wav
```

`omnivoice` is at 0.2.1, released 16 July 2026, and needs Python 3.10 or newer (per https://pypi.org/pypi/omnivoice/json, checked 2026-12-24). The first run downloads the model.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

As above. In Python, load the model with `device_map="mps"`. It also runs through [[mlx-audio]], which has an OmniVoice model and uses MLX bf16 weights from `mlx-community`.

### Windows

Install PyTorch for your CUDA version, then `pip install omnivoice`. The README also documents Intel Arc GPUs through PyTorch's XPU backend. Not tested by Line of Ten on Windows.

### Linux

```bash
pip install torch==2.8.0+cu128 torchaudio==2.8.0+cu128 --extra-index-url https://download.pytorch.org/whl/cu128
pip install omnivoice
```

Or clone the repo and run `uv sync`.

---

## First commands that prove it works

Clone a voice from a 3 to 10 second clip of the same language:

```bash
omnivoice-infer --model k2-fsa/OmniVoice \
  --text "This is my cloned voice." \
  --ref_audio ref.wav --ref_text "The exact words spoken in ref.wav." \
  --output clone.wav

# a local web UI for cloning and design
omnivoice-demo --ip 127.0.0.1 --port 8001
```

From Python, encode the clip once and reuse it with `model.create_voice_clone_prompt(...)` and `prompt.save("my_voice.pt")`. Success is a WAV at 24 kHz in the cloned or designed voice.

---

## What you can build

- Non-commercial voice drafts in hundreds of languages
- A designed character voice for a personal or research project
- Test audio for a speech app before you license a commercial voice

---

## Line of Ten verdict

We tested it, and it is good for short, non-commercial voice lines. Do not use it for anything you sell. It is good at designed voices and short lines, and its language range is far wider than other open models.

It falls short on long reads: on full articles it mispronounced words and doubled words, and splitting the text into short lines did not fix it. On an Apple M4 Pro with 48 GB through PyTorch on the GPU, it took about 113 seconds to make 77 seconds of audio with a 21-second reference clip. That clip was longer than the 3 to 10 seconds the makers advise, which slows it down. Keep reference clips short and lines short.

For any paid or business work, choose [[Qwen3-TTS]] instead.

---

## Pairs with

- [[mlx-audio]] - runs it on Apple Silicon with MLX
- [[ffmpeg]] - trim the reference clip to 3 to 10 seconds
- [[whisper.cpp]] - transcribe the reference clip for `ref_text`

---

## Closest alternatives

- **[[Qwen3-TTS]]** - Apache 2.0 cloning in ten languages; the commercial-safe choice.
- **[[Kokoro]]** - Apache 2.0, preset voices, small and fast.
- **[[Voicebox]]** - an app that bundles OmniVoice as an opt-in engine, marked non-commercial.
- **F5-TTS** - cloning, also non-commercial (CC-BY-NC weights). [Homepage](https://github.com/SWivid/F5-TTS)

---

## Gotchas

- **Non-commercial weights.** Said three times on this page because it matters: no commercial use.
- **Licence badges disagree.** GitHub shows Apache 2.0 (the code). The weights are CC-BY-NC, per the maintainers.
- **Short reference clips.** Over 20 seconds, it warns that generation slows and cloning quality drops.
- **Same-language clips.** A clip in another language gives the output that language's accent.
- **Voice design is trained on Chinese and English.** Other languages can be unstable.
- **Numbers.** Pass `normalize_text=True` (needs `pip install "omnivoice[tn]"`) so "2345" is read as a number.

---

## Resources

- **Repo:** https://github.com/k2-fsa/OmniVoice
- **Model:** https://huggingface.co/k2-fsa/OmniVoice
- **Paper:** https://arxiv.org/abs/2604.00688
- **Demo page:** https://zhu-han.github.io/omnivoice
- **Licence statements:** https://github.com/k2-fsa/OmniVoice/issues/258 and https://github.com/k2-fsa/OmniVoice/issues/211
- **On a Mac with MLX:** https://github.com/Neywa-Labs/mlx-audio/tree/main/mlx_audio/tts/models/omnivoice
