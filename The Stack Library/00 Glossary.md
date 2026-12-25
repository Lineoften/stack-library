---
id: ATL002
type: Guide
title: "Glossary"
description: "Quick definitions for terms used across the Stack Library."
tags: [index, glossary, reference]
---

# Glossary

Plain-English definitions for terms you'll see across the Stack Library. Designed so anyone - including people you're teaching - can use this without needing an ML background.

If a term you need isn't here, ask Line of Ten to add it.

---

## A

**Agent.** An AI that can take multi-step action on its own - read files, run commands, edit code - based on a goal. Different from an *assistant* (which only responds when asked).

**API (Application Programming Interface).** A way for software to talk to other software. When a tool says "OpenAI-compatible API," it means another program can talk to it the same way it would talk to ChatGPT's servers - but the data stays local.

---

## C

**Context window.** How much text an LLM can "see" at once. Measured in tokens. A 128K context window is roughly 100,000 words. Bigger = more info the model can consider in one prompt.

**CUDA.** NVIDIA's GPU computing platform. Required for many AI tools on Windows/Linux. Not available on Mac.

---

## D

**Diffusion model.** The type of AI that generates images by starting with noise and gradually removing it until an image appears. Stable Diffusion, Flux, and SDXL are all diffusion models.

**Diarization.** Figuring out who is speaking in an audio recording - "Speaker 1 said X, Speaker 2 said Y." Whisper transcribes audio; WhisperX adds diarization.

**Docker.** A way to package software so it runs the same on any machine. Many AI tools ship as Docker images - you download and run them without installing dependencies.

---

## E

**Embedding.** A numerical representation of text that captures meaning. Used in RAG (retrieval-augmented generation) to find related documents. Two pieces of text with similar embeddings have similar meanings.

---

## F

**Fine-tuning.** Taking a pre-trained model and training it further on specific data to adapt it. Different from prompting; fine-tuning changes the model itself.

**Flux.** A family of high-quality image generation models from Black Forest Labs. Flux Schnell is fast; Flux Dev is higher quality but slower.

**FP8 / FP16.** Number precision used by AI models. FP16 = more accurate but bigger. FP8 = smaller, slightly less accurate, often a good trade-off for local use.

---

## G

**GGUF.** A file format for storing quantized LLMs. The format Ollama and llama.cpp use. When you see a `.gguf` file, that's a model ready to load.

**GPU (Graphics Processing Unit).** The chip that makes AI fast. NVIDIA dominates, Apple Silicon is the Mac equivalent, AMD is catching up.

---

## H

**HuggingFace.** The biggest open hub for AI models, datasets, and demos. Most OSS AI tools download their models from HuggingFace. The Stack Library is curated reading; HuggingFace is the firehose.

---

## I

**Inference.** Running a trained model to get an answer. As opposed to *training* (teaching the model in the first place). Local AI = local inference.

---

## L

**LLM (Large Language Model).** AI trained on text that predicts the next word. GPT, Claude, Llama, Mistral, Qwen are all LLMs.

**LoRA (Low-Rank Adaptation).** A small add-on file that modifies a model's behavior - a "style pack." Used heavily in image generation: a LoRA can teach Stable Diffusion to draw in a specific style or render a specific character.

---

## M

**MLX.** Apple's framework for machine learning on Apple Silicon. Designed for unified memory. Much faster than running models through generic PyTorch on a Mac.

**Multimodal.** Models that handle more than one type of input - text + image, text + audio, etc. GPT-4o is multimodal. LLaVA is an open-source multimodal model.

---

## O

**Ollama.** The easiest way to run local LLMs. A single binary that downloads and serves models. The Stack Library's foundation pick for [[01 Local LLM Runtimes/_ Overview|Local LLM Runtimes]].

**OpenAI-compatible.** A tool that speaks the same API protocol as OpenAI's servers. Lets you point software that "expects ChatGPT" at a local model instead. Lots of tools support this.

---

## P

**Prompt.** The text you give an AI to get a response. Prompt engineering = the craft of writing better prompts.

---

## Q

**Quantization.** Compressing a model by using fewer bits per number. A "Q4" model uses 4-bit numbers; a "Q8" model uses 8-bit. Trade-off: smaller, faster, slightly dumber. Most local models are quantized.

---

## R

**RAG (Retrieval-Augmented Generation).** Giving an LLM access to documents it can search before answering. "Chat with your PDF" = RAG. [[08 RAG & Knowledge/_ Overview|RAG & Knowledge]] covers tools for this.

**RAM.** Your computer's main memory. On Apple Silicon, RAM is also used by the GPU (unified memory).

---

## S

**SAM (Segment Anything Model).** Meta's open model for image segmentation - drawing precise outlines around any object. Used for background removal, masking, design work.

**SDXL.** Stable Diffusion XL. A popular open image generation model. Heavier than SD 1.5 but better quality.

**STT (Speech to Text).** Turning audio into transcript. Whisper is the standard.

---

## T

**Token.** The unit an LLM processes. Roughly 4 characters of English text. A 1000-token context = ~750 words.

**TTS (Text to Speech).** Turning text into audio. Kokoro, Coqui XTTS and F5-TTS are open TTS systems.

---

## V

**VRAM.** Video memory - the dedicated RAM on a discrete GPU. NVIDIA's RTX 4090 has 24GB VRAM. Apple Silicon has no separate VRAM (see *unified memory*).

---

## W

**WebUI.** A browser-based interface for a tool. Open WebUI is a chat interface; AUTOMATIC1111's web UI is an image gen interface. Lets you use a tool through your browser instead of the terminal.

**Whisper.** OpenAI's open-source speech-to-text model. The basis for most modern transcription tools. The model is open even though OpenAI's other models aren't.
