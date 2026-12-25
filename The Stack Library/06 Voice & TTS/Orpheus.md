---
id: ATL097
type: Tool
title: "Orpheus TTS"
description: "Canopy Labs' 3B text-to-speech model, built on Llama 3.2, with eight natural English voices and tags for laughs, sighs and other sounds."
resource: https://github.com/canopyai/Orpheus-TTS
name: Orpheus TTS
homepage: https://canopylabs.ai
repo: https://github.com/canopyai/Orpheus-TTS
license: "Apache-2.0 (code; weights as labelled by Canopy Labs); built on Llama 3.2 3B Instruct, so the Llama 3.2 Community License terms should be treated as applying too"
platforms: [Linux, macOS (via mlx-audio)]
needs-gpu: true for the official vLLM route; on a Mac, Apple Silicon through mlx-audio; a llama.cpp no-GPU example is in the repo
ram: not published by the project; the MLX bf16 model is a 6.6 GB download
difficulty: 3
interface: Python; CLI through mlx-audio
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [tts, text-to-speech, narration, podcast, voiceover, audio]
---

# Orpheus TTS

> **What it is.** Canopy Labs' 3B text-to-speech model, built on Llama 3.2, with eight natural English voices and tags for laughs, sighs and other sounds.

> **Why it exists.** Most open voices sound read rather than spoken. Orpheus uses a language model as the speech engine: Canopy Labs fine-tuned a Llama 3B backbone on more than 100,000 hours of English speech, so it picks up rhythm, emphasis and small human sounds (per https://github.com/canopyai/Orpheus-TTS, checked 2026-12-24). The finetuned model speaks in eight preset voices: tara, leah, jess, leo, dan, mia, zac and zoe. You can drop tags such as `<laugh>`, `<sigh>` or `<chuckle>` into the text. It is for narration and podcasts where a warm, natural voice matters more than a cloned one.

---

## What it does for a business

**Use it for.** Podcast and article narration, character lines in games, and voiceover where the delivery has to sound human.

**What it saves.** No per-character fees. It runs on your own GPU or Mac.

**Your files.** Scripts stay on your computer when you run it locally. Canopy Labs also points to Baseten for hosted inference; that route sends text to a cloud service.

---

## Stop here if…

- You need to clone a specific voice. The repo lists zero-shot cloning, but mlx-audio warns that cloning does not work reliably on Orpheus. Use [[Qwen3-TTS]].
- You need a language other than English from a stable release. The other languages are an April 2025 research preview.
- You need a project with active releases. The last model update was in May 2025.
- Your product could pass 700 million monthly active users. The Llama 3.2 licence then needs a separate licence from Meta.

---

## Try it in 60 seconds

On an Apple Silicon Mac, through [[mlx-audio]], as on the MLX model card:

```bash
pip install -U mlx-audio
python -m mlx_audio.tts.generate --model mlx-community/orpheus-3b-0.1-ft-bf16 \
  --text "Hello world" --voice tara --temperature 0.6 --audio_format mp3
```

The first run downloads about 6.6 GB (per https://huggingface.co/api/models/mlx-community/orpheus-3b-0.1-ft-bf16, checked 2026-12-24). MP3 output needs ffmpeg.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

There is no official Mac route. Use [[mlx-audio]] with `mlx-community/orpheus-3b-0.1-ft-bf16`, an MLX conversion of `canopylabs/orpheus-3b-0.1-ft` made with mlx-audio 0.0.3 and labelled Apache 2.0 (per https://huggingface.co/mlx-community/orpheus-3b-0.1-ft-bf16, checked 2026-12-24). mlx-audio runs it through its Llama model code, which uses that model by default, although Orpheus is not in the README's model table (per https://github.com/Neywa-Labs/mlx-audio/blob/main/mlx_audio/tts/models/llama/llama.py, checked 2026-12-24).

```bash
python3 -m venv orpheus-env
source orpheus-env/bin/activate
pip install -U mlx-audio
brew install ffmpeg   # for MP3 output
```

### Windows

The repo gives no Windows steps. Its no-GPU option is a llama.cpp example in `additional_inference_options/no_gpu`.

### Linux

The official route is vLLM on a GPU:

```bash
git clone https://github.com/canopyai/Orpheus-TTS.git
cd Orpheus-TTS && pip install orpheus-speech
pip install vllm==0.7.3   # the README's fix for a buggy later vLLM
```

`orpheus-speech` is at 0.1.0, released 17 March 2025 (per https://pypi.org/pypi/orpheus-speech/json, checked 2026-12-24). The Hugging Face weights are gated: sign in and accept the terms before the download works.

---

## First commands that prove it works

On a Mac:

```bash
# a long piece; raise max_tokens so the end is not cut off
mlx_audio.tts.generate --model mlx-community/orpheus-3b-0.1-ft-bf16 \
  --text "Welcome back to the show. <chuckle> Today we have a lot to cover." \
  --voice leo --temperature 0.6 --max_tokens 3500
```

From Python:

```python
from mlx_audio.tts.utils import load_model

model = load_model("mlx-community/orpheus-3b-0.1-ft-bf16")
for result in model.generate(text="Welcome back to the show.", voice="tara", temperature=0.6):
    audio = result.audio
```

On Linux with vLLM, the README's example is `OrpheusModel(model_name="canopylabs/orpheus-tts-0.1-finetune-prod", max_model_len=2048)` and then `generate_speech(prompt=..., voice="tara")`, which streams 24 kHz mono audio. Success is clear speech in the chosen voice, with the tags performed rather than read out.

---

## What you can build

- A narrated podcast or audio edition of articles
- Character voices for a game or an animated series
- Voiceover that needs a laugh, a sigh or a pause to land
- A local voice for an assistant, alongside [[Ollama]]

---

## Line of Ten verdict

In production. Orpheus is our narration pick: in our testing its delivery sounds spoken rather than read. Our picks among its voices are tara and jess (female) and leo (male). On a Mac, run it through [[mlx-audio]] with `mlx-community/orpheus-3b-0.1-ft-bf16`. Set `max_tokens` to 3500: in our testing a 400-character piece needed about 2,300 tokens, and a lower cap cut it off.

Three caveats. The project is stale: the GitHub repo has no releases and its last push was 5 December 2025, and the finetuned model last changed on 6 May 2025 (per https://api.github.com/repos/canopyai/Orpheus-TTS and https://huggingface.co/api/models/canopylabs/orpheus-3b-0.1-ft, checked 2026-12-24). The official route is vLLM on a GPU server, not a Mac. And the licence is layered, see Gotchas.

---

## Pairs with

- [[mlx-audio]] - runs it on Apple Silicon
- [[Qwen3-TTS]] - for when you need a cloned voice
- [[Kokoro]] - smaller and faster for plain readouts
- [[WhisperX]] - check every word was read, or make subtitles
- [[ffmpeg]] - join pieces, even loudness and lay the voice under video

---

## Closest alternatives

- **Kokoro** - Small, fast, Apache 2.0, fewer human touches. See [[Kokoro]].
- **Qwen3-TTS** - Apache 2.0 voice cloning. See [[Qwen3-TTS]].
- **Dia** - Dialogue-focused TTS that also runs in mlx-audio. [Homepage](https://github.com/nari-labs/dia)
- **Sesame CSM** - Conversational speech, runs in mlx-audio. [Homepage](https://github.com/SesameAILabs/csm)

---

## Gotchas

- **Layered licence.** Canopy Labs labels the code and the weights Apache 2.0, but the Hugging Face metadata lists `meta-llama/Llama-3.2-3B-Instruct` as the base model (per https://huggingface.co/api/models/canopylabs/orpheus-3b-0.1-pretrained, checked 2026-12-24). Meta's Llama 3.2 Community License covers derivative works. If you distribute the model or a product that contains it, it asks you to include a copy of the licence and show "Built with Llama". A model you train from it and distribute must have a name starting with "Llama". Use must follow Meta's Acceptable Use Policy, and companies over 700 million monthly active users need Meta's permission (per https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE, checked 2026-12-24). Narration audio you publish is output, not the model, but read both licences before you ship the model in an app.
- **Gated weights.** The `canopylabs` models need a Hugging Face sign-in and accepted terms. The `mlx-community` copy is not gated.
- **Repetition penalty.** The README says `repetition_penalty` of 1.1 or more is needed for stable output. Higher values and higher temperature make it speak faster.
- **Long pieces get cut off.** Set `max_tokens` high enough for the text, or split it.
- **Repo name.** The repo is `canopyai/Orpheus-TTS`. `canopylabs/orpheus-tts` on GitHub does not exist; `canopylabs` is the Hugging Face name.
- **Setup errors from PyPI.** The README says a KV cache or `max_model_len` error means the PyPI package is behind; use the repo's `orpheus_tts_pypi` folder instead.

---

## Resources

- **Homepage:** https://canopylabs.ai
- **Repo:** https://github.com/canopyai/Orpheus-TTS
- **Finetuned model:** https://huggingface.co/canopylabs/orpheus-3b-0.1-ft
- **MLX model for Macs:** https://huggingface.co/mlx-community/orpheus-3b-0.1-ft-bf16
- **Package:** https://pypi.org/project/orpheus-speech/
- **Multilingual research preview:** https://huggingface.co/collections/canopylabs/orpheus-multilingual-research-release-67f5894cd16794db163786ba
- **Llama 3.2 licence:** https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
