---
id: ATL091
type: Tool
title: "audio-separator"
description: "A command-line tool and Python library that splits a song or recording into stems such as vocals and instrumental, using the models from Ultimate Vocal Remover."
resource: https://github.com/nomadkaraoke/python-audio-separator
name: audio-separator
homepage: https://github.com/nomadkaraoke/python-audio-separator
repo: https://github.com/nomadkaraoke/python-audio-separator
license: MIT (code); model files come from the UVR community, see Gotchas
platforms: [macOS, Windows, Linux]
needs-gpu: optional (CPU works; CUDA, Apple Silicon MPS/CoreML and experimental DirectML speed it up)
ram: 8GB minimum, 16GB+ comfortable for RoFormer models and long files
difficulty: 2
interface: CLI + Python
status: on-radar
first-added: 2026-11-11
last-reviewed: 2026-11-11
tags: [audio, stem-separation, vocals, karaoke, uvr, roformer, demucs]
---

# audio-separator

> **What it is.** A command-line tool and Python library that splits a song or recording into stems such as vocals and instrumental, using the models from Ultimate Vocal Remover.

> **Why it exists.** Ultimate Vocal Remover (UVR) gathered the best community-trained separation models, but it is a desktop app, which makes it awkward to script or run on a server. python-audio-separator, maintained by the Nomad Karaoke project, wraps those same models (MDX-Net, VR, Demucs and the newer MDXC/RoFormer family) in a pip package with one command and a Python API. It is for anyone who needs clean vocals, a backing track, or drums and bass on their own, in a batch job or a pipeline rather than by clicking through a GUI. In this Stack Library it is the stem separation pick, and it can run the Demucs v4 models too.

---

## What it does for a business

**Use it for.** Stripping music from a recording, cleaning dialogue before transcription, and making stems (vocals, drums, bass) for a video edit. Only use audio you have the rights to.

**What it saves.** Replaces a paid stem-splitting subscription with a free tool (MIT code). The model files come from a community collection, so check their licence before commercial use.

**Your files.** Audio is processed on your computer. We have not tested it.

---

## Stop here if…

- You want a point-and-click app. This is a terminal tool and a Python library; the UVR desktop app is the GUI route.
- You are on Python older than 3.10, or on Python 3.14.1, which the package explicitly excludes.
- You are on an Apple Silicon Mac older than macOS 14 (Sonoma), or an Intel Mac and expect acceleration. The Apple Silicon path needs Sonoma or newer and PyTorch 2.13 or newer.
- You are on Windows with an AMD or Intel GPU and need it fast: DirectML support is experimental, community-contributed and not tested in the project's CI, and RoFormer models fall back to CPU on it.
- You need real-time separation of a live signal. This works on files.

---

## Try it in 60 seconds

Install the CPU build (which is also the Apple Silicon build), make sure FFmpeg is present, then separate a file. With no model named, the CLI uses its default RoFormer model, downloads it on first run, and writes a vocals file and an instrumental file to the current folder.

```bash
pip install "audio-separator[cpu]"
audio-separator --env_info
audio-separator song.wav
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
# FFmpeg first
brew update; brew install ffmpeg

# then, in a virtual environment
python3 -m venv sep-env
source sep-env/bin/activate
pip install "audio-separator[cpu]"
```

On Apple Silicon (M1 or newer, macOS Sonoma or newer) the same `[cpu]` extra gives hardware acceleration: the README says PyTorch models run on the MPS device and ONNX models use the CoreML execution provider when it is available. `audio-separator --env_info` should report that MPS and CoreML were found. Intel Macs run on CPU.

### Windows

```powershell
# NVIDIA GPU (CUDA)
pip install "audio-separator[gpu]"

# AMD or Intel GPU through DirectML (experimental)
pip install "audio-separator[dml]"

# CPU only
pip install "audio-separator[cpu]"
```

FFmpeg must be on your PATH. The README lists CUDA 11.8 and 12.2 as supported; check what the package detected with `audio-separator --env_info`. DirectML is opt-in with `--use_directml` and the project marks it as community-supported only.

### Linux

```bash
sudo apt-get update; sudo apt-get install -y ffmpeg

# NVIDIA GPU
pip install "audio-separator[gpu]"

# or CPU only
pip install "audio-separator[cpu]"

# or with conda, which brings FFmpeg with it
conda install pytorch=*=*cuda* onnxruntime=*=*cuda* audio-separator -c pytorch -c conda-forge
```

Docker images are published for amd64 and arm64:

```bash
docker run -it -v `pwd`:/workdir beveradb/audio-separator input.wav
docker run -it --gpus all -v `pwd`:/workdir beveradb/audio-separator:gpu input.wav
```

---

## First commands that prove it works

```bash
# check the environment: FFmpeg found, and which accelerator (CUDA, MPS, CoreML) is in use
audio-separator --env_info

# list every supported model, or the top five for vocals
audio-separator --list_models
audio-separator -l --list_filter=vocals --list_limit=5

# separate with a named RoFormer model (downloaded automatically on first use)
audio-separator song.wav --model_filename model_bs_roformer_ep_317_sdr_12.9755.ckpt

# four stems with a Demucs v4 model, written as MP3 into a folder
audio-separator song.wav --model_filename htdemucs_ft.yaml --output_format=MP3 --output_dir=stems

# keep only the backing track
audio-separator song.wav --single_stem=Instrumental

# a long recording, processed in 10-minute chunks to avoid running out of memory
audio-separator long_podcast.wav --chunk_duration 600
```

Success looks like new audio files in the output folder, named after the input with the stem and model in brackets, for example `song_(Vocals)_...` and `song_(Instrumental)_...`. The default output format is FLAC.

---

## What you can build

- Karaoke and backing tracks from any song you have the rights to use
- Clean dialogue from a noisy field recording before it goes to [[05 Transcription/WhisperX|WhisperX]]
- A stems folder (vocals, drums, bass, other) for remixing or for a music video edit
- A batch job that strips music beds from a podcast archive
- A Python step in a larger media pipeline, using `from audio_separator.separator import Separator`

---

## Line of Ten verdict

Not tested by Line of Ten yet. audio-separator is for splitting songs and recordings into stems from a script or the command line, on your own computer.

The repo shows an MIT-licensed project with frequent releases (v0.48.0 on 2026-10-29) and recent work on checksum-verified model downloads and safer checkpoint loading. Its README documents Apple Silicon acceleration in detail, which is rare for audio tools. Watch the model licences, which are not stated per file, and the default model folder in `/tmp`, which can be cleared on reboot.

---

## Pairs with

- [[05 Transcription/WhisperX|WhisperX]] - isolate the voice first, then transcribe with speaker labels
- [[16 Supporting Tools/ffmpeg|ffmpeg]] - required dependency, and the tool for trimming, converting and remixing the stems afterwards
- [[16 Supporting Tools/Python with uv|Python with uv]] - a clean virtual environment for the install
- [[16 Supporting Tools/Docker|Docker]] - run the published image without touching your Python setup

---

## Closest alternatives

- **Ultimate Vocal Remover (UVR)** - the desktop GUI whose models this package uses. Best if you want to click, not script. [Homepage](https://github.com/Anjok07/ultimatevocalremovergui)
- **Demucs** - Meta's original separation model, now archived upstream; audio-separator can load its v4 models. [Homepage](https://github.com/facebookresearch/demucs)
- **Spleeter** - Deezer's older, fast separator with a simple two, four and five stem setup. [Homepage](https://github.com/deezer/spleeter)

---

## Gotchas

- **Model licences are not stated per file.** The code is MIT, but the models come from UVR and community trainers. The README asks you to credit UVR and its developers; check each model's source before commercial use.
- **The README gives two different defaults.** The CLI help names a BS-RoFormer model, while the Python example uses a MelBand RoFormer model. Name the model with `--model_filename` when you want repeatable results.
- **Models download on first use** to `/tmp/audio-separator-models/` by default, so they can vanish on reboot. Set `--model_file_dir` to keep them.
- **Long files can run out of memory.** Use `--chunk_duration`; the README suggests 600 seconds for files over an hour.
- **Demucs does not run on DirectML,** and RoFormer models drop to CPU there.
- **Rights.** Separating a commercial song does not give you the right to publish its stems.

---

## Resources

- **Homepage:** https://github.com/nomadkaraoke/python-audio-separator
- **Docs:** https://github.com/nomadkaraoke/python-audio-separator#readme
- **Repo:** https://github.com/nomadkaraoke/python-audio-separator
- **Releases:** https://github.com/nomadkaraoke/python-audio-separator/releases
- **Package:** https://pypi.org/project/audio-separator/
- **Docker image:** https://hub.docker.com/r/beveradb/audio-separator
- **Community:** GitHub issues on the repo
