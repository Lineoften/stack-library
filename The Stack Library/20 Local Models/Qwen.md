---
id: ATL102
type: Model
title: "Qwen"
description: "Alibaba's Qwen team's open-weight models: fast mixture-of-experts 35B-A3B models and dense 27B models that fit a computer with 32 to 48 GB of memory."
resource: https://huggingface.co/Qwen
name: Qwen
homepage: https://huggingface.co/Qwen
repo: https://huggingface.co/Qwen/Qwen4-35B-A3B
license: Apache 2.0 (the models on this card; some other Qwen models use Qwen licences)
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 32GB+ for the 27B and Qwen 3.6 35B-A3B; 48GB for Qwen 4 35B-A3B
difficulty: 1
interface: Model weights (GGUF, MLX), run in LM Studio, Ollama or MLX
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, alibaba, moe, vision, long-context]
capabilities: [vision, tool-use, reasoning]
---

# Qwen

> **What it is.** A family of open-weight models from Alibaba's Qwen team. The ones on this card read text and images and write text.

**The family.** This card covers four models in three generations: Qwen 4 35B-A3B (35B total, 3B active), Qwen 3.8 27B (dense), Qwen 3.6 35B-A3B (35B total, 3B active) and Qwen 3.6 27B (dense). The wider Qwen 3.8 line also has Qwen3.8-Flash-Next and a 2.4T-A95B model. Quantized builds: Qwen's own FP8 repo for each of the four; lmstudio-community GGUF and MLX builds (4, 6 and 8-bit, plus 5-bit for the 27B models) for each; and Ollama Q4_K_M and NVFP4 tags for each, with Q8_0 and MXFP8 tags for the Qwen 3.8 and 3.6 models (per https://huggingface.co/api/models?author=Qwen, https://huggingface.co/api/models?author=lmstudio-community and https://ollama.com/library/qwen4/tags, /qwen3.8/tags and /qwen3.6/tags, checked 2026-12-24).

**Capabilities.** Vision · Tool use · Reasoning, for all four (per https://lmstudio.ai/models/qwen/qwen4-35b-a3b, /qwen/qwen3.8-27b, /qwen/qwen3.6-35b-a3b and /qwen/qwen3.6-27b, checked 2026-12-24).

> **Why it exists.** Qwen ships many sizes, fast, under open licences. The 35B-A3B models use only about 3B parameters per token, so they answer quickly on your own computer. The 27B models are dense and slower, but use every parameter on every token.

---

## What it does for a business

**Use it for.** Coding help and code review, the brain behind a local coding agent, reading long documents (Qwen 4 takes up to a million tokens), and reading screenshots and charts. Everything runs on your own computer, so nothing leaves it.

**What it saves.** No per-message fees. Qwen 3.6 35B-A3B answered at 62.5 tokens a second on an Apple M4 Pro with 48 GB.

**Your files.** The weights run locally. Prompts stay on your computer unless your tool sends them out.

---

## The models on this card

| Model | Parameters | Context (native) | HF created | Licence (HF tag) |
|---|---|---|---|---|
| Qwen 4 35B-A3B | 35B with 3B activated, plus a 20B n-gram embedding and a 2B MTP module | 1,048,576 | 2026-12-03 | apache-2.0 |
| Qwen 3.8 27B | 27B, dense | 262,144 (extensible to 1,000,000) | 2026-08-05 | apache-2.0 |
| Qwen 3.6 35B-A3B | 35B in total, 3B activated | 262,144 (extensible to 1,010,000) | 2026-04-15 | apache-2.0 |
| Qwen 3.6 27B | 27B, dense | 262,144 (extensible to 1,010,000) | 2026-04-21 | apache-2.0 |

Sources: the model cards at https://huggingface.co/Qwen/Qwen4-35B-A3B, https://huggingface.co/Qwen/Qwen3.8-27B, https://huggingface.co/Qwen/Qwen3.6-35B-A3B and https://huggingface.co/Qwen/Qwen3.6-27B, and the Hugging Face API for each repo (`https://huggingface.co/api/models/Qwen/<name>`), checked 2026-12-24. None is gated.

**Licences are per model.** The four above are tagged `apache-2.0`. Not every Qwen model is: Qwen3.8-Flash-Next is tagged `other`, with the licence name `qwen-community-1.0` (per https://huggingface.co/api/models/Qwen/Qwen3.8-Flash-Next, checked 2026-12-24). Check the tag on the exact repo before you ship anything.

---

## Stop here if…

- You have 16 GB of memory. Ollama lists the 27B Q4_K_M files at 17 to 18 GB. Try [[Bonsai]] 27B instead.
- You need the fastest dense model. Qwen 3.8 27B ran at 10.09 tokens a second on an Apple M4 Pro with 48 GB.
- You want Qwen 4 with 32 GB of memory. Its Q4_K_M build used 35.8 GB at 65,536 context.

---

## Try it in 60 seconds

```bash
# Ollama: Qwen 3.6 35B-A3B (24 GB at Q4_K_M; the default tag is 23 GB)
ollama run qwen3.6:35b-a3b

# Qwen 3.8 27B, dense (18 GB)
ollama run qwen3.8:27b

# Qwen 4 35B-A3B (37 GB; needs 48 GB of memory)
ollama run qwen4:35b-a3b
```

Tags and sizes per https://ollama.com/library/qwen3.6/tags, https://ollama.com/library/qwen3.8/tags and https://ollama.com/library/qwen4/tags, checked 2026-12-24. Qwen 3.6 27B is `qwen3.6:27b` (18 GB).

In LM Studio, search for the model, or from the terminal:

```bash
lms get qwen/qwen3.6-35b-a3b
lms load qwen/qwen3.6-35b-a3b --context-length 65536 --gpu max
lms chat qwen/qwen3.6-35b-a3b
```

LM Studio's model pages are `qwen/qwen4-35b-a3b`, `qwen/qwen3.8-27b`, `qwen/qwen3.6-35b-a3b` and `qwen/qwen3.6-27b`. They list minimum system memory as 22 GB, 16 GB, 20 GB and 16 GB (per https://lmstudio.ai/models/qwen/qwen4-35b-a3b and the matching pages, checked 2026-12-24). Qwen 4 used far more than 22 GB in a measured run; see below.

---

## Where to get it

- **Qwen's own weights:** `Qwen/Qwen4-35B-A3B` (also an FP8 repo), `Qwen/Qwen3.8-27B`, `Qwen/Qwen3.6-35B-A3B`, `Qwen/Qwen3.6-27B`
- **GGUF for LM Studio:** `lmstudio-community/Qwen4-35B-A3B-GGUF` (Q4_K_M, Q6_K, Q8_0, plus an mmproj file for images)
- **MLX:** `mlx-community/Qwen4-35B-A3B-4bit`, `mlx-community/Qwen3.8-27B-4bit`; LM Studio also has `lmstudio-community/Qwen4-35B-A3B-MLX-4bit`
- **Ollama:** `qwen4`, `qwen3.8`, `qwen3.6`, each with `-mlx` tags as well

Repo names per the Hugging Face API, checked 2026-12-24.

---

## How fast it runs

Measured by Onticpost on an Apple M4 Pro with 48 GB in LM Studio: five tasks, three times each, 600-token answers, Q4_K_M.

| Model | Tokens a second | Memory, GB | Source |
|---|---|---|---|
| Qwen 3.6 35B-A3B | 62.5 | 24.3 | https://onticpost.com/index/qwen-3-6-35b-a3b-m4-pro-48gb/ |
| Qwen 4 35B-A3B | 52.98 | 35.8 | https://onticpost.com/index/qwen-4-35b-a3b-m4-pro-48gb/ |
| Qwen 3.8 27B | 10.09 | 23.3 | https://onticpost.com/index/qwen-3-8-27b-m4-pro-48gb/ |

Qwen 4 ran from the lmstudio-community Q4_K_M file (36.08 GB) on LM Studio's llama.cpp engine 2.86.0 at 65,536 context. 9 of its 15 runs finished inside 600 tokens. Qwen 3.8 27B finished 6 of 15; Qwen 3.6 35B-A3B finished none, as the thinking used the whole allowance.

Qwen 3.6 27B has no published speed entry. In a separate ARC-AGI-3 puzzle test on the same computer (Q4_K_M, LM Studio, 65,536 context), it ran at 11.1 tokens a second but answered 0 of 6 puzzle runs inside a 16,384-token cap. That number is from a different test, so it is not in the table.

---

## Line of Ten verdict

A strong family for coding and agents on your own computer. Four Qwen models were measured on one computer, an Apple M4 Pro with 48 GB.

The 35B-A3B models are the reason to look. Qwen 3.6 35B-A3B gave 62.5 tokens a second in 24.3 GB, about six times the speed of the dense 27B. Qwen 4 35B-A3B is newer and brings a 1M-token context, but it filled 35.8 GB of a 48 GB computer in testing.

The dense 27B models think for a long time. Qwen 3.6 27B never finished an ARC-AGI-3 move inside the cap. Give them big token budgets, or pick a 35B-A3B. For a 32 GB computer, Qwen 3.6 35B-A3B is the practical choice; keep Qwen 4 for 48 GB or more.

---

## Pairs with

- [[Ollama]] - `ollama run qwen3.6:35b-a3b`
- [[MLX]] - mlx-community 4-bit builds
- [[opencode]], [[Pi]] or [[Hermes Agent]] - point them at the local model's endpoint
- [[Open WebUI]] or [[Jan]] - a chat window on top

---

## Closest alternatives

- **[[Gemma 4]]** - Google's open family, strong at writing. Gemma 4 26B-A4B QAT was faster still on the same computer (70.80 tokens a second).
- **[[Bonsai]]** - Qwen 3.6 27B rebuilt at 1-bit, for computers with little memory.

---

## Gotchas

- **Check the licence per repo.** Most Qwen models here are Apache 2.0; some Qwen models carry custom licences.
- **Qwen 4 is bigger than its name.** The 20B n-gram embedding and 2B MTP module sit on top of the 35B, so the files are large: 37 GB on Ollama at Q4_K_M.
- **Thinking eats the budget.** Short `max_tokens` limits often return empty answers. Qwen's Qwen 3.6 card advises keeping at least 128K tokens of context to preserve thinking (per https://huggingface.co/Qwen/Qwen3.6-27B, checked 2026-12-24).
- **Minimum memory on model pages is a floor.** LM Studio's 22 GB for Qwen 4 is well under the 35.8 GB measured at 65,536 context.

---

## Resources

- **Qwen on Hugging Face:** https://huggingface.co/Qwen
- **Qwen 4 35B-A3B card:** https://huggingface.co/Qwen/Qwen4-35B-A3B
- **Qwen 3.8 27B card:** https://huggingface.co/Qwen/Qwen3.8-27B
- **Qwen 3.6 35B-A3B card:** https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- **Qwen 3.6 27B card:** https://huggingface.co/Qwen/Qwen3.6-27B
- **Ollama:** https://ollama.com/library/qwen4, https://ollama.com/library/qwen3.8, https://ollama.com/library/qwen3.6
- **LM Studio:** https://lmstudio.ai/models/qwen/qwen4-35b-a3b
