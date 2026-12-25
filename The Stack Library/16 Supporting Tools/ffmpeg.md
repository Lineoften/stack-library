---
id: ATL064
type: Tool
title: "ffmpeg"
description: "The universal command-line tool for audio and video. Convert formats, trim, merge, extract audio, generate thumbnails, do almost anything to a media file."
resource: https://ffmpeg.org
name: ffmpeg
homepage: https://ffmpeg.org
repo: https://github.com/FFmpeg/FFmpeg
license: LGPL v2.1+ / GPL v2+ (depending on build options)
platforms: [macOS, Windows, Linux]
needs-gpu: optional (can use GPU for hardware encoding/decoding)
ram: minimal
difficulty: 1
interface: CLI
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [audio, video, foundation, universal-dependency]
---

# ffmpeg

> **What it is.** The universal command-line tool for audio and video. Convert formats, trim, merge, extract audio, generate thumbnails, do almost anything to a media file.

> **Why it exists in this Stack Library.** Many AI tools assume ffmpeg is installed and on your PATH. [[05 Transcription/WhisperX|WhisperX]] uses it to read audio formats. [[07 Audio Production/audio-separator|audio-separator]] needs it to read and write audio. Video workflows around [[04 Video Generation/LTX-2|LTX-2]] need it for muxing audio and video. Plus, when you're working on documentaries or podcasts, you'll reach for ffmpeg constantly - to convert a `.m4a` to `.wav`, to trim 30 seconds out of an hour, to bake subtitles into a video.

---

## What it does for a business

**Use it for.** Converting, trimming and joining audio and video, pulling audio out for transcription, and making thumbnails: the quiet workhorse behind many media jobs.

**What it saves.** Free (LGPL or GPL). It replaces a paid converter or editing step for routine jobs.

**Your files.** Files are processed on your computer and are not uploaded.

---

## Stop here if…

- You only ever work with text and never touch audio/video - but most Stack Library tools eventually touch media

---

## Try it in 60 seconds

```bash
# macOS
brew install ffmpeg

# verify
ffmpeg -version

# convert any audio to WAV
ffmpeg -i input.m4a output.wav
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install ffmpeg
```

For builds with extra codecs (some less-common formats need this):

```bash
brew install ffmpeg --HEAD
```

### Windows

```powershell
winget install Gyan.FFmpeg
# or via Chocolatey:
choco install ffmpeg
```

Manual install: download a static build from https://www.gyan.dev/ffmpeg/builds/ and add to PATH.

### Linux

```bash
# Debian/Ubuntu
sudo apt install ffmpeg

# Fedora
sudo dnf install ffmpeg

# Arch
sudo pacman -S ffmpeg
```

---

## First commands that prove it works

```bash
# verify
ffmpeg -version

# convert audio formats
ffmpeg -i input.m4a output.wav
ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav  # 16kHz mono for Whisper

# trim audio/video (keep 30 seconds starting at 1 minute)
ffmpeg -i input.mp4 -ss 00:01:00 -t 00:00:30 -c copy output.mp4

# extract audio from video
ffmpeg -i video.mp4 -vn -acodec copy audio.aac
ffmpeg -i video.mp4 -vn audio.wav

# concatenate videos (same codec)
ffmpeg -f concat -i list.txt -c copy combined.mp4
# where list.txt is:
#   file 'clip1.mp4'
#   file 'clip2.mp4'

# compress a video
ffmpeg -i input.mp4 -vcodec libx264 -crf 23 output.mp4

# extract a frame as image
ffmpeg -i input.mp4 -ss 00:00:10 -vframes 1 frame.png

# add subtitles (burned in)
ffmpeg -i input.mp4 -vf subtitles=subs.srt output.mp4

# normalize audio loudness
ffmpeg -i input.wav -af loudnorm output.wav

# convert image sequence to video
ffmpeg -framerate 24 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p output.mp4
```

---

## What it enables

- [[05 Transcription/WhisperX|WhisperX]] - reads many audio formats via ffmpeg
- [[07 Audio Production/audio-separator|audio-separator]] - handles audio I/O via ffmpeg
- Video assembly workflows around [[04 Video Generation/LTX-2|LTX-2]]
- Pre-processing field recordings before transcription (convert + trim + normalize)
- Format conversion when AI tools require specific formats (16kHz mono WAV is a common need)
- Subtitle baking, concatenation, compression for delivery
- Any audio or video processing in a documentary or media production workflow

---

## Line of Ten verdict

Quietly essential. Install it on any computer you use for media work. Audio and video scripts end up calling it constantly. It's the C library + CLI that makes "I have an audio/video file, I need to do X to it" a 30-second task instead of a "load it into Premiere" task.

The CLI is intimidating at first - the flags are dense and the docs are encyclopedic. But the patterns you'll use 95% of the time are above. Memorize three: convert, trim, extract-audio. The rest you can look up.

For interactive video editing, you still want DaVinci Resolve / Final Cut / Premiere. ffmpeg is for the batch processing, the scripting, the "every interview file needs converting before transcription" tasks.

---

## Pairs with

- [[05 Transcription/WhisperX|WhisperX]] - pre-process audio with ffmpeg before transcribing
- [[07 Audio Production/audio-separator|audio-separator]] - convert input to the right format
- [[04 Video Generation/LTX-2|LTX-2]] - assemble generated clips with ffmpeg

---

## Closest alternatives

- **GStreamer** - Lower-level multimedia framework. More for developers than users. [Homepage](https://gstreamer.freedesktop.org)
- **HandBrake** - GUI video converter, friendlier for non-CLI use. [Homepage](https://handbrake.fr)
- **sox** - Sound eXchange, audio-only specialist. Older. [Homepage](http://sox.sourceforge.net)
- **mpv / mplayer** - Media players that include some conversion tools.

For text-based scripting workflows, there's no real alternative to ffmpeg.

---

## Gotchas

- **The flag order matters.** `ffmpeg -i input.mp4 -c copy output.mp4` works; rearranging can break. Input options come before `-i`, output options after.
- **`-c copy` skips re-encoding.** Use this for trimming or remuxing to avoid quality loss. Don't use it when changing format/codec.
- **Audio sample rate** - Whisper-style tools want 16kHz mono WAV. Convert with `-ar 16000 -ac 1`.
- **Static builds vs system builds.** Static builds (gyan.dev for Windows) include more codecs by default. Distro packages sometimes omit GPL-encumbered codecs (libfdk_aac, etc.).
- **Hardware acceleration** (NVIDIA NVENC, Apple VideoToolbox, Intel QSV) is available but takes extra flags. Default builds use CPU.
- **Long-running jobs need attention.** No progress bar by default - use `-progress` flag or pipe through a tool like `pv` for visibility.
- **The docs are massive.** Use ChatGPT/Claude to generate the specific command you need; faster than reading ffmpeg's man page.

---

## Resources

- **Homepage:** https://ffmpeg.org
- **Documentation:** https://ffmpeg.org/documentation.html
- **Wiki (practical examples):** https://trac.ffmpeg.org/wiki
- **Cheat sheet:** https://devhints.io/ffmpeg
