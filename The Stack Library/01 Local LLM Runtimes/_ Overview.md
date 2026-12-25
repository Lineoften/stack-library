---
id: ATL011
type: Category Overview
title: "Local LLM Runtimes - Overview"
description: "The foundation of every local AI workflow."
category: Local LLM Runtimes
tier: Core
last-reviewed: 2026-11-10
tags: [overview, llm, foundation]
---

# 01 Local LLM Runtimes - overview

The foundation of every local AI workflow. This is where you start.

---

## The problem this category solves

You want to run a large language model on your own computer - for privacy, cost, offline use, or just curiosity. A "runtime" is the software that downloads the model, loads it into memory, and lets other software talk to it.

Without one of these, nothing else in the Stack Library works.

---

## The field in 2026

**Ollama has won the entry-point race.** It's the `brew install` of local LLMs - one command, working in five minutes, OpenAI-compatible API. For the 80% of users who just want a model running, Ollama is the answer.

**llama.cpp is the engine.** Most other runtimes (Ollama, LM Studio, many wrappers) are built on top of it. You rarely run llama.cpp directly, but knowing it exists explains why so many tools work the same way.

**MLX is rising fast on Apple Silicon.** Apple's framework is optimized for unified memory and is often 30-50% faster than Ollama for the same model on Mac. Our advice: [[LM Studio]] for one local server with a GUI, MLX when speed matters, and Ollama as the fully open-source choice.

**vLLM owns production on NVIDIA.** Designed for serving many concurrent requests. Not a Mac story. If you're running a chatbot for 100 users on a server with an H100, this is your tool.

**[[LM Studio]] is our pick for one local server, though not open source.** The app is free, including for work, and runs llama.cpp and MLX models behind an OpenAI-compatible server on `localhost:1234`. Its `lms` CLI and SDKs are MIT; the app itself is closed.

The category is mature. New runtimes will appear but the winner picture is clear.

---

## Start here

- **New to local LLMs?** Use [[Ollama]] (10 minutes to a working model)
- **On Apple Silicon, want max speed?** Use [[MLX]]
- **Want one local server for all your agents and scripts, with a GUI?** Use [[LM Studio]] (free, not open source)
- **Want an open source GUI before any commands?** Use [[02 LLM Chat UIs/Jan|Jan]] (it bundles a runtime)
- **Want a model bigger than your computer's memory?** Use [[Strata]] (slower, and best on a quiet computer)
- **Want the bare engine, a benchmark or every setting?** Use [[llama.cpp]]
- **Have NVIDIA, want production-grade serving?** Use vLLM (homepage below)

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Ollama]] | 1 | Mac / Win / Linux | MIT | **Yes - in-production** | The open-source default. Start here. |
| [[MLX]] | 2 | Mac (Apple Silicon); Linux CUDA/CPU builds since mid-2026 | MIT | **Yes - in-production** | Faster than Ollama on Apple Silicon. |
| [[llama.cpp]] | 3 | Mac / Win / Linux | MIT | **Yes - tested** | The engine under everything. Run it directly for a bare server or a benchmark. |
| **vLLM** | 4 | Linux / Win (NVIDIA) | Apache 2.0 | No (server, not desktop) | Production-grade serving. [Homepage](https://github.com/vllm-project/vllm) |
| **LocalAI** | 3 | All | MIT | No | OpenAI-API-compatible wrapper. [Homepage](https://localai.io) |
| [[LM Studio]] | 1 | Mac (Apple Silicon) / Win / Linux | Proprietary (free); lms CLI MIT | **Yes - in-production** | One local model server with a GUI. Free, not open source. |
| [[Strata]] | 2 | Mac (Apple Silicon) / Win / Linux | MIT | **Yes - tested** | Runs models bigger than your memory by streaming experts from the SSD. Load it on a quiet computer. |

---

## Field watch - emerging

- **mistral.rs** - Rust-based, claims faster inference. Worth tracking.
- **MLC LLM** - runs LLMs on more platforms (browser, mobile). Interesting if you need to deploy to weird targets.
- **Cortex** - Jan's former runtime. Dropped from the watch list: the repo (janhq/cortex.cpp) is archived, last push 2025-07-04, and cortex.so now redirects to jan.ai. Jan now ships a llama.cpp engine.

## Scale watch - clustering past one machine

- [[exo]] - on-radar. Open-source (Apache 2.0) software from EXO Labs that pools several Apple Silicon Macs into one inference machine, so a cluster runs models no single Mac could hold. exo 1.0 added RDMA over Thunderbolt 5 (macOS 26.2), cutting inter-device latency by about 99% and making multi-Mac inference genuinely fast. Demonstrated running DeepSeek 671B across a stack of Mac minis. The catch: the payoff needs more than one Thunderbolt 5 Mac, so a single computer gains nothing from it. Built on [[MLX]]; speaks the [[Ollama]] API.

## New paradigm watch - diffusion language models

- [[DiffusionGemma]] - Google's diffusion-based text generation model (Apache 2.0, June 2026). Generates blocks of text in parallel rather than one token at a time. NVIDIA-fast (1000+ tok/s on H100), but speed claims do NOT transfer to Apple Silicon, and Google says quality is below standard Gemma 4. On-radar: novel architecture, real fill-in-the-middle capability, but probably not an everyday model. On Apple Silicon it runs via [[MLX]].

---

## Last reviewed

2026-11-10 (facts and links re-checked against primary sources). Re-review by 2027-05-10.
