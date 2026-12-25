---
id: ATL114
type: Tool
title: "whisper.cpp"
description: "A fast C/C++ port of OpenAI's Whisper that transcribes speech on your own computer, with a command line tool, a local HTTP server and word timings."
resource: https://github.com/ggml-org/whisper.cpp
name: whisper.cpp
homepage: https://github.com/ggml-org/whisper.cpp
repo: https://github.com/ggml-org/whisper.cpp
license: MIT (code); Whisper model weights MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (CPU works; Metal on Apple Silicon, CUDA, Vulkan and others speed it up)
ram: about 0.3 GB (tiny) to 3.9 GB (large), per the README; quantized models use less
difficulty: 2
interface: CLI (whisper-cli) + HTTP server (whisper-server) + C API
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [transcription, stt, whisper, word-timestamps, mac-native, server]
---

# whisper.cpp

> **What it is.** A fast C/C++ port of OpenAI's Whisper that transcribes speech on your own computer, with a command line tool, a local HTTP server and word timings.

> **Why it exists.** OpenAI's Whisper runs in Python with PyTorch, which is heavy to install and slow on a CPU. whisper.cpp reimplements the model in plain C/C++ on the ggml library, with no runtime dependencies and no memory allocations at run time. On Apple Silicon it runs on the GPU through Metal, and it also supports CUDA, Vulkan, OpenVINO and others. It supports integer quantization, so the models shrink (per https://github.com/ggml-org/whisper.cpp, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Transcripts of interviews, meetings and voice notes. Subtitles (SRT and VTT) for your videos. Word-level timings for cutting a video to the words. A small local speech-to-text server that other tools on your computer can call. Nothing leaves your computer, so client calls and private recordings stay private.

**What it saves.** MIT for code and weights, so no per-minute transcription fee.

**Your files.** Audio and transcripts stay on your computer. The only network use is downloading a model file once.

---

## Stop here if…

- You need speaker labels ("Speaker 1 said…"). whisper.cpp has only experimental stereo and tinydiarize options. Use [[WhisperX]].
- You want an app with buttons, not a terminal. Look at [[Meetily]] or [[Voicebox]] (neither tested by Line of Ten yet), which run Whisper inside an app.
- Your language is poorly covered by Whisper. Try [[Omnilingual ASR]].

---

## Try it in 60 seconds

```bash
# macOS, with Homebrew (installs whisper-cli and whisper-server)
brew install whisper-cpp

# download the large-v3-turbo model, quantized to q5_0 (574 MB)
curl -L -o ggml-large-v3-turbo-q5_0.bin \
  https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo-q5_0.bin

# transcribe a 16 kHz WAV
whisper-cli -m ggml-large-v3-turbo-q5_0.bin -f audio.wav
```

Homebrew has whisper-cpp 1.9.6 under MIT. File size per https://huggingface.co/api/models/ggerganov/whisper.cpp, checked 2026-12-24.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install whisper-cpp
```

Or build from source, which gives you Metal on Apple Silicon by default:

```bash
git clone https://github.com/ggml-org/whisper.cpp.git
cd whisper.cpp
sh ./models/download-ggml-model.sh base.en
cmake -B build
cmake --build build -j --config Release
./build/bin/whisper-cli -f samples/jfk.wav
```

For more speed on Apple Silicon, the README also documents a Core ML build (`-DWHISPER_COREML=1`) that runs the encoder on the Neural Engine. The first run is slow while the Neural Engine compiles the model.

### Windows

Build with CMake (MSVC or MinGW are supported) and download a model with `.\models\download-ggml-model.cmd base`. For an NVIDIA GPU, build with `-DGGML_CUDA=1`; for other GPUs, use `-DGGML_VULKAN=1`.

### Linux

```bash
git clone https://github.com/ggml-org/whisper.cpp.git
cd whisper.cpp
cmake -B build            # add -DGGML_CUDA=1 for NVIDIA, -DGGML_VULKAN=1 for Vulkan
cmake --build build -j --config Release
```

The latest release is v1.9.6, 23 November 2026 (per https://github.com/ggml-org/whisper.cpp/releases, checked 2026-12-24).

---

## First commands that prove it works

```bash
# make the input a 16 kHz mono WAV (whisper-cli reads 16-bit WAV)
ffmpeg -i input.m4a -ar 16000 -ac 1 -c:a pcm_s16le audio.wav

# transcript plus subtitles
whisper-cli -m ggml-large-v3-turbo-q5_0.bin -f audio.wav -osrt -ovtt

# token-level timings in a full JSON file
whisper-cli -m ggml-large-v3-turbo-q5_0.bin -f audio.wav -dtw large.v3.turbo -ojf

# a local HTTP server that other tools can call
whisper-server -m ggml-large-v3-turbo-q5_0.bin --port 8080
curl http://127.0.0.1:8080/inference -F file=@audio.wav -F response_format=json
```

Success is readable text with timestamps, and `audio.wav.srt` next to the input.

---

## What you can build

- Subtitles for every video you publish
- Word-timed transcripts for cutting a talking-head video to the words
- A private dictation or voice-note tool
- A speech-to-text step for a local voice assistant, through `whisper-server`
- Batch transcripts of a folder of recordings, with a shell loop

---

## Line of Ten verdict

In production, and we recommend it. Our recommended setup is the large-v3-turbo model quantized to q5_0: run `whisper-server` and leave it loaded for quick requests, and use `whisper-cli` with `-dtw large.v3.turbo` for word timings. It is fast and light on an Apple M4 Pro with 48 GB, and the q5_0 file is only 574 MB.

Two pieces of advice. Clean noisy audio first: running [[DeepFilterNet]] before transcription gives cleaner word timings. And when you need speaker labels, use [[WhisperX]], which is the category pick for interviews.

---

## Pairs with

- [[ffmpeg]] - convert any audio or video to the 16 kHz WAV it reads
- [[DeepFilterNet]] - clean the voice before you transcribe
- [[WhisperX]] - when you need speaker labels
- [[HyperFrames]] - captions from the word timings
- [[Ollama]] or [[LM Studio]] - summarise the transcript with a local model

---

## Closest alternatives

- **[[faster-whisper]]** - Python, CTranslate2, fast on NVIDIA and on CPU.
- **[[mlx-whisper]]** - Python on Apple's MLX, Apple Silicon only.
- **[[WhisperX]]** - adds speaker labels and forced alignment.
- **[[Parakeet]]** - NVIDIA's non-Whisper model for English and 24 European languages.

---

## Gotchas

- **WAV in.** `whisper-cli` reads 16-bit WAV unless you build with FFmpeg support (`-D WHISPER_COMMON_FFMPEG=yes`). Convert with ffmpeg first.
- **Word timings are experimental.** `-ml 1` gives word-length segments; `-dtw <model>` gives token timings. Match the DTW preset to your model.
- **Long silences can make Whisper invent words.** Use the built-in voice activity detection (`--vad` with a Silero VAD model) on recordings with long gaps.
- **The repo moved.** It now lives at ggml-org/whisper.cpp. Old links to ggerganov/whisper.cpp redirect.
- **Core ML is a separate model file.** Generate or download the `-encoder.mlmodelc` next to the ggml model.

---

## Resources

- **Repo:** https://github.com/ggml-org/whisper.cpp
- **Models:** https://huggingface.co/ggerganov/whisper.cpp
- **Server docs:** https://github.com/ggml-org/whisper.cpp/tree/master/examples/server
- **CLI docs:** https://github.com/ggml-org/whisper.cpp/tree/master/examples/cli
- **Releases:** https://github.com/ggml-org/whisper.cpp/releases
