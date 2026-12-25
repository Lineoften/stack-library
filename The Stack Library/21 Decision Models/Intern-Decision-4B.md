---
id: ATL150
type: Model
title: "Intern-Decision-4B"
description: "InternLM's open decision model that reads text and images and returns calibrated probabilities for your questions."
resource: https://huggingface.co/internlm/Intern-Decision-4B
name: Intern-Decision-4B
homepage: https://github.com/internlm/Intern-Decision
repo: https://huggingface.co/internlm/Intern-Decision-4B
license: Apache 2.0 (keep the Qwen licence file when redistributing)
platforms: [Linux, Windows]
needs-gpu: true
ram: 4.54B parameters in BF16; the maker's quick start uses an NVIDIA GPU
difficulty: 3
interface: Model weights (safetensors) with the maker's Python inference module
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, decision-model, classification, vision, experimental]
capabilities: [vision]
---

# Intern-Decision-4B

> **What it is.** A decision model from the InternLM team. You give it a passage, up to eight images and a list of questions. It returns a probability for every answer in one pass. It writes no text.

**The family.** Three sizes, all fine-tuned from Qwen3.5: 0.8B (0.85B parameters), 2B (2.21B) and 4B (4.54B). The maker publishes no quantized builds. Community builds exist: GGUF files of all three sizes, plus FP8, MLX, ONNX and Core ML versions of some sizes (per https://huggingface.co/api/models?search=Intern-Decision and https://huggingface.co/api/models/internlm/Intern-Decision-4B, checked 2026-12-24).

**Capabilities.** Vision (per https://huggingface.co/internlm/Intern-Decision-4B, checked 2026-12-24). It has no tool calling and no reasoning mode. LM Studio has no page for it.

> **Why it exists.** The makers wanted a small decision model that can look at pictures as well as text, so the same model can judge a screenshot, a photo or a scanned page against your questions.

---

## What it does for a business

**Use it for.** Checking photos, screenshots or scanned forms against yes/no questions: is this a receipt, is the label readable, is the form signed. Routing tickets that come with a picture. Scoring a page against a rubric. Run on your own machine, the images stay there.

**What it saves.** No per-image fees. The maker measured 44 ms per query for the 4B on one RTX 4090, so it can run on every item in a queue.

**Your files.** The weights and the inference code run on your own machine. Nothing is sent out.

---

## The sizes

From the model cards and the Hugging Face API (per https://huggingface.co/internlm/Intern-Decision-4B, checked 2026-12-24):

| Model | Parameters | Base | Input | Mean latency, RTX 4090 |
|---|---|---|---|---|
| Intern-Decision-0.8B | 0.85B | Qwen3.5 | Text, image | 33.98 ms |
| Intern-Decision-2B | 2.21B | Qwen3.5 | Text, image | 33.28 ms |
| Intern-Decision-4B | 4.54B | Qwen3.5-4B | Text, image | 44.16 ms |

Limits in the maker's code: 1 to 16 questions per request, up to 62 options per question, up to eight images, and 8,192 tokens of input by default. Longer inputs are rejected, not cut.

---

## Stop here if…

- You want to run it on a Mac with a one-command tool. There is no Ollama or LM Studio build, and the maker's quick start uses CUDA.
- You want to use a GGUF file in llama.cpp. The community GGUF files exist, but the maker's scoring code runs only on the Hugging Face weights.
- You need more than 16 questions in one request.

---

## Try it in 60 seconds

On a computer with an NVIDIA GPU and Python 3.12 or newer:

```bash
pip install -U huggingface_hub
hf download internlm/Intern-Decision-4B --local-dir Intern-Decision-4B
cd Intern-Decision-4B
pip install -r requirements.txt     # torch 2.9.1, transformers 5.14.1, Pillow
```

```python
from inference import DecisionEngine

engine = DecisionEngine(device="cuda")   # load once, reuse
request = {
    "state": "The customer was charged twice and asks for the extra payment back.",
    "questions": {
        "refund_requested": {"type": "noul", "instructions": "Is the customer asking for a refund?"},
    },
}
print(engine.predict(request)["answers"])
```

Code per https://huggingface.co/internlm/Intern-Decision-4B, checked 2026-12-24. The `hf download` command comes from the `huggingface_hub` package.

---

## Where to get it

- **Weights and inference code:** `internlm/Intern-Decision-0.8B`, `-2B`, `-4B`
- **Demo:** https://huggingface.co/spaces/internlm/intern-decision
- **Community GGUF:** for example `bombdefuser-124/Intern-Decision-4B-GGUF` (not from the maker)
- **Not on Ollama or LM Studio** (searched https://ollama.com/search?q=decision and https://lmstudio.ai/models, checked 2026-12-24)

---

## Line of Ten verdict

Not tested by Line of Ten yet. It is the open decision model for jobs where the evidence is a picture. The 4B leads its own benchmark table, and the maker fits a calibration setting for each size, so its probabilities are adjusted before you see them.

What to watch. The maker's code is written for NVIDIA GPUs, and the only implemented backend is Hugging Face Transformers. The `device` setting suggests other devices may work, but the makers do not document that. If you work on a Mac, [[T-Decision-1]] also reads images and has GGUF files. The same team posted a newer family, Sage-Decision-1.5, in December 2026; check it before you start.

---

## Pairs with

- [[Python with uv]] - a clean environment for the inference code
- [[Promptfoo]] - to test your thresholds against known answers
- [[Hugging Face]] - where the weights and demo live

---

## Closest alternatives

- **[[T-Decision-1]]** - five sizes, own GGUF files, also reads images.
- **[[Nemotron 3.5 Decision 8B]]** - text only, one command in Ollama.

---

## Gotchas

- **Use the inference module that ships with each size.** Each size has its own calibration value built in. The 4B's is 1.99241824.
- **The calibration is not a sampling temperature.** It changes the reported probabilities, not which option wins. Set `temperature=1` to see the raw ones.
- **Image paths are relative.** They resolve against `media_root`, which defaults to the working folder.
- **Licence.** Apache 2.0 on the card. The model is derived from Qwen3.5, and the repo keeps the Qwen licence as `LICENSE-QWEN`. Keep both when you redistribute.

---

## Resources

- **Model card:** https://huggingface.co/internlm/Intern-Decision-4B
- **Repo:** https://github.com/internlm/Intern-Decision
- **Demo:** https://huggingface.co/spaces/internlm/intern-decision
- **Technical report:** https://arxiv.org/abs/2610.22131
