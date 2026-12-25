---
id: ATL143
type: Model
title: "K2 Horizon"
description: "IFM's fully open K2 Horizon family, Apache 2.0, from a 0.9B model that runs at over 200 tokens a second to a 375B flagship."
resource: https://huggingface.co/IFM/K2-Horizon-0.9B
name: K2 Horizon
homepage: https://huggingface.co/IFM
repo: https://huggingface.co/IFM/K2-Horizon-7B
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 8GB is enough for 0.9B (4.7 GB in use in a measured run); 16GB for 3.7B or 7B and 48GB+ for 32B or MoVA 36B-A4B at Q4 (both estimated)
difficulty: 2
interface: Model weights (GGUF, MLX), run in LM Studio or MLX; not in the Ollama library
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, fully-open, ifm, mbzuai, small-memory, reasoning, long-context]
capabilities: [tool-use, reasoning]
---

# K2 Horizon

> **What it is.** A family of fully open language models from IFM, the Institute of Foundation Models launched by MBZUAI. "Fully open" means the weights, the training data and the training code are all public. The models read and write text.

**The family.** Six sizes: 0.9B (1.1B stored), 3.7B (5.1B stored), 7B (9.0B stored), 32B (34.8B stored), MoVA 36B-A4B (37.4B stored, about 4B active) and 375B-A23B (379.2B stored, 23B active). IFM counts the name size without the embedding and output layers, so the stored numbers are larger. IFM ships its own quantized builds: GGUF for the 0.9B, 3.7B, 7B, 32B and MoVA; FP8 for the 7B, 32B, MoVA and 375B; and NVFP4 for the 32B and 375B. Community builds include mlx-community MLX 4 and 8-bit and bf16 for the 0.9B, 3.7B, 7B and MoVA, and bartowski GGUF for all six sizes. IFM also publishes Uno and Uno-Plus speculative-decoding adapters; these are drafters, not new models (per https://huggingface.co/api/models?author=IFM&search=K2-Horizon, https://huggingface.co/api/models?author=mlx-community&search=K2-Horizon and https://huggingface.co/api/models?author=bartowski&search=K2-Horizon, checked 2026-12-24).

**Capabilities.** Tool use · Reasoning. There is no LM Studio model page for it (checked 2026-12-24). These tags are from IFM's card, which serves the model with a `k2_horizon` reasoning parser and tool-call parser and tags it `reasoning` (per https://huggingface.co/IFM/K2-Horizon-0.9B, checked 2026-12-24). No vision: the models are text only.

> **Why it exists.** IFM wants a model family that others can study end to end: every training stage, the data and the code are public. The small sizes also make a fast reasoning model that runs almost anywhere.

---

## What it does for a business

**Use it for.** The 0.9B suits very light, very fast jobs on your own computer: sorting and tagging text, short summaries, routing a request to the right tool, and simple maths or code questions. The 7B suits general drafting on a 16 GB laptop. Nothing leaves your computer, so private text stays private. Because the data and code are public, it also suits anyone who must show what a model was trained on.

**What it saves.** Time and memory. The 0.9B answered at 224.73 tokens a second in 4.7 GB on an Apple M4 Pro with 48 GB, measured by Onticpost, the fastest model measured on that computer.

**Your files.** The weights run on your computer. Prompts stay local unless the tool you run it in sends them out.

---

## The sizes

From IFM's model cards and the Hugging Face API (per https://huggingface.co/IFM/K2-Horizon-0.9B, https://huggingface.co/IFM/K2-Horizon-7B and https://huggingface.co/api/models?author=IFM&search=K2-Horizon, checked 2026-12-24):

| Model | Parameters (without embeddings / stored) | Context | Input |
|---|---|---|---|
| 0.9B (dense) | 0.9B / 1.1B | 128K (131,072 with YaRN) | Text |
| 3.7B (dense) | 3.8B / 5.1B | 512K | Text |
| 7B (dense) | 6.9B / 9.0B | 512K | Text |
| 32B (dense) | 32.2B / 34.8B | 512K | Text |
| MoVA 36B-A4B (MoE) | 36.2B / 37.4B, about 4B active | not checked | Text |
| 375B-A23B (MoE) | 376.1B / 379.2B, 23B active | 512K | Text |

All base repos are `apache-2.0`, not gated, and were created on Hugging Face on 2026-09-01. The Uno-Plus adapter repos carry no licence tag.

---

## Stop here if…

- You want it in Ollama. K2 Horizon is not in the Ollama library (https://ollama.com/library/k2-horizon returned 404, checked 2026-12-24).
- You need image input. All sizes are text only.
- You want careful, long answers from the 0.9B. It is a tiny model. Use the 7B or a bigger family for real work.

---

## Try it in 60 seconds

In LM Studio, search for `K2-Horizon-0.9B` and pick IFM's own GGUF (`IFM/K2-Horizon-0.9B-GGUF`) or bartowski's, or from the terminal:

```bash
lms get k2-horizon-0.9b      # searches, then asks which file
lms ls                       # shows the model key
lms load k2-horizon-0.9b --context-length 65536 --gpu max
lms chat k2-horizon-0.9b
```

`lms get` searches by name when there is no exact match (per https://lmstudio.ai/docs/cli/local-models/get, checked 2026-12-24). The key above is the one from the measured run; check what `lms ls` shows. Update LM Studio's llama.cpp engine first: see Gotchas.

IFM's card recommends `reasoning_effort="high"`, temperature 0.6, top-p 0.95 and at least 32,768 output tokens.

---

## Where to get it

- **IFM's own weights:** `IFM/K2-Horizon-0.9B`, `-3.7B`, `-7B`, `-32B`, `-MoVA-36B-A4B`, `-375B-A23B`
- **IFM's GGUF:** `IFM/K2-Horizon-0.9B-GGUF`, `-3.7B-GGUF`, `-7B-GGUF`, `-32B-GGUF`, `-MoVA-36B-A4B-GGUF`
- **MLX:** `mlx-community/K2-Horizon-0.9B-4bit`, `mlx-community/K2-Horizon-7B-4bit`, `mlx-community/K2-Horizon-MoVA-36B-A4B-4bit`
- **GGUF:** `bartowski/K2-Horizon-0.9B-GGUF` and the same for every size
- **Training code, evaluation code and data:** https://github.com/ifm-ai/xllm, https://github.com/ifm-ai/Eval360, https://github.com/ifm-ai/DATA_NAVIGATOR

Repo names per the Hugging Face API searches above, checked 2026-12-24.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers.

| Model | Build | Tokens a second | Memory, GB | Source |
|---|---|---|---|---|
| K2 Horizon 0.9B | Q4_K_M | 224.73 | 4.7 | https://onticpost.com/index/k2-horizon-0-9b-m4-pro-48gb/ |

It ran on LM Studio's llama.cpp Metal engine 2.47.0 with a 65,536-token context. The file is 0.67 GB. Ten of the 15 runs finished inside 600 tokens. In four the whole allowance went on thinking, and in one the limit cut the answer off. The first token came after 0.03 seconds on a short prompt and after 1.9 seconds on a 3,660-token prompt. The larger sizes have not been measured.

---

## Line of Ten verdict

The 0.9B is the fastest model tested on the same computer, by a wide margin: 224.73 tokens a second, about three times the next fastest. It used 4.7 GB, so it runs on almost any computer. Two thirds of its answers finished inside 600 tokens.

It is a 0.9B model, so keep its jobs small: classify, route, tag, extract and answer short questions. It is not a writing or coding assistant. For that, try the 7B on 16 GB, or another family on 32 GB or more.

The family's other strength is openness: the data, recipe and code are public. That matters if you need to explain where a model came from.

---

## Pairs with

- [[LM Studio]] - runs the GGUF builds
- [[MLX]] - mlx-community builds for Apple Silicon
- [[smolagents]] - a small agent framework that can call a fast local model
- [[Open WebUI]] or [[Jan]] - a chat window on top of a local server

---

## Closest alternatives

- **[[Nemotron]]** - Bolt E4B, a bigger small model at 52.09 tokens a second in 7.5 GB.
- **[[Gemma 4]]** - E2B or E4B, small models with image and audio input.
- **[[MiMo]]** - a 9B model with image input for 16 GB.

---

## Gotchas

- **Runtime support came late.** When K2 Horizon came out, IFM's own 0.9B GGUF failed to load in LM Studio and Ollama with `unknown model architecture: 'k2-horizon'` (per https://onticpost.com/ifm-k2-horizon-open-weights/, checked 2026-12-24). A later run in LM Studio worked. Update your runtime, and if one GGUF fails, try another repo.
- **Not on Ollama.** There is no official Ollama model. You can import a GGUF with a Modelfile, but only if your Ollama build knows the architecture.
- **Name size is not stored size.** IFM's names leave out the embedding and output layers. The 7B is 9.0B stored.
- **Long thinking on small models.** IFM gave the 3.7B and 7B an extra training stage against "doom loops", where a small model repeats itself until it hits the limit. Keep an output limit set.

---

## Resources

- **Model card (0.9B):** https://huggingface.co/IFM/K2-Horizon-0.9B
- **Model card (7B):** https://huggingface.co/IFM/K2-Horizon-7B
- **GGUF (0.9B, IFM):** https://huggingface.co/IFM/K2-Horizon-0.9B-GGUF
- **Training code:** https://github.com/ifm-ai/xllm
- **Measured speed:** https://onticpost.com/index/k2-horizon-0-9b-m4-pro-48gb/
- **Release write-up:** https://onticpost.com/ifm-k2-horizon-open-weights/
- **Maker:** https://huggingface.co/IFM
