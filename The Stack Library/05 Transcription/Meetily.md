---
id: ATL119
type: Tool
title: "Meetily"
description: "A free, open-source meeting note taker that records your microphone and system sound, transcribes with Whisper or Parakeet on your computer, and summarises with a local model."
resource: https://github.com/Zackriya-Solutions/meetily
name: Meetily
homepage: https://meetily.ai
repo: https://github.com/Zackriya-Solutions/meetily
license: "MIT (Community Edition); Meetily PRO is a separate paid product"
platforms: [macOS (Apple Silicon), Windows (x64), Linux (x86_64)]
needs-gpu: false (Metal and Core ML on Mac builds; Vulkan in the Windows installer; CPU on Linux packages)
ram: not published by the project
difficulty: 1
interface: Desktop app (Tauri)
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [transcription, meeting-notes, desktop-app, whisper, parakeet, privacy, beginner-friendly]
---

# Meetily

> **What it is.** A free, open-source meeting note taker that records your microphone and system sound, transcribes with Whisper or Parakeet on your computer, and summarises with a local model.

> **Why it exists.** Cloud note takers such as Otter, Fireflies and Granola send every meeting to someone else's servers, often through a bot that joins the call. Meetily records on your own computer instead, with no meeting bot. It mixes microphone and system audio, transcribes live with Whisper or [[Parakeet]], and writes a summary with [[Ollama]] by default. Audio and transcripts stay on your device unless you choose a cloud model for summaries (per https://github.com/Zackriya-Solutions/meetily, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Notes and summaries of client calls, team meetings and interviews, recorded from any meeting app on your computer. Re-transcribing an old recording with a better model or another language. Nothing leaves your computer when you use local models, so confidential meetings stay private.

**What it saves.** The Community Edition is MIT and free. Cloud note takers charge per seat each month.

**Your files.** Recordings, transcripts and models are stored locally. If you pick Claude, Groq, OpenRouter, OpenAI or a custom endpoint for summaries, the transcript goes to that provider. Ask people before you record them; the law on recording calls differs by country.

---

## Stop here if…

- You need speaker labels in the free version. The README lists speaker identification as a PRO feature.
- You are on an Intel Mac. The macOS installer is for Apple Silicon.
- You only want to transcribe files from a script. [[whisper.cpp]] or [[faster-whisper]] is lighter.
- You want a tested pick. Meetily is not tested by Line of Ten yet.

---

## Try it in 60 seconds

Download the installer for your system from https://github.com/Zackriya-Solutions/meetily/releases (the README says official builds are only there and on meetily.ai). On a Mac, open the `.dmg`, drag Meetily to Applications and open it. The latest release is v0.5.1, 17 December 2026 (per https://github.com/Zackriya-Solutions/meetily/releases, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Apple Silicon only: `meetily_0.5.1_aarch64.dmg` from the releases page. Metal and Core ML are switched on in the Mac packages.

### Windows

`meetily_0.5.1_x64-setup.exe` from the releases page. It needs an x64 processor with AVX2. The installer uses a Vulkan build of Whisper; CUDA needs a build from source.

### Linux

x86_64 with glibc 2.35 or newer. The README gives a one-line install script that fetches the `.deb` or the AppImage:

```sh
curl -fsSL https://raw.githubusercontent.com/Zackriya-Solutions/meetily/main/scripts/install-linux.sh | sh
```

Read the script before you pipe it to a shell. The Linux packages run on the CPU (OpenBLAS); build from source for Vulkan or CUDA.

---

## First commands that prove it works

There are no commands; it is an app.

1. Open Meetily and pick a transcription model, Whisper or Parakeet.
2. For summaries, install [[Ollama]] and pull a small model, then choose Ollama in Meetily's settings.
3. Start a recording, talk for a minute with a video playing, and stop.

Success is a live transcript that shows both your voice and the video's sound, and a summary after you stop.

---

## What you can build

- Private meeting notes for client calls, with the transcript kept on your computer
- Summaries of interviews, drafted by a local model
- Transcripts of recordings you import later

---

## Line of Ten verdict

Not tested by Line of Ten yet. Meetily is for people who want meeting notes without a cloud service or a bot in the call: an app that records, transcribes and summarises on your own computer.

What to watch: the free Community Edition is MIT, but the company sells Meetily PRO ($10 per user a month, billed yearly), and speaker identification, advanced exports and custom summary templates are PRO features. The GitHub description mentions speaker diarization while the README lists speaker identification under PRO, so check what the free build does before you rely on it. A new release has come every one to three months.

---

## Pairs with

- [[Ollama]] - the local model for summaries
- [[Parakeet]] - one of its two transcription engines
- [[whisper.cpp]] - the Whisper engine it borrows code from

---

## Closest alternatives

- **[[WhisperX]]** - speaker labels, from the command line.
- **[[Voicebox]]** - a local voice app with dictation and transcription, but built around speech generation.
- **[[whisper.cpp]]** - transcription only, no app.

---

## Gotchas

- **PRO upsell.** Some features shown on the site are paid.
- **Speaker labels.** Not in the free edition, per the README.
- **Apple Silicon only on Mac.**
- **Cloud summaries are optional.** Picking a cloud provider sends the transcript out. Stay on Ollama to keep it local.
- **Consent.** Recording a call without telling people can be illegal.

---

## Resources

- **Homepage:** https://meetily.ai
- **Repo:** https://github.com/Zackriya-Solutions/meetily
- **Releases:** https://github.com/Zackriya-Solutions/meetily/releases
- **Building from source:** https://github.com/Zackriya-Solutions/meetily/blob/main/docs/BUILDING.md
