---
id: ATL100
type: Category Overview
title: "Local Models - Overview"
description: "The open-weight models that the runtimes run, and how to pick one for your computer."
category: Local Models
tier: Core
last-reviewed: 2026-12-24
tags: [overview, llm, models, open-weights]
---

# 20 Local Models - overview

The models themselves. A runtime is the player; a model is the record.

---

## The problem this category solves

The runtimes in [[01 Local LLM Runtimes/_ Overview|01 Local LLM Runtimes]] ([[Ollama]], [[MLX]], and LM Studio) download and run models. They do not decide which model you should run. That choice decides how fast answers come, how much memory is used, and what the licence lets you do.

This category covers the open model families Line of Ten has tested on its own computers, plus one it is watching.

---

## The field in 2026

**Eleven families on these cards.** Ten are tested; [[Muse Glimmer]] is on the radar and not tested yet.

- **[[Gemma 4]] (Google):** five sizes (E2B, E4B, 12B, 26B-A4B, 31B), each with Google's own QAT Q4_0 GGUF build. Strong at writing.
- **[[Qwen]] (Alibaba):** the cards cover Qwen 4 35B-A3B, Qwen 3.8 27B, Qwen 3.6 35B-A3B and Qwen 3.6 27B, each with an official FP8 build and community GGUF and MLX builds. Strong at coding and agents.
- **[[Bonsai]] (PrismML):** 1-bit builds in 1.7B, 4B, 8B and 27B, plus ternary builds. A 27B-class model for little memory.
- **[[GLM-4.7-Flash]] (Z.ai):** one 30B-A3B size, MIT. A fast coding model, text only.
- **[[Nemotron]] (NVIDIA):** Nemotron 3.5 Bolt E2B and E4B, Lightning 30B-A3B, Bolt 74B-A9B and Super-VL 120B-A12B, under NVIDIA's OpenMDW-1.1 licence. Bolt E4B is a quick small assistant for 16 GB.
- **[[Inkling]] (Thinking Machines Lab):** Inkling 2 Mini, 26.4B with looped layers, the one size for a normal computer. Vision and a 1M-token context.
- **[[Flint]] (Recursive):** one 40B-A2.5B size in two versions, built for coding agents. Text only.
- **[[MiMo]] (Xiaomi):** a 9B distilled into Qwen 3.5 9B, with image input, MIT. The big MiMo models are server-sized.
- **[[K2 Horizon]] (IFM):** six fully open sizes from 0.9B to 375B-A23B, Apache 2.0, with data and code public.
- **[[gpt-oss]] (OpenAI):** 20B and 120B, Apache 2.0, with OpenAI's own 4-bit weights. Text only.
- **[[Muse Glimmer]] (Meta):** Muse Glimmer 1.5, a 30B dense model with image and video input, Apache 2.0. Not tested by Line of Ten yet.

**Capabilities.** Each card shows the tags LM Studio gives its model: Vision, Tool use, Reasoning. All eleven are tagged Tool use and Reasoning. Gemma 4, Qwen, Bonsai, Inkling, MiMo and Muse Glimmer also take images. GLM-4.7-Flash, Nemotron Bolt E4B, Flint, K2 Horizon and gpt-oss are text only. MiMo and K2 Horizon have no LM Studio page, so their tags come from the maker's card (checked 2026-12-24). Each card links its sources.

**One model file, many runtimes.** The same model usually comes as a GGUF file (for llama.cpp, LM Studio and Ollama) and as an MLX build (for Apple Silicon). Pick the runtime first, then pull the model in that runtime's format.

**Licences differ per model, not per family.** Check each model page. The cards here say what Hugging Face shows for each one.

---

## Four words you will see

- **Q4_K_M, Q4_0, Q8_0.** Quantization levels. "Q4" stores each weight in about 4 bits instead of 16, so the file is about a quarter of the size. Smaller and faster, slightly less accurate. See [[00 Glossary]].
- **QAT (quantization-aware training).** The maker trains the model knowing it will be squeezed to 4 bits, so the 4-bit file loses less quality than a plain 4-bit conversion. Google ships its own QAT Q4_0 files for Gemma 4 (per https://huggingface.co/api/models?author=google&search=gemma-4, checked 2026-12-24).
- **1-bit.** Each weight is stored as one sign, -1 or +1, with a shared scale per group of 128 weights. PrismML gives the true size as 1.125 bits per weight, and the Bonsai 27B file as about 3.9 GB against about 54 GB at FP16 (per https://huggingface.co/prism-ml/Bonsai-27B-gguf, checked 2026-12-24).
- **MoE and "A3B" or "A4B".** A mixture-of-experts model holds many small expert blocks and uses only a few for each token. The "A" number is the active parameters. Qwen 4 35B-A3B holds 35B and uses about 3B per token. Gemma 4 26B-A4B holds 25.2B and uses 3.8B (per https://huggingface.co/google/gemma-4-31B-it, checked 2026-12-24). Fewer active parameters means faster answers. The whole model still has to fit in memory.

---

## Start here: pick by memory

- **48 GB of memory.** Any card here. For speed, [[Gemma 4]] 26B-A4B QAT or a [[Qwen]] 35B-A3B. For the best answers from a dense model, Gemma 4 31B QAT or Qwen 3.8 27B. For coding agents, [[Flint]] (71.47 tokens a second, 25.3 GB) or [[GLM-4.7-Flash]] (56.24, 20.8 GB). Qwen 4 35B-A3B fits but is tight: it used 35.8 GB in a measured run.
- **32 GB of memory.** LM Studio lists Gemma 4 31B QAT at 19 GB minimum memory, Gemma 4 26B-A4B QAT at 16 GB, and Qwen 3.6 35B-A3B at 20 GB (per https://lmstudio.ai/models/google/gemma-4-31b-qat, https://lmstudio.ai/models/google/gemma-4-26b-a4b-qat and https://lmstudio.ai/models/qwen/qwen3.6-35b-a3b, checked 2026-12-24). For coding, GLM-4.7-Flash (16 GB minimum; 20.8 GB in a measured run). For images and long documents, [[Inkling]] 2 Mini (18 GB minimum; 19.9 GB measured). LM Studio lists Flint at 24 GB minimum (22 GB for Flint 1.1), and the first Flint used 25.3 GB in a measured run, so it is tight. [[Muse Glimmer]] 1.5 lists 17 GB minimum; not tested by Line of Ten yet (per https://lmstudio.ai/models/zai-org/glm-4.7-flash, https://lmstudio.ai/models/thinkingmachines/inkling-2-mini, https://lmstudio.ai/models/recursivesi/flint-v1.1 and https://lmstudio.ai/models/meta/muse-glimmer-1.5, checked 2026-12-24).
- **16 GB of memory.** The normal 27B to 35B builds are too big. Ollama lists the Qwen 27B Q4_K_M files at 17 to 18 GB (per https://ollama.com/library/qwen3.8/tags, checked 2026-12-24). Use Gemma 4 E4B (QAT file 6.1 GB) or 12B (QAT file 7.2 GB) (per https://ollama.com/library/gemma4/tags, checked 2026-12-24), or [[Bonsai]] 27B, whose 1-bit file is about 3.9 GB. For a fast small assistant, [[Nemotron]] Bolt E4B (7.5 GB in a measured run). For image input, [[MiMo]] 9B (Q4_K_M file 6.6 GB on Ollama). [[gpt-oss]] 20B lists 12 GB minimum on LM Studio. For very light jobs, [[K2 Horizon]] 0.9B used 4.7 GB (per https://ollama.com/library/mimo-v2.6/tags and https://lmstudio.ai/models/openai/gpt-oss-20b, checked 2026-12-24).

Leave room for the context window, your apps and the operating system. A model file that only just fits will swap.

---

## The full field

Speeds are from one computer, an Apple M4 Pro with 48 GB, measured by Onticpost through LM Studio (its llama.cpp engine). Memory is what was read for LM Studio's largest process, in GB. Other computers, runtimes and settings will give other numbers.

| Model | Family | Build | Tokens a second | Memory, GB | Licence (HF tag) |
|---|---|---|---|---|---|
| K2 Horizon 0.9B | [[K2 Horizon]] | Q4_K_M | 224.73 | 4.7 | apache-2.0 |
| Flint (first version) | [[Flint]] | Q4_K_M | 71.47 | 25.3 | apache-2.0 |
| Gemma 4 26B-A4B QAT | [[Gemma 4]] | Q4_0 | 70.80 | 19.4 | apache-2.0 |
| Qwen 3.6 35B-A3B | [[Qwen]] | Q4_K_M | 62.5 | 24.3 | apache-2.0 |
| GLM-4.7-Flash | [[GLM-4.7-Flash]] | Q4_K_M | 56.24 | 20.8 | mit |
| Qwen 4 35B-A3B | [[Qwen]] | Q4_K_M | 52.98 | 35.8 | apache-2.0 |
| Nemotron 3.5 Bolt E4B | [[Nemotron]] | Q4_K_M | 52.09 | 7.5 | other (openmdw-1.1) |
| Bonsai 27B | [[Bonsai]] | Q1_0 (1-bit) | 29.98 | 14.1 | apache-2.0 |
| Inkling 2 Mini | [[Inkling]] | Q4_K_M | 29.79 | 19.9 | apache-2.0 |
| MiMo V2.6 Distill-Qwen-9B | [[MiMo]] | Q8_0 | 24.34 | 12.9 | mit |
| Gemma 4 31B QAT | [[Gemma 4]] | Q4_0 | 11.74 | 22.6 | apache-2.0 |
| Qwen 3.8 27B | [[Qwen]] | Q4_K_M | 10.09 | 23.3 | apache-2.0 |

[[gpt-oss]] and [[Muse Glimmer]] have no published Onticpost measurement.

Most of the MoE models (A2.5B, A3B, A4B) are about four and a half to seven times faster than the dense 27B and 31B models on the same computer. Inkling 2 Mini, whose looped layers do more work per token, is about two and a half to three times faster. Licence tags are from the Hugging Face API for each maker's repo, checked 2026-12-24; see each card.

Full write-ups with method and data: https://onticpost.com/index/ (each model has its own page, linked from its card).

---

## Field watch

- **Ternary Bonsai 2.5 27B** - PrismML's newer build, from Qwen 3.8 27B, Apache 2.0, created on Hugging Face 2026-11-24 (per https://huggingface.co/api/models/prism-ml/Ternary-Bonsai-2.5-27B-GGUF, checked 2026-12-24). In testing, LM Studio would not load its PTQ1 file.
- **[[Muse Glimmer]] 1.5** - Meta's 30B dense model, Apache 2.0, created on Hugging Face 2026-12-10 (per https://huggingface.co/api/models/meta-models/Muse-Glimmer-1.5-30B, checked 2026-12-24). Not tested by Line of Ten yet. Meta's card says native support in upstream engines is still landing.
- **Flint 1.1** - Recursive's update, created on Hugging Face 2026-12-02 (per https://huggingface.co/api/models/RecursiveSI/flint-v1.1, checked 2026-12-24). The speed above is for the first Flint.
- **Qwen 4 family** - only the 35B-A3B is out so far (Qwen/Qwen4-35B-A3B, created 2026-12-03, per https://huggingface.co/api/models/Qwen/Qwen4-35B-A3B, checked 2026-12-24).

---

## Last reviewed

2026-12-24 (facts and links checked against primary sources). Re-review by 2027-06-24.
