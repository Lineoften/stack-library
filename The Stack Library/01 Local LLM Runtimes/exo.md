---
id: ATL012
type: Tool
title: "exo"
description: "Open-source software from EXO Labs that joins several Apple Silicon Macs (and Linux nodes) into one local inference machine."
resource: https://exolabs.net
name: exo
homepage: https://exolabs.net
repo: https://github.com/exo-explore/exo
license: Apache-2.0
platforms: [macOS, Linux]
needs-gpu: false
ram: scales with cluster (pools unified memory across devices)
difficulty: 4
interface: CLI + desktop app + OpenAI/Claude/Ollama-compatible API
status: on-radar
first-added: 2026-06-29
last-reviewed: 2026-11-10
tags: [model, runtime, clustering, distributed, apple-silicon, mlx, rdma, thunderbolt, on-radar]
---

# exo

**Status: on-radar.** The credible way to run frontier-size models locally by pooling several Macs. The payoff needs multiple Thunderbolt-5 Macs, so it cannot be meaningfully tested on a single machine.

> Open-source software from EXO Labs that joins several Apple Silicon Macs (and Linux nodes) into one local inference machine. It pools the unified memory of every device and splits a model across them, so a cluster can run models no single machine could hold. Apache 2.0. Built on Apple MLX.

## What it does for a business

**Use it for.** Joining several Macs into one machine to run models too large for any one of them, with the files kept on hardware you own. Not tested by Line of Ten yet.

**What it saves.** It could avoid renting cloud machines for large models. That is unproven, so check the reported benchmarks against the models you need first.

**Your files.** The machines in your own cluster do the work, so files stay on hardware you own.

---

## What it does

A single Mac can only run a model that fits in its memory. exo removes that ceiling by treating a group of Macs as one pool of memory. You connect the machines, and exo handles the rest:

- **Automatic device discovery.** Devices on the network find each other with no manual configuration.
- **Topology-aware auto parallel.** exo reads a live view of the cluster (memory, latency, bandwidth) and decides how to split the model across the available devices.
- **Standard APIs.** It exposes OpenAI Chat Completions, Claude Messages, OpenAI Responses, and Ollama-compatible endpoints, so existing tools point at it without code changes.

It runs on Apple MLX, the Metal and unified-memory framework that makes Apple Silicon viable for inference in the first place.

## Specs

| Field | Value |
|---|---|
| Maker | EXO Labs |
| License | Apache 2.0, open source |
| Built on | Apple MLX |
| Platforms | macOS (app needs Apple Silicon and Sequoia 15.1+; RDMA needs Tahoe 26.2+); Linux (CPU-only, GPU support in development) |
| Cluster transport | Thunderbolt 5 with RDMA (macOS 26.2+), or standard networking |
| APIs | OpenAI Chat Completions, Claude Messages, OpenAI Responses, Ollama |
| Install | macOS app (DMG), Homebrew (`brew install --cask exo`), or `uv run exo` from source |
| Latest release | v1.0.71 (2026-04-23); still the latest tagged release on 2026-11-10, though commits continue (last push 2026-11-06) |
| Stars | ~48.3k (2026-11-10) |

## The 1.0 leap: RDMA over Thunderbolt 5

exo 1.0 (December 2025) shipped day-0 support for RDMA (Remote Direct Memory Access) over Thunderbolt 5. RDMA lets one Mac read another Mac's memory directly, with little work from the second machine's CPU. The repo states this delivers about a 99% reduction in inter-device latency (EXO Labs cites roughly 300 microseconds down to about 3 microseconds). That is the change that turns multi-Mac inference from a novelty into something fast enough to use. RDMA needs macOS 26.2 and a Thunderbolt 5 Mac (M4 Pro, M4 Max, M3 Ultra).

## What it can run (reported benchmarks)

| Model | Cluster | Result |
|---|---|---|
| DeepSeek V3 671B | 8 x M4 Pro 64GB Mac mini (512GB total) | 5.37 tok/s, 2.91s to first token |
| DeepSeek v3.1 671B (8-bit) | 4 x M3 Ultra Mac Studio | ~32.5 tok/s on 4 nodes (3.2x tensor-parallel speedup) |
| Qwen3 235B | 2 -> 4 x M3 Ultra (RDMA) | 26.2 -> 31.9 tok/s |

*Sources: EXO Labs blog and repo benchmarks; AppleInsider (2025-12-20). Mixture-of-Experts models like DeepSeek run faster than their parameter count suggests because only a fraction of parameters activate per token.*

## Line of Ten verdict

Not tested by Line of Ten yet. This is the most credible local-clustering project going, and it sits dead-centre on the Stack Library's local-first thesis: run frontier-size models on hardware you own, no cloud, no per-token cost, no account. The RDMA work is the real story, not the marketing.

Why it stays on-radar: the entire point of exo is more than one machine. The memory pooling and the RDMA speed-up only show up across a cluster of Thunderbolt 5 Macs. On a single Mac there is one node and nothing to pool, so it gains you nothing. Watch it if you own, or plan to buy, a second Thunderbolt 5 Mac.

## How to judge it yourself

- You need at least two Thunderbolt 5 Macs. A pair of M4 Pro machines is the smallest setup that proves anything.
- Pool the two machines, load a model larger than either could hold alone, confirm RDMA is active on macOS 26.2, and measure tokens per second against the same model on one node.
- Compare the cost of the second Mac with renting cloud compute for the same model.

## Pairs with

- [[MLX]] - the Apple Silicon runtime exo is built on.
- [[Ollama]] - exo speaks the Ollama API, so Ollama clients can point at an exo cluster.
- [[Hugging Face]] - EXO Labs publishes cluster-ready models there.

## Resources

- Repo: https://github.com/exo-explore/exo
- Site: https://exolabs.net
- 671B-on-Mac-mini-cluster writeup: https://blog.exolabs.net/day-2/
- License: Apache 2.0
