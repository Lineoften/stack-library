---
id: ATL117
type: Model
title: "Omnilingual ASR"
description: "Meta's open speech recognition models for more than 1,600 languages, including hundreds no earlier system covered, under Apache 2.0."
resource: https://github.com/facebookresearch/omnilingual-asr
name: Omnilingual ASR
homepage: https://ai.meta.com/blog/omnilingual-asr-advancing-automatic-speech-recognition
repo: https://github.com/facebookresearch/omnilingual-asr
license: "Apache-2.0 (code and models); the training corpus on Hugging Face is CC-BY-4.0"
platforms: [macOS, Windows, Linux]
needs-gpu: recommended for the larger models (Meta's figures are on an NVIDIA A100); the 300M CTC model is small
ram: about 2 GiB (CTC 300M) to about 17 GiB (LLM 7B) of GPU memory, per Meta's table; downloads 1.3 to 30 GiB
difficulty: 3
interface: Python library (fairseq2)
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, transcription, stt, multilingual, low-resource-languages, african-languages, meta]
capabilities: []
---

# Omnilingual ASR

> **What it is.** Meta's open speech recognition models for more than 1,600 languages, including hundreds no earlier system covered, under Apache 2.0.

**The family.** Four sizes, 300M, 1B, 3B and 7B, in three kinds. The CTC models have 325M, 975M, 3.08B and 6.50B parameters. The LLM-ASR models, which add a language model decoder, have 1.63B, 2.28B, 4.38B and 7.80B. Both come in v1 and an improved v2 (December 2025), and the v2 LLM models also come as "Unlimited" versions for long audio. There is a 7.81B zero-shot model for languages it was not trained on, and self-supervised W2V encoders from 317M to 6.49B for training your own. Meta publishes no quantized builds; its files are FP32. Community conversions exist: sherpa-onnx int8 builds of the CTC 300M and 1B, and MLX 4-bit and 8-bit builds of the CTC 300M, 1B, 3B and 7B (per https://github.com/facebookresearch/omnilingual-asr and https://huggingface.co/api/models?search=omnilingual-asr, checked 2026-12-24).

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is a speech-to-text model: audio in, text out.

> **Why it exists.** Whisper and its rivals cover about a hundred languages well. Most of the world's languages had no speech recognition at all. Meta collected new recordings, including in Pakistan and Liberia, and trained models that it says reach a character error rate below 10 for 78% of more than 1,600 languages. New languages can be added from a few paired examples (per the README and https://arxiv.org/abs/2511.09690, checked 2026-12-24). Igbo (`ibo_Latn`), Yoruba (`yor_Latn`) and Hausa (`hau_Latn`) are in the list.

---

## What it does for a business

**Use it for.** Transcribing recordings in languages Whisper handles badly or not at all: many African, Asian and indigenous languages. A first draft of a transcript in a family or community language, for a native speaker to correct. Nothing leaves your computer, so private recordings stay private.

**What it saves.** Apache 2.0 for code and models, so commercial use is allowed and there is no per-minute fee. For many of these languages there is no paid service to compare with.

**Your files.** Audio stays on your computer. Models download once from Meta's servers into `~/.cache/fairseq2/assets/`.

---

## Stop here if…

- Your audio is English or another major language. [[whisper.cpp]] or [[WhisperX]] is simpler and well tested.
- You want an app. This is a Python research toolkit.
- You need final, publishable text in a low-resource language with no native speaker to check it.
- Your clips are longer than 40 seconds and you cannot use the Unlimited models. The CTC and LLM models only accept audio under 40 seconds.

---

## Try it in 60 seconds

```bash
brew install libsndfile          # macOS; audio support needs it
python3.12 -m venv omniasr && source omniasr/bin/activate
pip install omnilingual-asr
python - <<'EOF'
from omnilingual_asr.models.inference.pipeline import ASRInferencePipeline
pipe = ASRInferencePipeline(model_card="omniASR_CTC_300M_v2")
print(pipe.transcribe(["clip.wav"], lang=["ibo_Latn"], batch_size=1))
EOF
```

The package is at 0.2.0, released 15 December 2025, and needs Python 3.10 to 3.12 (per https://pypi.org/pypi/omnilingual-asr/json, checked 2026-12-24). The first run downloads the model.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install libsndfile
python3.12 -m venv omniasr && source omniasr/bin/activate
pip install omnilingual-asr
```

### Windows

`pip install omnilingual-asr` in Python 3.10 to 3.12. Audio support may need extra setup for libsndfile; the README points to fairseq2's Windows notes. Not tested by Line of Ten on Windows.

### Linux

```bash
sudo apt install libsndfile1     # Debian and Ubuntu
python3 -m venv omniasr && source omniasr/bin/activate
pip install omnilingual-asr
```

---

## First commands that prove it works

```python
from omnilingual_asr.models.inference.pipeline import ASRInferencePipeline
from omnilingual_asr.models.wav2vec2_llama.lang_ids import supported_langs

print(len(supported_langs), "ibo_Latn" in supported_langs)

# long recordings: the Unlimited LLM models
pipe = ASRInferencePipeline(model_card="omniASR_LLM_Unlimited_1B_v2")
print(pipe.transcribe(["interview.wav"], lang=["ibo_Latn"], batch_size=1))
```

Languages are written as `{language code}_{script}`, for example `eng_Latn` or `cmn_Hans`. Success is a list of transcripts, one per file.

---

## The sizes

From Meta's table (per https://github.com/facebookresearch/omnilingual-asr, checked 2026-12-24). Memory and speed are Meta's figures: batch 1, 30 seconds of audio, BF16, on an NVIDIA A100.

| Model | Parameters | Download (FP32) | GPU memory | Speed against LLM 7B |
|---|---|---|---|---|
| CTC 300M v2 | 325M | 1.3 GiB | about 2 GiB | 96x |
| CTC 1B v2 | 975M | 3.7 GiB | about 3 GiB | 48x |
| CTC 3B v2 | 3.08B | 12.0 GiB | about 8 GiB | 32x |
| CTC 7B v2 | 6.50B | 25.0 GiB | about 15 GiB | 16x |
| LLM 300M v2 | 1.63B | 6.1 GiB | about 5 GiB | about 1x |
| LLM 1B v2 | 2.28B | 8.5 GiB | about 6 GiB | about 1x |
| LLM 3B v2 | 4.38B | 17.0 GiB | about 10 GiB | about 1x |
| LLM 7B v2 | 7.80B | 30.0 GiB | about 17 GiB | 1x |
| LLM 7B zero-shot | 7.81B | 30.0 GiB | about 20 GiB | about 0.5x |

The Unlimited v2 LLM models have the same sizes as the LLM models.

---

## What you can build

- Draft transcripts of interviews and family recordings in under-served languages
- A mixed-language workflow: Whisper for the English parts, Omnilingual ASR for the rest
- Searchable archives of community radio or oral history
- A fine-tuned model for your own language or dialect, with Meta's training recipes

---

## Line of Ten verdict

Tested, and we recommend it for languages Whisper does not cover. We used it to transcribe the Igbo passages of a mixed English and Igbo recording on an Apple M4 Pro with 48 GB, with Whisper doing the English. It caught a good share of the Igbo, which Whisper could not, but the output has no tone marks and some passages could not be made out. Treat its output as a draft: a native speaker must check every passage before you rely on it.

Start with a CTC model for speed and the LLM models for accuracy. For anything over 40 seconds, use an Unlimited model or cut the audio first.

---

## Pairs with

- [[whisper.cpp]] or [[WhisperX]] - for the English parts of a mixed recording
- [[DeepFilterNet]] - clean noisy audio first
- [[ffmpeg]] - cut long recordings into clips under 40 seconds
- [[Python with uv]] - a clean Python 3.12 environment

---

## Closest alternatives

- **Meta MMS** - Meta's earlier massively multilingual speech models, about 1,100 languages. [Homepage](https://github.com/facebookresearch/fairseq/tree/main/examples/mms)
- **[[whisper.cpp]]** - Whisper, about a hundred languages, much simpler to run.
- **[[Parakeet]]** - English and 24 European languages, fast.

---

## Gotchas

- **40-second limit.** The CTC and LLM models only take audio under 40 seconds. Use the Unlimited models or split the file.
- **No tone marks.** For tonal languages such as Igbo, expect plain Latin letters. Meaning can be lost.
- **Python 3.10 to 3.12 only.** Newer Python fails to install.
- **libsndfile is required** for audio input.
- **Big FP32 files.** The 7B models are 25 to 30 GiB each.
- **Research toolkit.** It runs on fairseq2, which is built for research. Expect rough edges.

---

## Resources

- **Repo:** https://github.com/facebookresearch/omnilingual-asr
- **Paper:** https://arxiv.org/abs/2511.09690
- **Demo:** https://huggingface.co/spaces/facebook/omniasr-transcriptions
- **Corpus:** https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- **Package:** https://pypi.org/project/omnilingual-asr/
- **Blog:** https://ai.meta.com/blog/omnilingual-asr-advancing-automatic-speech-recognition
