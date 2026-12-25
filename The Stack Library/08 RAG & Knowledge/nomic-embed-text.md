---
id: ATL126
type: Model
title: "nomic-embed-text"
description: "Nomic AI's small open embedding model. It turns text into vectors for semantic search and RAG, and runs on almost any computer."
resource: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
name: nomic-embed-text
homepage: https://www.nomic.ai
repo: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: under 1GB for the model itself
difficulty: 2
interface: Model weights (safetensors, GGUF), run in Ollama, LM Studio or Sentence Transformers
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [model, embedding, open-weights, rag, nomic, small]
capabilities: []
---

# nomic-embed-text

> **What it is.** Nomic AI's small open embedding model. It turns text into a list of numbers, so a database can find passages that mean the same thing as a question.

**The family.** Embedding model. Nomic publishes three text versions: v1 and v1.5, each with 136.7M parameters, and v2-moe, with 475.3M. Each has a Nomic GGUF repo with 12 quantized builds, from Q2_K to Q8_0, plus full-precision files. Ollama's `nomic-embed-text` has three tags, all the same 274 MB v1.5 build (per https://huggingface.co/api/models?author=nomic-ai&search=nomic-embed-text, https://huggingface.co/api/models/nomic-ai/nomic-embed-text-v1.5-GGUF/tree/main and https://ollama.com/library/nomic-embed-text/tags, checked 2026-12-24). This card covers v1.5.

**Capabilities.** None of the LM Studio tags (Vision, Tool use, Reasoning) apply. It is an embedding model: text in, a list of numbers out for search.

> **Why it exists.** Retrieval needs an embedding model, and the well-known ones were cloud APIs. Nomic released an open model, open training data and open training code, small enough to run beside a chat model on an ordinary computer. Version 1.5 adds Matryoshka training, so you can cut its 768-number vectors down to 512, 256, 128 or 64 to save space.

---

## What it does for a business

**Use it for.** The search half of a private document assistant. Embed your notes, contracts, help articles or client files, store the vectors in [[PostgreSQL]] with pgvector, and find the passages that answer a question, even when the question uses different words. Also useful for grouping similar support tickets and finding duplicates. Nothing leaves your computer.

**What it saves.** No per-token fees for embeddings, which add up when you re-index thousands of documents.

**Your files.** The model runs locally. Your text is only sent somewhere if the tool you run it in sends it.

---

## Stop here if…

- You want a chat model. This model only makes embeddings; it cannot answer questions.
- Your documents are mostly not in English. v1.5 is an English model; look at v2-moe, which Nomic describes as multilingual.
- You need very long passages in one piece through Ollama. Ollama lists a 2K context window for its build, though the model card describes 8,192 tokens.

---

## Try it in 60 seconds

```bash
# Ollama: 274 MB download
ollama pull nomic-embed-text
curl http://localhost:11434/api/embed -d '{
  "model": "nomic-embed-text",
  "input": "search_query: Why is the sky blue?"
}'
```

The reply holds a list of 768 numbers. Commands per https://ollama.com/library/nomic-embed-text, checked 2026-12-24.

In LM Studio:

```bash
lms get nomic-ai/nomic-embed-text-v1.5
```

Then call `http://localhost:1234/v1/embeddings` with the model's identifier (per https://lmstudio.ai/docs/python/embedding and https://lmstudio.ai/docs/developer/openai-compat/embeddings, checked 2026-12-24).

---

## The sizes

| Model | Parameters | Vector size | Licence |
|---|---|---|---|
| nomic-embed-text-v1 | 136.7M | 768 | Apache 2.0 |
| nomic-embed-text-v1.5 | 136.7M | 768, can be cut to 512, 256, 128 or 64 | Apache 2.0 |
| nomic-embed-text-v2-moe | 475.3M total | see its model card | Apache 2.0 |

Parameter counts and licence tags per the Hugging Face API, checked 2026-12-24. Vector sizes for v1 and v1.5 per the v1.5 model card. None of the repos is gated.

---

## Where to get it

- **Nomic's weights:** `nomic-ai/nomic-embed-text-v1.5`
- **Nomic's GGUF files:** `nomic-ai/nomic-embed-text-v1.5-GGUF` (Q2_K to Q8_0, f16, f32)
- **Ollama:** `nomic-embed-text` (tags `latest`, `v1.5`, `137m-v1.5-fp16`)
- **LM Studio:** `lms get nomic-ai/nomic-embed-text-v1.5`

---

## Line of Ten verdict

We tested it and we recommend it as a first local embedding model. With pgvector in [[PostgreSQL]], it matched questions to the right passages even when the words were different. It is small enough to run next to a chat model without a noticeable memory cost.

Always add the task prefix. Embed stored text as `search_document: ...` and questions as `search_query: ...`. The model card says the prefix is required, and results suffer without it.

For English documents on any recent computer, it is an easy default. If your documents are in several languages, test v2-moe instead.

---

## Pairs with

- [[PostgreSQL]] - pgvector stores and searches the vectors
- [[Ollama]] or [[LM Studio]] - serve it on your computer
- [[AnythingLLM]] - a chat-with-documents app whose embedding provider can be changed in its settings

---

## Closest alternatives

- **nomic-embed-text-v2-moe** - Nomic's larger, multilingual version. [HF](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe)
- **mxbai-embed-large** and **bge-m3** - other open embedding models in Ollama's library. [Ollama](https://ollama.com/search?c=embedding)

---

## Gotchas

- **The prefix is required.** `search_document:`, `search_query:`, `clustering:` or `classification:` goes in front of every text (per the model card, checked 2026-12-24).
- **Use the same model for storing and searching.** Vectors from different models, or different vector sizes, cannot be compared. Change the model and you re-embed everything.
- **Cutting the vector size costs a little quality.** The model card lists an MTEB score of 62.28 at 768 numbers and 61.04 at 256.
- **Context differs by tool.** The model card describes 8,192 tokens with a scaling setting; Ollama lists a 2K window. Split long documents into passages anyway.
- **Older Python code needed `trust_remote_code=True`.** The model card says this is no longer needed from transformers 5.5.0 and Sentence Transformers 5.3.0.

---

## Resources

- **Model card:** https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- **GGUF files:** https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF
- **Ollama:** https://ollama.com/library/nomic-embed-text
- **Technical report:** https://arxiv.org/abs/2402.01613
- **Training code:** https://github.com/nomic-ai/contrastors
- **Maker:** https://www.nomic.ai
