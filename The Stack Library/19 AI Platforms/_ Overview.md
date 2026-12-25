---
id: ATL075
type: Category Overview
title: "AI Platforms - Overview"
description: "Cloud platforms that host, route, or aggregate AI models."
category: AI Platforms
tier: Frequent
last-reviewed: 2026-11-10
tags: [overview, platform, gateway, hub, inference, hosting]
---

# 19 AI Platforms - overview

Cloud platforms that **host, route, or aggregate** AI models. Different from the runtimes in [[01 Local LLM Runtimes/_ Overview|01 Local LLM Runtimes]] (which run models on your own computer) and different from the tools in the other categories (which *use* models for a purpose).

A platform here is the layer that sits *between* a model and the tool consuming it.

## The two flavours

**1. Gateway / router**
One unified API in front of many model providers. You authenticate once, you pay once, you get access to hundreds of models from dozens of providers behind a single OpenAI-compatible endpoint. Cheap experimentation, no vendor lock-in. Examples: [[OpenRouter]].

**2. Hub / hosting / registry**
A central place where models are *published*. You can download weights, run them locally, or use the hub's own hosted inference. Often bundled with datasets, spaces (hosted demos), and community tools. Examples: [[Hugging Face]].

## When to use which

| Need | Pick |
|---|---|
| Try ten different models in a week from one API | Gateway ([[OpenRouter]]) |
| Download model weights to run locally | Hub ([[Hugging Face]]) |
| Find a community-built UI demo of a paper | Hub ([[Hugging Face]] Spaces) |
| Switch a production app's model without changing code | Gateway ([[OpenRouter]]) |
| Track "which apps consume which model" as a community signal | Gateway ([[OpenRouter]]) |
| Train, fine-tune, or share a model | Hub ([[Hugging Face]]) |

Many tools touch both - they pull weights from a hub for local runs, and route cloud calls through a gateway when they need a frontier model.

## The full field (current)

| Tool | Flavour | License (platform) | Line of Ten pick? | One-line take |
|---|---|---|---|---|
| [[OpenRouter]] | Gateway / router | Closed | On-radar | One API, hundreds of models, transparent per-token pricing, free credits for community models. Best for tool-switching without per-vendor account sprawl. |
| [[Hugging Face]] | Hub / hosting | Closed | **In production** | The default home for open model weights, datasets, and Spaces demos. Default destination when a Stack Library entry says "download weights from ...". |

## Field watch - to evaluate later

Other platforms worth knowing:

- **Together AI** - low-cost cloud inference for OSS models
- **Replicate** - model-as-API with auto-scaling for image / audio / video work
- **Modal** - serverless GPU runtime
- **Anyscale / Ray** - distributed inference + training
- **Groq Cloud** - blazing-fast LPU inference for select models
- **Cerebras Cloud** - wafer-scale inference
- **Fireworks AI** - low-latency OSS inference
- **Lambda Labs** - GPU rental + cloud inference
- **OctoAI** - acquired; octo.ai now redirects to nvidia.com (checked 2026-11-10), so there is no separate platform left to track
- **Mistral La Plateforme** - first-party platform from Mistral

## OpenRouter and Hugging Face compared

| Axis | OpenRouter | Hugging Face |
|---|---|---|
| Primary action | Call a model via API | Find and download a model |
| Business model | Per-token revenue share with model hosts | Freemium (free hosting + paid compute / enterprise) |
| Who uses it more | App developers building products | Researchers, practitioners running locally |
| Discovery surface | "Apps using X model" leaderboards (real adoption signal) | Model trending, downloads, Spaces likes |
| Inference price transparency | Per-model, per-token, public | Variable by route (local download free; HF Inference paid) |
| Free tier value | Free credits + free community models | Free downloads, free Spaces for low-traffic demos |

## Last reviewed

2026-11-10 (links and facts re-checked).
