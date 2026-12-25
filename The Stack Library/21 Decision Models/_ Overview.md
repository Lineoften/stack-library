---
id: ATL147
type: Category Overview
title: "Decision Models - Overview"
description: "Small models that score a passage or a call against yes/no questions and return probabilities, for routing, triage and checks."
category: Decision Models
tier: Experimental
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [overview, decision-models, classification, routing, experimental]
---

# 21 Decision Models - overview

Models that answer questions about a piece of text with a number, not a paragraph. **Experimental:** the field is new, and the first open models came out in autumn 2026.

---

## The problem this category solves

Many jobs in an AI workflow are small decisions. Is this email a complaint? Which team should get this ticket? Did the agent's reply follow the policy? Should this request go to a bigger model or to a person?

A chat model can answer those, but it writes a sentence you then have to parse, and it costs a full generation each time. A **decision model** does one thing. You give it a passage (the "state") and a list of questions. Each question is a yes/no question, a choice between labels you supply, or a score on levels you supply. The model reads once and returns a probability for each answer. It writes no text.

You then set a threshold: act on its own above 0.9, ask a person below it. That makes decision models good for:

- **Routing:** pick the model, tool, team or next step for a request.
- **Triage:** sort tickets, emails, alerts and documents by type and urgency.
- **Checks:** test a draft reply, a call turn or a proposed tool call against your rules before it goes out.

Run locally, the passage never leaves your computer, which matters when the text is a customer's message or a private document.

---

## The field in 2026

**Cloud services exist.** Hosted decision APIs arrived in 2026. Google's Gemini Decisions API, with its Gemini Decision model, is one example (per https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/, checked 2026-12-24). These cards cover the open models you can run yourself.

**Open models you can run yourself.** Three are on these cards:

- **[[T-Decision-1]]** from T-Tech: five sizes from 0.8B to 27B, Apache 2.0, with the maker's own GGUF files. Russian and English. In T-Tech's own tables the 9B and 27B score above Gemini Decision 1 on all four suites shown, and the 4B on two of the four (per https://huggingface.co/t-tech/T-Decision-1-9B, checked 2026-12-24).
- **[[Nemotron 3.5 Decision 8B]]** from NVIDIA: one 8B model, text only, on Ollama with one command.
- **[[Intern-Decision-4B]]** from the InternLM team: Apache 2.0, reads images as well as text, but the maker's code targets NVIDIA GPUs.

**A shared request format.** All three take the same shape of request: a `state`, then named `questions` of type `choice`, `noul` (yes/no) or `score`. Ollama and the T-Decision-1 adapter serve it at `/v1/systemone` (per https://ollama.com/library/nemotron-3.5-decision and https://huggingface.co/t-tech/T-Decision-1-4B-GGUF, checked 2026-12-24).

**Probabilities are not promises.** NVIDIA's own card says its confidence "is not a calibrated probability of correctness". T-Tech tells you to tune the cutoff on your own validation set. Whatever you pick, test the threshold on a few hundred of your own examples before you trust it.

---

## Start here

- **Want the strongest open decision model for your computer?** Try [[T-Decision-1]] 4B or 9B GGUF (not tested by Line of Ten yet).
- **Want the quickest start?** Use [[Nemotron 3.5 Decision 8B]] through [[Ollama]]: one command, text only (not tested by Line of Ten yet).
- **Need to score images too, and have an NVIDIA GPU?** Look at [[Intern-Decision-4B]] (not tested by Line of Ten yet).
- **Just want to label text and nothing else?** A general model in [[20 Local Models/_ Overview|20 Local Models]] with structured output may be enough.

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[T-Decision-1]] | 3 | Mac / Win / Linux (llama.cpp) | Apache 2.0 | **Yes - on-radar, not tested** | Five sizes, own GGUF files, Russian and English, reads images. |
| [[Nemotron 3.5 Decision 8B]] | 1 | Mac / Win / Linux via Ollama; NVIDIA's own path is Linux and NVIDIA GPUs | OpenMDW-1.1 | No - on-radar | NVIDIA's 8B, text only, one command in Ollama. |
| [[Intern-Decision-4B]] | 3 | Linux / Win with an NVIDIA GPU | Apache 2.0 | No - on-radar | Reads images and text; the maker's code runs on CUDA. |

---

## Field watch - emerging

- **Sage-Decision-1.5** - a newer InternLM family in five sizes (0.8B to 27B), Apache 2.0, posted 15 December 2026 (per https://huggingface.co/internlm/Sage-Decision-1.5-4B, checked 2026-12-24). Not on a card yet.
- **More on Ollama** - Ollama's decision documentation names Nimble, Tev1, Clef and Clef Flash as decision models, and needs Ollama v0.35.0 or later (per https://docs.ollama.com/capabilities/decision, checked 2026-12-24). Licences vary from model to model; read each one before work use.
- **Guard and classifier models** - the older way to do some of these jobs: a model trained for one fixed label set. Still useful when your labels never change.

---

## Last reviewed

2026-12-24 (facts and links checked against primary sources). The field moves fast: re-review by 2027-03-24.
