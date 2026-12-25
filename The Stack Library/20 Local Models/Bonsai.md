---
id: ATL103
type: Model
title: "Bonsai"
description: "PrismML's 1-bit rebuild of Qwen 3.6 27B: a 27B model in about 3.9 GB."
resource: https://huggingface.co/prism-ml/Bonsai-27B-gguf
name: Bonsai 27B (1-bit)
homepage: https://prismml.com
repo: https://huggingface.co/prism-ml/Bonsai-27B-gguf
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 16GB is enough (file about 3.9 GB; LM Studio lists 4GB minimum)
difficulty: 2
interface: Model weights (GGUF Q1_0, MLX 1-bit), run in LM Studio or PrismML's llama.cpp fork
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, 1-bit, qwen-based, small-memory]
capabilities: [vision, tool-use, reasoning]
---

# Bonsai

> **What it is.** Bonsai 27B is Qwen 3.6 27B rebuilt with 1-bit weights by PrismML (Prism ML on Hugging Face). The file is about 3.9 GB, against about 54 GB at full 16-bit precision.

**The family.** 1-bit Bonsai comes in four sizes: 1.7B, 4B, 8B and 27B. The 27B has about 27.3B language weights plus a 0.46B vision tower. The 27B is published as a 1-bit GGUF (Q1_0), a 1-bit MLX build, an AWQ 4-bit build and an unpacked repo. PrismML also publishes ternary (about 2-bit) builds: Ternary Bonsai in 1.7B, 4B, 8B and 27B, Ternary Bonsai 2 in 2B, 4B, 9B and 27B, and Ternary Bonsai 2.5 27B, each as GGUF and MLX 2-bit (per https://huggingface.co/api/models?author=prism-ml and https://huggingface.co/prism-ml/Bonsai-27B-gguf, checked 2026-12-24).

**Capabilities.** Vision · Tool use · Reasoning (per https://lmstudio.ai/models/prism-ml/bonsai-27b, checked 2026-12-24). Vision needs the optional mmproj file.

> **Why it exists.** Most 27B models need a computer with 32 GB. PrismML stores each weight as -1 or +1 with one shared scale per 128 weights, 1.125 bits per weight in all, so a 27B model fits a laptop with little memory (per https://huggingface.co/prism-ml/Bonsai-27B-gguf, checked 2026-12-24).

---

## What it does for a business

**Use it for.** A 27B-class private assistant on a laptop that cannot hold a normal 27B model: drafting, summaries, coding help and reading long documents. It also suits a computer where other apps need the memory. Everything runs on your own computer, so nothing leaves it.

**What it saves.** Memory. In a measured run on an Apple M4 Pro with 48 GB it used 14.1 GB in all, against 23.3 GB for the dense Qwen 3.8 27B at Q4_K_M on the same computer.

**Your files.** The weights run locally. Nothing leaves your computer unless your tool sends it.

---

## The facts

From PrismML's model card and the Hugging Face API (per https://huggingface.co/prism-ml/Bonsai-27B-gguf and https://huggingface.co/api/models/prism-ml/Bonsai-27B-gguf, checked 2026-12-24):

- **Base model:** Qwen/Qwen3.6-27B
- **Format:** GGUF Q1_0_g128, 1.125 bits per weight, about 3.9 GB
- **Context:** 262K tokens
- **Vision:** optional, through a separate mmproj file of about 0.63 GB
- **Licence:** `apache-2.0`, not gated
- **Created on Hugging Face:** 2026-07-04
- **MLX build:** `prism-ml/Bonsai-27B-mlx-1bit`, also Apache 2.0, created 2026-07-04 (per https://huggingface.co/api/models/prism-ml/Bonsai-27B-mlx-1bit, checked 2026-12-24)

PrismML reports its own quality figures on the card. The binary model keeps 89.5% of the full-precision average across its benchmarks; their ternary build keeps 94.6%. Those are the maker's numbers, not Line of Ten's.

---

## Stop here if…

- You have the memory for a normal 4-bit 27B and want the best answers. PrismML's own figures put the 1-bit build below full precision.
- You want it in Ollama. There is no plain `bonsai` model in the Ollama library. `bonsai-2` is PrismML's ternary Bonsai 2 family (2b, 4b, 9b, 27b), not this 1-bit build (per https://ollama.com/library/bonsai-2, checked 2026-12-24).

---

## Try it in 60 seconds

LM Studio is the easy way. Its model page is `prism-ml/bonsai-27b`, with 4 GB minimum system memory (per https://lmstudio.ai/models/prism-ml/bonsai-27b, checked 2026-12-24).

```bash
lms get prism-ml/bonsai-27b
lms load bonsai-27b --gpu max --context-length 4096 --identifier bonsai-test
lms chat bonsai-test
```

The `lms load` line is a quick smoke test with a short context. Give it 1,500 or more output tokens: it thinks first, and under about 1,200 the answer can come back empty.

---

## Full install with llama.cpp

PrismML's card points to its own llama.cpp fork, which "includes the Q1_0_g128 hybrid-attention kernels" (per https://huggingface.co/prism-ml/Bonsai-27B-gguf, checked 2026-12-24). The fork is MIT licensed and forked from ggml-org/llama.cpp (per https://api.github.com/repos/PrismML-Eng/llama.cpp, checked 2026-12-24).

```bash
git clone https://github.com/PrismML-Eng/llama.cpp
cd llama.cpp
cmake -B build && cmake --build build -j      # Metal is the default on macOS
hf download prism-ml/Bonsai-27B-gguf Bonsai-27B-Q1_0.gguf --local-dir .
./build/bin/llama-cli -m Bonsai-27B-Q1_0.gguf \
  -p "Explain quantum computing in simple terms." \
  -n 256 --temp 0.7 --top-p 0.95 --top-k 20 -ngl 99
```

Commands from PrismML's quickstart on the same card. For the MLX build, the card links PrismML's own MLX fork (https://github.com/PrismML-Eng/mlx).

What testing found:

- LM Studio, on its llama.cpp engine 2.25.2 with its stock bundled llama.cpp on Metal, loaded the Q1_0 file with no fork and no patch.
- The fork's Metal build needs full Xcode. Command Line Tools alone are not enough. A CPU-only build (`-DGGML_METAL=OFF`) works without Xcode and is enough for `llama-bench`.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers.

| Model | Build | Tokens a second | Memory, GB | Source |
|---|---|---|---|---|
| Bonsai 27B | Q1_0 | 29.98 | 14.1 | https://onticpost.com/index/bonsai-27b-m4-pro-48gb/ |

That is about three times the speed of the dense Qwen 3.8 27B (10.09) on the same computer. None of the 15 runs finished inside 600 tokens: the thinking used the whole allowance.

---

## Line of Ten verdict

It does what PrismML says: a 27B model in under 4 GB of file, three times faster than a 4-bit dense 27B on the same computer. It is the pick for a 16 GB computer that needs a 27B-class model.

If you have 32 GB or more, a normal 4-bit 27B or Gemma 4 31B QAT is the better choice: PrismML's own figures put the 1-bit build below full precision. Like other thinking models, it needs a big token budget: 1,500 output tokens or more.

---

## Pairs with

- LM Studio - loads the 1-bit file with its stock engine
- [[MLX]] - through PrismML's MLX fork, for the MLX 1-bit build
- [[Open WebUI]] or [[Jan]] - a chat window on top of a local server

---

## Closest alternatives

- **[[Qwen]]** - Qwen 3.6 27B is the model Bonsai is built from, at full size.
- **[[Gemma 4]]** - E4B or 12B QAT for computers with little memory.
- **Ternary Bonsai 2.5 27B** - PrismML's newer build, from Qwen 3.8 27B, Apache 2.0 (per https://huggingface.co/api/models/prism-ml/Ternary-Bonsai-2.5-27B-GGUF, checked 2026-12-24). Its PTQ1 file would not load in LM Studio in testing.

---

## Gotchas

- **Not every runtime reads Q1_0.** PrismML's own instructions use its llama.cpp fork. LM Studio (llama.cpp engine 2.25.2) worked in testing; other tools may not.
- **Thinking eats the budget.** A trivial maths question spent 1,005 of 1,011 output tokens thinking in testing. Set `max_tokens` to 1,500 or more; under about 1,200 the answer can come back empty.
- **Memory is more than the file.** The file is 3.9 GB; LM Studio used 14.1 GB in all during a measured run.
- **Ollama's `bonsai-2` is a different model.** It is ternary (Q2_0 tags), not the 1-bit Bonsai 27B.

---

## Resources

- **Model card (GGUF):** https://huggingface.co/prism-ml/Bonsai-27B-gguf
- **MLX 1-bit build:** https://huggingface.co/prism-ml/Bonsai-27B-mlx-1bit
- **llama.cpp fork:** https://github.com/PrismML-Eng/llama.cpp
- **Demo and whitepaper:** https://github.com/PrismML-Eng/Bonsai-demo
- **LM Studio:** https://lmstudio.ai/models/prism-ml/bonsai-27b
- **Maker:** https://prismml.com
