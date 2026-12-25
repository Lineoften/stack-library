---
id: ATL124
type: Tool
title: "Audacity"
description: "The free, open-source multi-track audio editor and recorder, now in version 4 with a new interface, for trimming, levelling and cleaning voice and music."
resource: https://www.audacityteam.org
name: Audacity
homepage: https://www.audacityteam.org
repo: https://github.com/audacity/audacity
license: "GPL-3.0 (most source files GPL-2.0-or-later); documentation CC-BY-3.0"
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: no specific requirement published; the makers ask for a fast local drive or SSD
difficulty: 1
interface: Desktop app (GUI)
status: on-radar
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [audio, audio-editor, recording, podcast, desktop-app, beginner-friendly]
---

# Audacity

> **What it is.** The free, open-source multi-track audio editor and recorder, now in version 4 with a new interface, for trimming, levelling and cleaning voice and music.

> **Why it exists.** Most audio editors are paid. Audacity has long been the free, open one, now run by the Muse Group and contributors. Audacity 4, released in September 2026, brings an entirely new interface and a large internal rewrite (per https://github.com/audacity/audacity and https://github.com/audacity/audacity/releases, checked 2026-12-24). It is not an AI tool itself. It is in this library as the place to listen to, compare and hand-edit what the AI tools in this category make.

---

## What it does for a business

**Use it for.** Recording a voiceover. Trimming, joining and levelling podcast and interview audio. Comparing a cleaned track with the original. Exporting to the format your video editor or podcast host wants. Nothing leaves your computer unless you choose the optional Audacity cloud storage at audio.com.

**What it saves.** Free under the GPL, for any use. It replaces a paid audio editor for most spoken-word work.

**Your files.** Projects stay on your computer. Cloud saving is opt-in.

---

## Stop here if…

- You want AI noise removal, stem separation or transcription built in today. Intel's OpenVINO AI plugins for Audacity are "not yet compatible with the latest Audacity version" (per https://www.audacityteam.org/download/openvino/, checked 2026-12-24). Use [[DeepFilterNet]], [[audio-separator]] (not tested by Line of Ten yet) or [[whisper.cpp]] alongside it.
- You rely on plugins and want Audacity 4 today. The makers say 4.0.2 is a patch release while they bring back missing features in 4.1.
- Your Mac runs macOS 12 or older. Audacity 4 needs macOS 13 (Ventura); 3.7.9 is the last version for older Macs.
- You want a tested pick. Audacity is not tested by Line of Ten yet.

---

## Try it in 60 seconds

```bash
# macOS
brew install --cask audacity
```

Or download it from https://www.audacityteam.org/download/. The current version is 4.0.2, released 2 November 2026; a 4.1.0 beta came out on 18 December 2026 (per https://github.com/audacity/audacity/releases and https://www.audacityteam.org/download/mac/, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Universal DMG, or separate Intel and Apple Silicon DMGs, from https://www.audacityteam.org/download/mac/. Needs macOS 13 or newer; tested on macOS 14 and 15. The download page marks the ARM64 (Apple Silicon) DMG "No plugin support", so take the universal DMG if you need plugins.

### Windows

x86_64 or ARM64 MSI installer from https://www.audacityteam.org/download/windows/. Tested on Windows 10 and 11. The ARM64 build does not support plugins (VST, OpenVINO and others).

### Linux

x86_64 or ARM64 AppImage from https://www.audacityteam.org/download/linux/. Tested on Ubuntu 22.04; the AppImage needs FUSE 2. The ARM64 AppImage has no plugin support. Community debs, rpms and Flatpaks also exist.

For extra import and export formats (WMA, M4A, AC3 and others), install the optional FFmpeg library linked from the download pages.

---

## First commands that prove it works

There are no commands; it is an app.

1. Open Audacity and record ten seconds from your microphone.
2. Play it back, select a stretch and delete it.
3. Export as WAV.

Success is a WAV that plays your recording without the cut part.

---

## What you can build

- A simple podcast or voiceover workflow: record, trim, level, export
- A listening check for AI audio: put the original and the [[DeepFilterNet]] or [[audio-separator]] output on two tracks and compare
- Cleaned and trimmed reference clips for voice cloning with [[Qwen3-TTS]]

---

## Line of Ten verdict

Not tested by Line of Ten yet. Audacity is for anyone who needs to record and hand-edit audio for free, on any computer.

What to watch: Audacity 4 is a new interface on a rewritten base, and the 4.0 line is still catching up on features and fixing crashes and project corruption (the 4.0.2 notes list several). Keep backups of projects, and check that the plugins you need work before you switch from 3.7. The AI plugins from Intel do not work with the current version yet.

---

## Pairs with

- [[DeepFilterNet]] - AI noise removal before you edit
- [[audio-separator]] - split music from voice, then edit the stems
- [[ffmpeg]] - batch conversions Audacity does one at a time
- [[whisper.cpp]] - transcribe what you edited

---

## Closest alternatives

- **Tenacity** - a community fork of Audacity. [Homepage](https://tenacityaudio.org)
- **Ardour** - a full open-source digital audio workstation, GPL. [Homepage](https://ardour.org)
- **Your video editor's audio tools** - often enough for a single voice track.

---

## Gotchas

- **New interface.** Version 4 looks and works differently from 3.x. Tutorials made for 3.x may not match.
- **Plugins.** ARM64 builds on Mac, Windows and Linux have no plugin support. The OpenVINO AI plugins do not yet work with the latest version.
- **Fast local disk.** The makers warn that network drives, cheap external drives and USB sticks may be unreliable.
- **New project format.** Audacity 4 saves `.aup4` projects.
- **Optional cloud.** The app offers cloud saving to audio.com. You do not need it.

---

## Resources

- **Homepage:** https://www.audacityteam.org
- **Downloads:** https://www.audacityteam.org/download/
- **Repo:** https://github.com/audacity/audacity
- **Releases:** https://github.com/audacity/audacity/releases
- **AI plugins (OpenVINO):** https://github.com/intel/openvino-plugins-ai-audacity
