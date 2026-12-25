---
id: ATL149
type: Model
title: "Nemotron 3.5 Decision 8B"
description: "NVIDIA's open 8B decision model: choices, yes/no probabilities and scores for questions you supply, one command in Ollama."
resource: https://ollama.com/library/nemotron-3.5-decision
name: Nemotron 3.5 Decision 8B
homepage: https://developer.nvidia.com/nemotron
repo: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
license: OpenMDW-1.1 (base model under the NVIDIA Nemotron Open Model License)
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: Ollama builds are 7.2 GB to 17 GB; NVIDIA's own path needs an NVIDIA GPU with room for about 17 GB
difficulty: 1
interface: Model weights (BF16, NVFP4, GGUF, MLX), run in Ollama, llama.cpp, SGLang, vLLM or Transformers
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, open-weights, nvidia, decision-model, classification, routing, ollama, experimental]
capabilities: []
---

# Nemotron 3.5 Decision 8B

> **What it is.** NVIDIA's open decision model. It reads a passage you supply and returns a choice, a yes/no probability or a rubric score for each question you ask. It writes no text. It reads text only.

**The family.** One size, 8B (8.49B parameters). NVIDIA publishes two builds: BF16 and its own NVFP4 quantized build. Ollama has five tags beside `latest`: `8b`, `8b-nvfp4`, `8b-gguf-nvfp4`, `8b-gguf-bf16` and `8b-mlx-bf16`. ggml-org publishes GGUF files in BF16, NVFP4, Q4_K_M and Q8_0. Many community GGUF and MLX builds exist too (per https://huggingface.co/api/models?search=Nemotron-3.5-Decision, https://ollama.com/library/nemotron-3.5-decision/tags and https://huggingface.co/api/models/ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF, checked 2026-12-24).

**Capabilities.** None of the three LM Studio tags apply. It reads text only, has no tool calling and no reasoning mode (per https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, checked 2026-12-24). It can choose a tool from a list you give it, but your application runs the tool. LM Studio has no page for it.

> **Why it exists.** NVIDIA wants a small model to make the frequent, bounded decisions in an agent workflow, so a larger model handles only the steps that need it. You define the questions per request, so one model replaces many single-purpose classifiers.

---

## What it does for a business

**Use it for.** Triage of tickets, emails and alerts with your own categories. Choosing which model or tool should handle a request. Checking a proposed tool call or a draft reply against your rules before it runs. Deciding when a case should go to a person. Grading a finished task on a pass/fail rubric. Run locally, the ticket text stays on your computer.

**What it saves.** No per-call fees. One pass per question and nothing to parse, so it is cheap to run on every message.

**Your files.** Through Ollama the model runs on your computer. NVIDIA also offers it in its hosted API catalogue; this card covers the local builds.

---

## The sizes

| Build | Where | Size | Context | Input |
|---|---|---|---|---|
| BF16 | NVIDIA, Hugging Face | about 17 GB of weights | 128K per read | Text |
| NVFP4 | NVIDIA, Hugging Face | not stated on the card | 128K per read | Text |
| `nemotron-3.5-decision:8b` (latest) | Ollama | 7.2 GB to 8.9 GB | 128K | Text |
| `8b-gguf-bf16`, `8b-mlx-bf16` | Ollama | 17 GB | 128K | Text |
| Q4_K_M GGUF | ggml-org, Hugging Face | 5.77 GB | not stated | Text |

Per https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, https://ollama.com/library/nemotron-3.5-decision/tags and https://huggingface.co/api/models/ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF, checked 2026-12-24. NVIDIA's limits: up to 256 options per question and 512 questions per request.

---

## Stop here if…

- You need to judge images, audio or video. It reads text only.
- You want NVIDIA's supported path on a Mac. NVIDIA supports Linux on Ampere or newer NVIDIA GPUs only. On a Mac you rely on Ollama's or the community's builds.
- You need calibrated probabilities out of the box. NVIDIA says its confidence is not a calibrated probability of correctness.

---

## Try it in 60 seconds

```bash
# Needs Ollama v0.35.0 or later
ollama pull nemotron-3.5-decision

# Ask a yes/no question about a ticket
ollama run nemotron-3.5-decision "Since 09:12 every checkout on our store returns a 500 error. Customers can't pay." \
  --ask "Is this ticket urgent?"
```

Command per https://ollama.com/library/nemotron-3.5-decision; version and the `--choice` and `--level` options per https://docs.ollama.com/capabilities/decision, both checked 2026-12-24.

From code, the same model answers at `http://localhost:11434/v1/systemone`:

```bash
curl http://localhost:11434/v1/systemone -H "Content-Type: application/json" -d '{
  "model": "nemotron-3.5-decision",
  "state": "Hello World",
  "questions": {"says_hello": {"type": "noul",
    "instructions": "Does the state text contain a greeting?",
    "criteria": {"true": "The state text contains a greeting.", "false": "The state text does not contain a greeting."}}}
}'
```

---

## Where to get it

- **Ollama:** `nemotron-3.5-decision`, tags as above
- **NVIDIA's weights:** `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4`
- **GGUF for llama.cpp:** `ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF` (served at `/v1/systemone`)
- **Not on LM Studio** (checked https://lmstudio.ai/models, 2026-12-24)

---

## Line of Ten verdict

Not tested by Line of Ten yet. It is the easiest open decision model to try: one pull in Ollama, and Ollama's own CLI asks it questions with `--ask`. NVIDIA's card is detailed and says it is ready for commercial use.

What to watch. It is text only. Its confidence is not calibrated, so set thresholds from your own data, not from the raw number. NVIDIA describes two modes: accuracy mode reads each question on its own, and throughput mode reads several questions in one pass, which is faster but can change the answers. Check which one your runtime uses.

---

## Pairs with

- [[Ollama]] - the simplest way to run it
- [[Promptfoo]] - to test your thresholds against known answers
- [[Hermes Agent]] or [[opencode]] - agents whose next step a decision model could route (not tested together)

---

## Closest alternatives

- **[[T-Decision-1]]** - five sizes, Apache 2.0, reads images, but more setup.
- **[[Intern-Decision-4B]]** - reads images, Apache 2.0, NVIDIA GPU code.

---

## Gotchas

- **Two licences in the chain.** The weights are under the OpenMDW License Agreement 1.1. NVIDIA says the base checkpoint, Nemotron-Labs-Diffusion-8B, is under the NVIDIA Nemotron Open Model License. Read both before work use.
- **Licence tags differ by repo.** The ggml-org GGUF repo is tagged `apache-2.0` on Hugging Face. NVIDIA's terms still govern the weights.
- **Built from a diffusion model, but not used as one.** NVIDIA says inference makes one forward pass per read, with no diffusion decoding.
- **Not a guard model.** NVIDIA says its judgements can feed guardrails but do not replace dedicated safety models.

---

## Resources

- **Model card (BF16):** https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- **Model card (NVFP4):** https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- **Ollama:** https://ollama.com/library/nemotron-3.5-decision
- **Ollama decision docs:** https://docs.ollama.com/capabilities/decision
- **GGUF:** https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- **Licence:** https://openmdw.ai/license/1-1/
- **Maker:** https://developer.nvidia.com/nemotron
