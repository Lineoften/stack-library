---
id: ATL154
type: Tool
title: "OBS Studio"
description: "The free, open-source app for recording and streaming your screen, cameras and microphones."
resource: https://obsproject.com
name: OBS Studio
homepage: https://obsproject.com
repo: https://github.com/obsproject/obs-studio
license: GPL-2.0-or-later
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: not stated by the project; needs a DirectX 10.1 GPU on Windows or an OpenGL 3.3 GPU on macOS and Linux
difficulty: 2
interface: Desktop app
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [recording, screen-capture, streaming, video, open-source]
---

# OBS Studio

> **What it is.** A free, open-source app for recording and live streaming. It captures your screen, windows, cameras and microphones, and mixes them into one picture you lay out yourself.

> **Why it exists.** Screen recorders tend to be either too simple or paid. OBS (Open Broadcaster Software) gives anyone a full broadcast studio for free, and a volunteer community keeps it going under the GNU GPL.

---

## What it does for a business

**Use it for.** Recording product demos and tutorials with your face in a corner. Capturing a talking-head take and the screen at the same time. Recording a walkthrough of a design or a site for a client. Live streaming a launch or a class. Using it as a virtual camera, so a video call sees your OBS layout. Recordings are saved on your computer, so nothing is uploaded until you choose to.

**What it saves.** No subscription and no watermark. It replaces paid screen recorders.

**Your files.** Recordings go to a folder on your computer. Only streaming sends video out, and only to the service you set.

---

## Stop here if…

- You only need a quick screenshot or a 10-second clip. Your system's own screen recorder is faster.
- You want it to edit the video for you. OBS records and streams; cut the result in an editor or with [[ffmpeg]].
- Your Mac runs macOS 12 or older. The current Mac release needs macOS 13 or newer (per https://obsproject.com/download, checked 2026-12-24).

---

## Try it in 60 seconds

```bash
# macOS
brew install --cask obs
```

Open OBS. Run Tools, Auto-Configuration Wizard and pick the recording option. In Sources, press +, add a screen source (Display Capture on Windows and Linux, macOS Screen Capture on a Mac), and press Start Recording.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install --cask obs
# or download the Apple Silicon or Intel installer from https://obsproject.com/download
```

Version 33.0.3, macOS 13 or newer, separate builds for Apple Silicon and Intel (per https://obsproject.com/download and https://formulae.brew.sh/api/cask/obs.json, checked 2026-12-24).

### Windows

```powershell
winget install OBSProject.OBSStudio
# or download the installer from https://obsproject.com/download
```

Windows 10 and 11 (per https://obsproject.com/download, checked 2026-12-24). The winget package is per https://github.com/microsoft/winget-pkgs/tree/master/manifests/o/OBSProject/OBSStudio.

### Linux

```bash
# Flatpak, any distribution
flatpak install flathub com.obsproject.Studio

# or the official PPA on Ubuntu 26.04 and newer
sudo add-apt-repository ppa:obsproject/obs-studio
sudo apt update
sudo apt install obs-studio
```

Both routes are official (per https://obsproject.com/download, checked 2026-12-24).

---

## First commands that prove it works

OBS is a desktop app, so the proof is a short recording:

1. Add a screen source and a Video Capture Device (your camera).
2. Add an Audio Input Capture for your microphone, and watch its meter move when you speak.
3. Record 10 seconds, then use File, Show Recordings, and play the file.

Then check the file from the terminal:

```bash
ffprobe -hide_banner "path/to/your recording"   # use the file OBS just saved
```

---

## What you can build

- Tutorials and demos with screen, camera and voice in one take
- Talking-head videos with your screen as a second source for B-roll
- A virtual camera for video calls, with your own layout and lower thirds
- Live streams to the platform of your choice
- Screen recordings that [[ffmpeg]] cuts, converts or compresses afterwards

---

## Line of Ten verdict

We tested it and we recommend it. It is the free standard for recording a screen and a camera together, and it works the same on Windows, Mac and Linux. It suits anyone making tutorials, demos or talking-head videos.

Advice from testing:

- **Run the Auto-Configuration Wizard first.** It picks settings that suit your computer.
- **Record a short test before every long take.** Check the picture, the sound and the camera all run through to the end.
- **Check long takes before you edit.** A camera feed can freeze while the sound carries on. Play the file through, or look for gaps in the video track with [[ffmpeg]]'s `ffprobe`, before you start cutting.
- **Keep the recording and the edit separate.** Record in OBS, then cut in an editor or with ffmpeg.

---

## Pairs with

- [[ffmpeg]] - cut, convert and compress recordings
- [[WhisperX]] - transcribe the recording for captions or a cut by words
- [[LTX Desktop]] - add AI-made B-roll next to your own footage
- [[Blender]] - render 3D B-roll to drop into the edit

---

## Closest alternatives

- **Your system's built-in recorder** - fine for short clips, with no scenes or layered sources.
- **Paid screen recorders** - simpler editing, but a subscription and closed source.

---

## Gotchas

- **macOS asks for permission.** Allow OBS under System Settings, Privacy & Security, for screen recording, camera and microphone. Restart OBS after you allow it.
- **Requirements differ between pages.** The knowledge base lists macOS 11, but the download page says the current release needs macOS 13 (both checked 2026-12-24). Go by the download page.
- **Big files.** High bitrates fill a disk fast on long takes. Check free space before you record.
- **GPU needed.** OBS needs a DirectX 10.1 GPU on Windows and an OpenGL 3.3 GPU on macOS and Linux (per https://obsproject.com/kb/system-requirements, checked 2026-12-24).

---

## Resources

- **Homepage:** https://obsproject.com
- **Download:** https://obsproject.com/download
- **Knowledge base:** https://obsproject.com/kb
- **System requirements:** https://obsproject.com/kb/system-requirements
- **Repo:** https://github.com/obsproject/obs-studio
- **Forums:** https://obsproject.com/forum/
