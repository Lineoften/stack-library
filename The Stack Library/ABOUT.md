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

Three things changed in the last two years that made local AI good enough for real work:

1. **Models got small enough to matter.** Gemma 4, Qwen and gpt-oss run on an ordinary computer and do real work: writing, coding, reading images, using tools. Not long ago, useful meant 70B parameters and a server rack.
2. **Ordinary computers caught up.** A computer with 32 GB of shared memory, or a PC with a mid-range graphics card, now runs models that once needed a dedicated server. Quantized builds make them smaller, and LM Studio and Ollama make them easy to run.
3. **The tooling matured.** ComfyUI for images, WhisperX for transcription, Kokoro for voice, Pi for code - the open source stack has filled in. Most categories in the Stack Library have at least one tool we have tested and recommend; the others say so plainly.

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
| Coverage | Exhaustive | Variable | Curated (a few picks per category) |
| Opinion | None | Sometimes | Always |
| Install instructions | None | Rarely | macOS, Windows and Linux, wherever the tool runs |


---

## What "open source" means here

We're strict. "Open source" means the project has a real OSS license (MIT, Apache 2.0, GPL, CC, etc.) and the code is publicly inspectable.

Some good tools (LM Studio, Cursor) are free, or free to start, but not open source. They appear in overview tables for completeness, but they don't get the "Line of Ten pick" status. LM Studio is the one exception: it is our pick for a local model server, so it has a card and is a Line of Ten pick, marked as free but closed. The Stack Library is biased toward genuine openness.

---

## What "local" means here

Runs on hardware you control, without sending your data to an AI company. Some tools have optional cloud features - that's fine, as long as the core works without them.

- **Your own computer** (laptop, desktop, or a server you own) is local, and the most private.
- **A server you rent and run yourself** (a VPS or a rented GPU) counts as self-hosted. It runs the same open tools and nothing goes to a model vendor, but the hosting company owns the machine, you pay every month, and it needs the internet.
- **Using a company's AI through its app or API** does not count.

---

## Maintained by

The Stack Library is maintained by **Line of Ten**.

- Website: https://lineoften.com
