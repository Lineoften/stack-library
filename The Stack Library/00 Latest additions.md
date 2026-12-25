---
id: ATL006
type: Index
title: "Latest additions"
description: "Auto-updating list of the newest Stack Library entries."
tags: [index, maintenance, dataview]
---

# Latest additions

The newest tools and updates in the Stack Library. Auto-populated from frontmatter when Dataview is installed; manually curated otherwise.

---

## What's new

If you have the **Dataview** plugin installed, the table below populates automatically from every tool card's `first-added` field.

```dataview
TABLE
  category AS "Category",
  status AS "Status",
  file.frontmatter["first-added"] AS "Added"
FROM "01 Local LLM Runtimes" OR "02 LLM Chat UIs" OR "03 Image Generation" OR "04 Video Generation" OR "05 Transcription" OR "06 Voice & TTS" OR "07 Audio Production" OR "08 RAG & Knowledge" OR "09 UI-UX Generation" OR "10 AI Coding Assistants" OR "11 Coding Agents" OR "12 Document & OCR" OR "13 Evaluation & Testing" OR "14 Vision & Multimodal" OR "15 Agent Frameworks" OR "16 Supporting Tools" OR "17 Image-to-3D Generation" OR "18 Deep Research" OR "19 AI Platforms" OR "20 Local Models" OR "21 Decision Models" OR "22 3D, Simulation & Capture"
WHERE file.frontmatter["first-added"]
SORT file.frontmatter["first-added"] DESC
LIMIT 30
```

If the table above is empty, try this simpler test query first to confirm Dataview is working at all:

```dataview
LIST
FROM "01 Local LLM Runtimes"
```

The simple LIST should show the cards in that folder, such as MLX.md, Ollama.md and LM Studio.md, plus `_ Overview.md`. If it does, Dataview is working - the issue is just query syntax. If even LIST is empty, check that the plugin is **enabled** (not just installed) and that you're in **Reading view** (Cmd/Ctrl + E).

---

## Manual changelog (if Dataview isn't installed)

### 2026-12-24 - the rest of the list: 46 new cards, two new categories

- **01:** [[llama.cpp]], [[Strata]]. **02:** [[OpenJarvis]].
- **03:** [[Z-Image Turbo]], [[SeedVR2]], [[rembg]], [[FLUX.2 klein 4B]], [[FLUX.1 Schnell]], [[Qwen-Image-Edit]].
- **04:** [[HyperFrames]]. **05:** [[whisper.cpp]], [[faster-whisper]], [[mlx-whisper]], [[Omnilingual ASR]], [[Parakeet]], [[Meetily]].
- **06:** [[Moshi]], [[OmniVoice]] (non-commercial weights), [[Voicebox]]. **07:** [[DeepFilterNet]], [[Audacity]].
- **08:** [[PostgreSQL]] (with pgvector), [[nomic-embed-text]]. **10:** [[Tabby]] marked archived.
- **11:** [[Goose]], [[ZeroClaw]], [[DeepSeek Harness]]. **15:** [[Google ADK]].
- **16:** [[Playwright MCP]], [[LuLu]], [[Caddy]], [[comfyui-mcp]]. **17:** [[TripoSR]].
- **20:** [[GLM-4.7-Flash]], [[Nemotron]], [[Inkling]], [[Flint]], [[MiMo]], [[K2 Horizon]], [[gpt-oss]], [[Muse Glimmer]].
- **New category 21, Decision Models:** [[T-Decision-1]], [[Nemotron 3.5 Decision 8B]], [[Intern-Decision-4B]].
- **New category 22, 3D, Simulation & Capture:** [[Blender]], [[MuJoCo]], [[OBS Studio]].
- **Every card rewritten for the public:** no test dates, model cards carry family and capability lines, untested tools say so.

### 2026-12-24 - new cards: LM Studio, voice, LTX Desktop, Local Models

- **New card:** [[LM Studio]] (in-production; free, not open source, its `lms` CLI is MIT).
- **New voice cards:** [[Qwen3-TTS]] (the voice-cloning pick), [[Orpheus]], [[mlx-audio]]. [[Kokoro]] now in-production (the project itself is dormant).
- **New card:** [[LTX Desktop]] (tested).
- **New category 20, Local Models:** [[Gemma 4]], [[Qwen]], [[Bonsai]], with speeds measured on one computer (Onticpost).
- **Re-checked:** [[Ollama]], [[Hermes Agent]], [[opencode]], [[Pi]].

### 2026-12-24 - models and commands checked on Hugging Face

**Updated** (newer models named, none tested yet)
- [[03 Image Generation/_ Overview|Image Generation]] - FLUX.3 klein, Qwen-Image-2512, Qwen-Image-2.1 (research licence only) and the Z-Image base model.
- [[04 Video Generation/_ Overview|Video Generation]] - SANA-Video 2.5 added to Field watch; Wan-Animate-2 and Wan-Dancer named on [[04 Video Generation/Wan2.2|Wan2.2]]; smaller LTX-2.5 files named on [[04 Video Generation/LTX-2|LTX-2]].
- [[14 Vision & Multimodal/_ Overview|Vision & Multimodal]] - Qwen4, Qwen3.6, Gemma 4 (now Apache 2.0) and Molmo3 named; Qwen2.5-VL's licence line corrected.
- [[17 Image-to-3D Generation/_ Overview|Image-to-3D Generation]] - Pixal3D and Apple FLiTo added.
- `huggingface-cli` replaced by `hf` on [[04 Video Generation/Wan2.2|Wan2.2]] and [[17 Image-to-3D Generation/Stable Fast 3D|Stable Fast 3D]]: `huggingface_hub` 2.8 no longer installs the old command.

**Removed:** Mochi 1 (its GitHub repo and Hugging Face page are gone).

### 2026-11-11 - seven new cards, five removed

**Added** (all on-radar, not yet tested)
- [[04 Video Generation/LTX-2|LTX-2]] - Lightricks' video-with-sound model, LTX-2.5. Replaces LTX-Video.
- [[04 Video Generation/Wan2.2|Wan2.2]] - Alibaba's open video models, Apache 2.0.
- [[06 Voice & TTS/Kokoro|Kokoro]] - small, fast text-to-speech, Apache 2.0. Replaces Piper.
- [[07 Audio Production/audio-separator|audio-separator]] - vocal and instrument separation with the UVR models. Replaces Demucs.
- [[10 AI Coding Assistants/Tabby|Tabby]] - self-hosted code completion for teams. Replaces Continue.dev.
- [[11 Coding Agents/Codex CLI|Codex CLI]] - OpenAI's open-source terminal agent, runs on local models too. Replaces Gemini CLI.
- [[14 Vision & Multimodal/Qwen3-VL|Qwen3-VL]] - successor to Qwen2.5-VL.

**Removed:** LTX-Video (no longer developed), Piper (moved to a new GPL project), Demucs (original archived), Continue.dev (read-only), Gemini CLI (business plans only).

### 2026-06-29 - exo (cluster Macs into one local AI machine)

**Local LLM Runtimes**
- [[01 Local LLM Runtimes/exo|exo]] - on-radar. EXO Labs' open-source (Apache 2.0) software that pools several Apple Silicon Macs into one inference machine, so a cluster runs models no single Mac could hold. exo 1.0 added RDMA over Thunderbolt 5 (macOS 26.2), cutting inter-device latency by about 99% and demonstrated running DeepSeek 671B across a stack of Mac minis. Honest catch: the payoff needs more than one Thunderbolt-5 Mac, so there is nothing to test on a single machine. Built on [[01 Local LLM Runtimes/MLX|MLX]]; speaks the [[01 Local LLM Runtimes/Ollama|Ollama]] API. Tracked as a scale watch.

### 2026-06-13 - DiffusionGemma (diffusion language model)

**Local LLM Runtimes**
- [[01 Local LLM Runtimes/DiffusionGemma|DiffusionGemma]] - on-radar. Google's first mainstream open-weight diffusion-based text model (Apache 2.0). Generates text in parallel blocks rather than one token at a time; strong at fill-in-the-middle / code infill. Honest catch: the 4x / 700-tok-s speed claims are NVIDIA-only and don't transfer to Apple Silicon, and Google states quality is below standard Gemma 4. Runs via [[01 Local LLM Runtimes/MLX|MLX]] on Apple Silicon. Tracked as a new-paradigm watch.

### 2026-06-09 (later still) - Gemini CLI added

**Coding Agents**
- Gemini CLI (removed 2026-11-11) - on-radar. Google's open-source (Apache 2.0) terminal coding agent. Direct counterpart to [[11 Coding Agents/Claude Code|Claude Code]] (closed Anthropic). Worth testing against the same task as [[11 Coding Agents/Pi|Pi]] / [[11 Coding Agents/opencode|opencode]] to round out the frontier-lab terminal-agent cluster.

### 2026-06-09 (later) - AGENTS.md adopted + agents.md convention added

**Supporting Tools**
- [[16 Supporting Tools/AGENTS.md (convention)|AGENTS.md (convention)]] - new tool card. Documents the convention itself (stewarded by Linux Foundation's Agentic AI Foundation, adopted by 25+ AI tools, 60k+ projects).

### 2026-06-09 - Category 19 (AI Platforms) + 5 new Coding Agent cards

**New category: AI Platforms (cloud model gateways + hubs)**
- [[19 AI Platforms/_ Overview|19 AI Platforms]] - new category overview. Two flavours: gateway (OpenRouter) and hub (Hugging Face).
- [[19 AI Platforms/OpenRouter|OpenRouter]] - on-radar. One unified API for hundreds of models.

**Coding Agents - five new tool cards added**
- [[11 Coding Agents/Pi|Pi]] - on-radar when added, now in production. Top FOSS agent on the June 2026 HF coding-agent leaderboard. Was previously only in the overview's field watch.
- [[11 Coding Agents/Kilo Code|Kilo Code]] - on-radar. #1 by OpenRouter token usage of Nex-N2-Pro (free) in June 2026.
- [[11 Coding Agents/Hermes Agent|Hermes Agent]] - on-radar when added, now in production. Its "self-improving" memory and skills are described on its page.
- [[11 Coding Agents/Claude Code|Claude Code]] - on-radar when added, now in production (closed source). Included as the benchmark every FOSS agent is compared against.

**Coding Agents - corrections**
- [[11 Coding Agents/Aider|Aider]] - downgraded from `in-production` to `on-radar`. The Stack Library had been claiming this as a Line of Ten pick without any hands-on testing. Honest verdict: never used.


### 2026-05-26 - Vision-language additions

**Vision & Multimodal**
- [[14 Vision & Multimodal/Qwen2.5-VL|Qwen2.5-VL]] - new entry, promoted to in-production. Default open VLM for document / CV / screenshot reading.
- [[14 Vision & Multimodal/_ Overview|Vision & Multimodal Overview]] - rewritten to reflect 2026 VLM landscape (InternVL 3, Llama 4 Scout, Pixtral, Gemma 3, Molmo, MiniCPM-V).

### 2026-05-17 - Initial build
All 19 deep tool notes were added in the v0.1 build:

**Local LLM Runtimes**
- [[01 Local LLM Runtimes/Ollama|Ollama]]
- [[01 Local LLM Runtimes/MLX|MLX]]

**LLM Chat UIs**
- [[02 LLM Chat UIs/Open WebUI|Open WebUI]]
- [[02 LLM Chat UIs/Jan|Jan]]

**Image Generation**
- [[03 Image Generation/ComfyUI|ComfyUI]]
- [[03 Image Generation/Fooocus|Fooocus]]

**Video Generation**
- LTX-Video (removed 2026-11-11)

**Transcription**
- [[05 Transcription/WhisperX|WhisperX]]

**Voice & TTS**
- Piper (removed 2026-11-11)

**Audio Production**
- Demucs (removed 2026-11-11)

**RAG & Knowledge**
- [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]]

**UI/UX Generation**
- [[09 UI-UX Generation/OpenUI|OpenUI]]

**AI Coding Assistants**
- Continue.dev (removed 2026-11-11)

**Coding Agents**
- [[11 Coding Agents/Aider|Aider]]
- [[11 Coding Agents/Cline|Cline]]
- [[11 Coding Agents/OpenHands|OpenHands]]

**Document & OCR**
- [[12 Document & OCR/Marker|Marker]]

**Evaluation & Testing**
- [[13 Evaluation & Testing/Promptfoo|Promptfoo]]

**Vision & Multimodal**
- [[14 Vision & Multimodal/Segment Anything|Segment Anything]]

**Agent Frameworks**
- [[15 Agent Frameworks/smolagents|smolagents]]

---

## How to update this page

When you add a new tool:
1. Make sure its frontmatter has `first-added: YYYY-MM-DD`
2. If Dataview is installed, the table above will update automatically on next refresh
3. If not, add an entry to the manual section above
