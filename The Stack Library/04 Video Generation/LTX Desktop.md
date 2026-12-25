---
id: ATL099
type: Tool
title: "LTX Desktop"
description: "Lightricks' open-source desktop app for making video with sound from text, images or audio, running LTX models on your own NVIDIA PC or Apple Silicon Mac."
resource: https://github.com/Lightricks/LTX-Desktop
name: LTX Desktop
homepage: https://ltx.io/ltx-desktop
repo: https://github.com/Lightricks/LTX-Desktop
license: "Apache-2.0 (app); models downloaded separately under their own licences, including the LTX-2 Community License"
platforms: [macOS, Windows, Linux]
needs-gpu: true (NVIDIA CUDA with 24 GB or more VRAM recommended, or an Apple Silicon Mac on macOS 26 with 48 GB or more)
ram: 32 to 64 GB recommended, by platform; 100 GB or more of free disk
difficulty: 2
interface: Desktop app (GUI) + phone remote
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [video-generation, audio-generation, text-to-video, image-to-video, desktop-app, mac-native]
---

# LTX Desktop

> **What it is.** Lightricks' open-source desktop app for making video with sound from text, images or audio, running LTX models on your own NVIDIA PC or Apple Silicon Mac.

> **Why it exists.** [[LTX-2]] is powerful but is run from long command lines on an NVIDIA GPU. LTX Desktop wraps it in an app: a gallery of tools, a generation queue and an assets library, with models downloaded from a setup screen (per https://github.com/Lightricks/LTX-Desktop, checked 2026-12-24). It does Text to Video, Image to Video and Audio to Video, and edits clips with Retake and Extend. It also brings LTX to Apple Silicon Macs, which the LTX-2 repo does not support. Generation runs on your own hardware. The app is in beta.

---

## What it does for a business

**Use it for.** Short B-roll, social clips and animated stills with matching sound, made on your own computer with no command line.

**What it saves.** The app is Apache 2.0 and local generation needs no API key. The LTX model licence asks organisations with $10M or more in annual revenue for a paid licence; see [[LTX-2]].

**Your files.** Prompts and media stay on your computer unless you turn on an optional cloud feature, such as API text encoding, Gemini prompt enhancement or the Gemini assistant. Anonymous usage analytics are on by default; turn them off in Settings > General > Anonymous Analytics.

---

## Stop here if…

- Your Mac has less than 24 GB of memory, is an Intel Mac, or runs macOS 14 or 15. Local generation is not offered there.
- Your NVIDIA card has less than 9 GiB of VRAM (fp8-capable) or 15 GiB (other CUDA cards). The app shows "Coming soon to your device" instead of the tools.
- You have less than 100 GB of free disk space.
- You need stable software. The README says "Status: Beta. Expect breaking changes."

---

## Try it in 60 seconds

It is not a 60-second job: the models are large. The short path:

1. Download the installer for your platform from https://github.com/Lightricks/LTX-Desktop/releases/latest
2. Open the app and complete the Setup screen: Hugging Face sign-in (the LTX 2.5 weights are gated), optional API keys, and model downloads.
3. Open **Text to Video**, type a prompt and press Generate.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Download `LTX-Desktop-arm64.dmg` from the latest release and drag the app to Applications. The app opens on macOS 14 or later, but local generation needs macOS 26 (Tahoe) or later on Apple Silicon. Lightricks recommends 48 GB or more for every local job; 32 and 36 GB Macs run most jobs up to 1080p. Macs under 24 GB use the cloud Gen Space API only.

On macOS the app downloads updates in the background and installs them when you quit.

### Windows

Download `LTX-Desktop-Setup.exe` (x64) and run it. Recommended: Windows 10 or 11, an NVIDIA GPU with CUDA and 24 GB or more VRAM (32 GB recommended), and 64 GB of RAM. With the models on an NVMe drive, 32 GB of RAM runs every tool.

### Linux

Download `LTX-Desktop-x86_64.AppImage` or `LTX-Desktop-amd64.deb` (x64), or the `arm64` builds. Recommended: Ubuntu 22.04 or similar, an NVIDIA GPU with CUDA and 24 GB or more VRAM, the NVIDIA driver installed, and 32 GB of RAM.

All platforms need 100 GB or more of free disk, and up to 160 GB or more with LoRAs and IC-LoRAs. Release v1.3.5 was published on 24 December 2026 (per https://api.github.com/repos/Lightricks/LTX-Desktop/releases, checked 2026-12-24).

---

## First commands that prove it works

There are no commands; it is an app. Prove it works like this:

1. In **Settings > Models**, check that **LTX 2.5 Fast** shows as downloaded. It is the default local model. LTX 2.3 Fast is the previous one and can be picked in a tool's **Model** menu.
2. Run **Text to Video** with a short prompt at a low resolution.
3. Success is a clip with matching audio in the **Assets** library.

The app can also be opened by deep link, for example `ltxdesktop://fetcher/t2v` for Text to Video.

---

## What you can build

- B-roll and transition shots with sound for documentaries and explainers
- Animated stills: Image to Video from a start frame, or between a start and end frame
- Visuals cut to a voiceover or music track with Audio to Video
- Fixes to a clip with Retake, or a longer shot with Extend
- Looks such as Day to Night or Colorization with the IC-LoRA tools

---

## Line of Ten verdict

Tested, not yet in production. We tested LTX Desktop 1.3.3 from the official GitHub release on an Apple M4 Pro with 48 GB. It is the easiest way we have found to run LTX on a Mac: no command line, and the setup screen handles the model downloads. The cost is disk. The full model set offered at setup came to about 131 GB in our test, so untick the models you do not need. It suits people who want short clips with sound on their own computer and have the disk and memory for it. It is beta software, so expect changes between versions.

---

## Pairs with

- [[LTX-2]] - the model family it runs, and the command-line route on NVIDIA
- [[ffmpeg]] - trim, join and re-encode the clips
- [[Hugging Face]] - where you sign in and accept the gated LTX 2.5 terms
- [[Qwen3-TTS]] - a voiceover in your own voice to drive Audio to Video
- [[Kokoro]] - a quick preset-voice voiceover

---

## Closest alternatives

- **LTX-2 from the command line** - More control, NVIDIA only. See [[LTX-2]].
- **ComfyUI** - Node-based; runs LTX-2 and Wan2.2. See [[ComfyUI]].
- **Wan2.2** - Apache-licensed model, no official desktop app. See [[Wan2.2]].

---

## Gotchas

- **Huge downloads.** Plan for 100 GB or more of disk. Untick optional models at setup if you do not need them.
- **Hugging Face sign-in first.** The gated LTX 2.5 weights will not download until you sign in and accept the terms.
- **Model licence is separate.** The app is Apache 2.0, but the models are not. The app's `NOTICES.md` lists the LTX-2 Community License and other model terms. Read them before selling work.
- **Cloud features are opt-in but present.** Gemini prompt enhancement and the Gemini assistant send prompts, chat and small thumbnails to Google. The local Qwen 3.5 9B assistant keeps everything on the machine.
- **Telemetry on by default.** Anonymous analytics; turn it off in Settings.
- **Auto-updates.** It checks GitHub at startup and every 4 hours. Turn this off in Settings > About if you need a fixed version.
- **Remote opens a network door.** The phone remote serves the app on your local network. Turn it off when you are done, and revoke devices you do not know.

---

## Resources

- **Homepage and FAQ:** https://ltx.io/ltx-desktop
- **Repo:** https://github.com/Lightricks/LTX-Desktop
- **Releases:** https://github.com/Lightricks/LTX-Desktop/releases
- **Hardware guide:** https://github.com/Lightricks/LTX-Desktop/blob/main/docs/hardware-compatibility.md
- **Model licences:** https://github.com/Lightricks/LTX-Desktop/blob/main/NOTICES.md
- **Privacy and API keys:** https://github.com/Lightricks/LTX-Desktop/blob/main/docs/api-keys-and-privacy.md
