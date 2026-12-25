---
id: ATL076
type: Project Meta
title: "About"
description: "Why local + open source matters - the Stack Library thesis and who maintains it."
tags: [meta]
---
# About the Stack Library

## The thesis

**The future of AI is local and open source.**

Cloud AI has obvious value. The frontier models still live there. But cloud is also:
- **Rented.** You pay forever, and the price can change.
- **Surveilled.** Your prompts, your data, your work - all sent elsewhere.
- **Unstable.** Models get deprecated. APIs change. Services get shut down.
- **Networked.** No internet, no AI.

Local AI is the opposite:
- **Owned.** Pay once for hardware. Run forever.
- **Private.** Nothing leaves your computer.
- **Stable.** The model you downloaded today will run the same way in 10 years.
- **Offline.** Works on a plane, in a cabin, in a country with bad bandwidth.

For most studios and teams, the right answer is **both** - frontier cloud models for hard problems, local OSS models for the everyday 80%. The Stack Library is about that everyday 80%.

---

## Why now

Three things changed in 2024-2026 that made local AI viable for production work:

1. **Models got small enough to matter.** Llama 3.2 3B, Qwen 2.5, Phi-4 - these run on a laptop and they're actually useful. Two years ago, useful meant 70B parameters and a server rack.
2. **Apple Silicon caught up.** A MacBook with 32GB of unified memory can now run models that previously required a dedicated GPU. MLX makes it fast. Ollama makes it easy.
3. **The tooling matured.** ComfyUI for images, WhisperX for transcription, Kokoro for voice, Pi for code - the open source stack has filled in. Every category in this Stack Library has at least one tool that's production-ready.

The window for local-first AI is open. The Stack Library is our attempt to make that window obvious to anyone who wants to run AI on their own computer.

---

## Who this is for

The Stack Library is for:
- **Studios and teams** who want to integrate AI into real production work without being locked into one vendor
- **Educators and consultants** who teach AI adoption and need a reference that's honest about trade-offs
- **Individual creators** - designers, writers, developers, podcasters - who want privacy, ownership, and offline capability
- **Tech-curious people** who are tired of "here are 50 tools" listicles and want curated picks with install instructions

It is **not** for:
- ML researchers - HuggingFace is your home, not this
- Pure cloud-AI users - the Stack Library doesn't help if you only use APIs
- Anyone looking for theory - we don't cover model architecture, training, or RLHF

---

## What makes the Stack Library different

We curate. We pick. We say "skip this one." That's the value.

| | HuggingFace | Awesome lists | The Stack Library |
|---|---|---|---|
| Coverage | Exhaustive | Variable | Curated (5-6 per category) |
| Opinion | None | Sometimes | Always |
| Install instructions | None | Rarely | Tri-platform, every deep note |


---

## What "open source" means here

We're strict. "Open source" means the project has a real OSS license (MIT, Apache 2.0, GPL, CC, etc.) and the code is publicly inspectable.

Some tools we love (LM Studio, Cursor) are *free* but not open source. They appear in overview tables for completeness, but they don't get the "Line of Ten pick" status. LM Studio is the one exception: it is our pick for a local model server, so it has a card and is a Line of Ten pick, marked as free but closed. The Stack Library is biased toward genuine openness.

---

## What "local" means here

Runs on a personal computer (laptop or desktop) without sending your data to a third party. Some tools have optional cloud features - that's fine, as long as the core works locally.

GPU servers in your basement count as local. Renting an H100 in the cloud does not.

---

## Maintained by

The Stack Library is maintained by **Line of Ten**.

- Website: https://lineoften.com
