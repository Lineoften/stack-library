---
id: ATL148
type: Model
title: "T-Decision-1"
description: "T-Tech's open decision models in five sizes, with the maker's own GGUF files, for scoring text and images against your own questions."
resource: https://huggingface.co/t-tech/T-Decision-1-9B-GGUF
name: T-Decision-1
homepage: https://huggingface.co/blog/t-tech/t-decision-1
repo: https://huggingface.co/t-tech/T-Decision-1-9B
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: GGUF files from 3.85 GB (4B Q4_K_M) to 10.48 GB (9B Q8_0), plus the image file and room for context
difficulty: 3
interface: Model weights (GGUF, BF16, FP8), served by llama.cpp, SGLang or vLLM, with the maker's Python adapter
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, decision-model, classification, routing, gguf, vision, experimental]
capabilities: [vision]
---

# T-Decision-1

> **What it is.** A family of decision models from T-Tech. You give it a passage and some questions. It returns a yes/no probability, a choice from labels you supply, or a score on a rubric. It writes no text. It works in Russian and English.

**The family.** Five sizes, all fine-tuned from Qwen models: 0.8B (1.11B parameters), 2B (2.72B), 4B (5.17B), 9B (9.41B) and 27B (27.36B). The 0.8B to 9B are built on Qwen3.5; the 27B on Qwen3.8. Each size has two quantized repos from the maker: a GGUF repo with Q4_K_M, Q5_K_M, Q6_K and Q8_0 files plus an image projector file, and an FP8 repo. That is ten quantized repos in all. Community builds exist too, such as ONNX and other GGUF versions (per https://huggingface.co/api/models?author=t-tech&search=T-Decision and https://huggingface.co/api/models/t-tech/T-Decision-1-9B, checked 2026-12-24).

**Capabilities.** Vision (per https://huggingface.co/t-tech/T-Decision-1-9B, checked 2026-12-24). It answers questions about images through the projector file. It has no tool calling and no reasoning mode: it picks among options, it does not write. LM Studio has no page for it.

> **Why it exists.** Small decisions run all the time in an agent or a support queue: route this, flag that, check this reply. A chat model is slow and wordy for that. T-Tech trained one model family that reads once and scores every option, so you get a number you can set a threshold on.

---

## What it does for a business

**Use it for.** Sorting incoming emails and tickets by team and urgency. Checking a draft reply against your policy before it goes out. Deciding which model or tool should handle a request. Scoring a call transcript against a checklist. Answering a yes/no question about a screenshot or a receipt. Run locally, the customer's message stays on your computer.

**What it saves.** No per-call fees, and no long generations to parse. One small model can replace a stack of single-purpose classifiers, because you write the questions in each request.

**Your files.** The weights run on your computer through llama.cpp. The adapter talks to your own local server. Nothing is sent out unless you point it at a remote server.

---

## The sizes

From T-Tech's model cards and the Hugging Face API (per https://huggingface.co/t-tech/T-Decision-1-9B and https://huggingface.co/api/models/t-tech/T-Decision-1-9B-GGUF, checked 2026-12-24):

| Model | Parameters | Base | Q4_K_M file | Q8_0 file | Input |
|---|---|---|---|---|---|
| 0.8B | 1.11B | Qwen3.5-0.8B | 0.98 GB | 1.32 GB | Text, image |
| 2B | 2.72B | Qwen3.5-2B | 2.17 GB | 3.03 GB | Text, image |
| 4B | 5.17B | Qwen3.5-4B | 3.85 GB | 5.75 GB | Text, image |
| 9B | 9.41B | Qwen3.5-9B | 6.88 GB | 10.48 GB | Text, image |
| 27B | 27.36B | Qwen3.8-27B | 18.24 GB | 29.79 GB | Text, image |

The maker's serving examples use a 32,768-token context. The image projector file adds 0.21 GB (0.8B) to 0.93 GB (27B). None of the repos is gated.

On T-Tech's own English index the 4B scores 76.52 and the 9B 78.10, out of 100. Its Q4_K_M build of the 4B loses about 0.3 points against full precision (per https://huggingface.co/t-tech/T-Decision-1-4B-GGUF, checked 2026-12-24). These are the maker's numbers, not ours.

---

## Stop here if…

- You want a one-command install. There is no Ollama or LM Studio build. You run llama-server and a Python adapter yourself.
- You work in a language other than Russian or English. Those are the two languages it was trained and measured on.
- You want the model to explain its answer. It returns probabilities only.

---

## Try it in 60 seconds

This takes more than 60 seconds the first time, because you need llama.cpp and a 4 GB download.

```bash
# 1. Download the 4B GGUF repo (model files, image file, tokenizer, adapter)
pip install -U huggingface_hub
hf download t-tech/T-Decision-1-4B-GGUF --local-dir T-Decision-1-4B-GGUF

# 2. Serve it with llama.cpp (command from the maker's card)
export MODEL_DIR=./T-Decision-1-4B-GGUF
llama-server --model "$MODEL_DIR/T-Decision-1-4B-Q5_K_M.gguf" \
  --mmproj "$MODEL_DIR/mmproj-BF16.gguf" --alias T-Decision-1 \
  --host 127.0.0.1 --port 30000 --ctx-size 32768 \
  --batch-size 32768 --ubatch-size 32768 --parallel 1 \
  --no-cache-prompt --no-context-shift --n-gpu-layers 999 --flash-attn on

# 3. In a second terminal, start the adapter on port 8000
pip install httpx aiohttp transformers
python3 "$MODEL_DIR/src/tdecision_adapter.py" --backend llama \
  --url http://127.0.0.1:30000 --model-path "$MODEL_DIR/tokenizer" --port 8000
```

Then ask it a question:

```bash
curl -fsS http://127.0.0.1:8000/v1/systemone \
  -H 'Content-Type: application/json' \
  -d '{"state": "The customer returned an unopened item after 12 days. Returns are allowed for 30 days.",
       "questions": {"in_window": {"type": "noul", "instructions": "Is the return within the allowed window?"}}}'
```

Commands per https://huggingface.co/t-tech/T-Decision-1-4B-GGUF, checked 2026-12-24. The `hf download` command comes from the `huggingface_hub` package.

---

## Where to get it

- **Full weights:** `t-tech/T-Decision-1-0.8B`, `-2B`, `-4B`, `-9B`, `-27B`
- **GGUF (the maker's own):** the same names with `-GGUF`, each with Q4_K_M, Q5_K_M, Q6_K and Q8_0 files, `mmproj-BF16.gguf`, a `tokenizer/` folder and `src/tdecision_adapter.py`
- **FP8:** the same names with `-FP8`, for SGLang or vLLM on NVIDIA GPUs
- **Not on Ollama or LM Studio** (searched https://ollama.com/search?q=decision and https://lmstudio.ai/models, checked 2026-12-24)

---

## Line of Ten verdict

Not tested by Line of Ten yet. On paper it is the strongest open decision model you can run on your own computer: Apache 2.0, five sizes, and the maker ships its own GGUF files, so the 4B and 9B fit an ordinary computer. It is our pick for this category, but not tested yet.

What to watch. The setup is two programs, llama-server and the adapter, and the maker tested one pinned llama.cpp build. The flags matter: prompt caching must stay off, so each question is read in full. Its probabilities are a starting point. Tune the threshold on a few hundred of your own examples before you let it act alone.

---

## Pairs with

- [[Ollama]] or [[LM Studio]] - for the chat model that handles the cases the decision model passes on
- [[Promptfoo]] - to test your thresholds against a set of known answers
- [[Python with uv]] - a clean environment for the adapter

---

## Closest alternatives

- **[[Nemotron 3.5 Decision 8B]]** - one command in Ollama, text only.
- **[[Intern-Decision-4B]]** - reads images too, but the maker's code needs an NVIDIA GPU.

---

## Gotchas

- **Use the matching tokenizer.** The adapter needs the `tokenizer/` folder from the same GGUF repo. Do not mix sizes.
- **Keep the image file if you want images.** `mmproj-BF16.gguf` is what lets it read pictures.
- **Leave the serving flags alone.** `--no-cache-prompt`, `--no-context-shift` and one large batch are there so each question is read whole. Change them and the scores can drift.
- **The licence is Apache 2.0, with a warning.** The card says the deployer is responsible for any extra training and oversight needed to meet safety standards.
- **Russian and English only.** Results in other languages are not measured.

---

## Resources

- **Blog post:** https://huggingface.co/blog/t-tech/t-decision-1
- **Model card (9B):** https://huggingface.co/t-tech/T-Decision-1-9B
- **GGUF (4B):** https://huggingface.co/t-tech/T-Decision-1-4B-GGUF
- **GGUF (9B):** https://huggingface.co/t-tech/T-Decision-1-9B-GGUF
- **Leaderboard:** https://huggingface.co/spaces/t-tech/t-decision-1-leaderboard
