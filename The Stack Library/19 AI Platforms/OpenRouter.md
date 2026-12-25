---
id: ATL074
type: Tool
title: "OpenRouter"
description: "A unified API gateway for hundreds of LLMs from dozens of providers."
status: on-radar
tier: explore-later
tags: [platform, gateway, router, api, models, openai-compatible]
discovered: 2026-06-09
last-reviewed: 2026-11-10
---

# OpenRouter

**Status: on-radar. Not yet evaluated by Line of Ten.**

> A unified API gateway for hundreds of LLMs from dozens of providers. One OpenAI-compatible endpoint, one bill, one auth flow. The router decides which underlying provider serves each request based on the model you ask for.

## What it does for a business

**Use it for.** One account for many hosted models, so you can compare them or switch without changing your tools.

**What it saves.** You pay per token, with the price shown for each model. It is useful for trying models you cannot run yourself, but it is not free.

**Your files.** It is a hosted gateway, so everything you send goes to it and on to the model provider. Do not use it for material that must stay private.

---

## Why it's on the radar

1. **Its usage data is public.** OpenRouter's "Apps using" pages show which apps send the most tokens to each model, a real signal of community usage. Coding agents such as Kilo Code, Hermes Agent, OpenClaw, Claude Code and Pi show up there.
2. **It's the natural BYO-key target for many tools** that want to abstract away "which provider do I call." OpenCode, Aider, Cline, Pi, Warp Agent can all be pointed at OpenRouter with one API key and access ~hundreds of models without per-vendor accounts.
3. **Free credits + free community models** make it the cheapest way to experiment broadly without committing to a single vendor.

## What is known

- One OpenAI-compatible API endpoint covers hundreds of models.
- Per-token billing, transparent pricing visible per model on their site.
- Has a free credit allotment + free community models. The public models API listed 469 models, 13 of them `:free` (per https://openrouter.ai/api/v1/models, checked 2026-11-10).
- Tracks "apps using each model" with token-volume leaderboards - public, useful as a community-usage signal.
- Closed-source platform (the gateway itself is proprietary).

## Open questions

- Latency added by the routing layer vs calling providers directly.
- Specific model coverage gaps (do they have ALL Anthropic + OpenAI models? All Google? Local-only models?).
- Reliability: how often does the routing fail over to a backup provider, and is that transparent or silent?
- Privacy: what does OpenRouter log, what does it forward to providers, what gets used for training?
- Pricing fairness: is OpenRouter cheaper, the same, or more expensive than going direct to the provider?

## Line of Ten verdict

Not tested by Line of Ten yet. It is for one key and one bill across many hosted models, which makes it easy to compare models or switch without changing your tools. Before you rely on it, check four things: the per-token cost against going direct to the provider, the latency it adds on a streaming reply, what its privacy policy says is logged and forwarded, and that your tool's bring-your-own-key setup works with it. For material that must stay private, use a local model instead.

## Pairs with

- Any tool with BYO-key support (most coding agents, including [[Pi]], [[opencode]], Warp, Cline)
- Acts as the alternative to direct-from-vendor API keys

## Usage signal

Each model's "Apps using" page is a clean public signal of which coding agents people actually use. Check it now and then to spot newcomers and trend shifts.

## Resources

- Homepage: https://openrouter.ai
- Docs: https://openrouter.ai/docs
- Models catalogue: https://openrouter.ai/models
- Pricing per model: shown inline on each model's detail page
