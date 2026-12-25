---
id: ATL109
type: Tool
title: "rembg"
description: "An open-source tool that removes the background from pictures, as a command line, a Python library or a small local server."
resource: https://github.com/danielgatis/rembg
name: rembg
homepage: https://github.com/danielgatis/rembg
repo: https://github.com/danielgatis/rembg
license: MIT (the tool; each model has its own licence, and the default model needs a paid agreement for commercial use)
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: light; the default model file is about 1 GB, and small models such as silueta are 43 MB
difficulty: 2
interface: CLI + Python library + HTTP server + Docker
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [image, background-removal, cut-out, python, cli, cpu]
---

# rembg

> **What it is.** An open-source tool that removes the background from pictures, as a command line, a Python library or a small local server.

> **Why it exists.** Cutting a person or product out of a photo by hand takes minutes per picture. rembg wraps a set of open segmentation models behind one command, so a cut-out with a transparent background takes seconds, in bulk, on the CPU.

---

## What it does for a business

**Use it for.** Product cut-outs for a shop, people cut out for thumbnails and featured images, logos and objects placed on new backgrounds, and whole folders of pictures done in one go. Product shots and client photos never leave your computer.

**What it saves.** Free and MIT licensed. It replaces a per-picture background-removal service.

**Your files.** The local models run on your computer. rembg also offers two cloud models, `withoutbg` and `atlascloud`, which send your pictures to those companies' servers; they work only if you choose them and give an API key (per https://github.com/danielgatis/rembg, checked 2026-12-24).

---

## Stop here if…

- You will use the pictures commercially and plan to keep the default model. The default, `bria-rmbg` (BRIA RMBG-2.0), is under a BRIA licence that needs a paid agreement for commercial use, per rembg's README. Pick another model with `-m` and check that model's own licence at its linked source.
- You need precise masks of several objects chosen by clicking. Use [[Segment Anything]].
- You need a Python older than 3.12. rembg needs Python 3.12 or newer; PyPI lists 3.12 to 3.15 (per https://pypi.org/project/rembg/, checked 2026-12-24).

---

## Try it in 60 seconds

```bash
pip install "rembg[cpu,cli]"
rembg i -m u2net input.jpg output.png
```

The model downloads on first use to `~/.rembg/models/`. The latest version is 2.0.98, 24 December 2026 (per https://pypi.org/project/rembg/, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
python3 -m venv ~/rembg-venv
~/rembg-venv/bin/pip install "rembg[cpu,cli]"
```

rembg runs on the CPU on macOS. The macOS `onnxruntime` wheels include CoreML, which the README says helps `isnet-general-use` and `u2net_human_seg` on many pictures, and which you should avoid with `birefnet-general` because compiling it can take minutes and a lot of memory.

### Windows

```powershell
py -m venv rembg-venv
rembg-venv\Scripts\pip install "rembg[cpu,cli]"
# NVIDIA GPU: pip install "rembg[gpu,cli]"
```

The GPU build needs `onnxruntime-gpu`, CUDA and cuDNN. If it does not work, use the CPU build.

### Linux

```bash
python3 -m venv ~/rembg-venv
~/rembg-venv/bin/pip install "rembg[cpu,cli]"
# NVIDIA: "rembg[gpu,cli]"   AMD ROCm: "rembg[rocm,cli]"
```

Docker images are also available; see the README.

---

## First commands that prove it works

```bash
# one picture
rembg i -m u2net input.jpg output.png

# a whole folder
rembg p -m u2net path/to/input path/to/output

# only the mask
rembg i -om input.jpg mask.png

# local server with a web page and API on port 7000
rembg s --host 127.0.0.1 --port 7000
```

In Python:

```python
from rembg import remove, new_session
from PIL import Image

session = new_session("u2net")
remove(Image.open("input.jpg"), session=session).save("output.png")
```

---

## What you can build

- Batch product cut-outs for a shop catalogue
- Thumbnails and featured images with the subject placed on a brand background
- A local cut-out service for other apps on your network, through `rembg s`
- A cut-out step after image generation in [[ComfyUI]]

---

## Line of Ten verdict

We recommend it for everyday cut-outs. It is quick, runs on the CPU, works from the command line or Python, and handles a folder of pictures in one go.

The edges need care. In testing, the small `u2netp` model left a faint halo round the subject. Dropping the faintest part of the mask, shrinking the edge by about a pixel and softening it slightly gave clean cut-outs. rembg has its own fixes for this. The README suggests alpha matting (`-a`) for the older, blockier `u2net` models on hair, and colour decontamination (`-dc`) first for the newer models.

Check the model licence before commercial work. The tool is MIT, but the default model is not free for commercial use.

---

## Pairs with

- [[Z-Image Turbo]] and [[FLUX.2 klein 4B]] - make pictures to cut out
- [[SeedVR2]] - enlarge the picture before you cut it out
- [[ffmpeg]] - put cut-outs into video
- [[Python with uv]] - a clean environment for it

---

## Closest alternatives

- **[[Segment Anything]]** - Meta's click-to-select segmentation, for precise masks.
- **BiRefNet** - one of the models inside rembg (`-m birefnet-general`), also usable on its own. [Repo](https://github.com/ZhengPeng7/BiRefNet)
- **ComfyUI background-removal nodes** - for cut-outs inside a ComfyUI workflow. Not tested by Line of Ten yet.

---

## Gotchas

- **The default model is not free for commercial use.** `bria-rmbg` needs a paid BRIA agreement for commercial work. Choose another model with `-m`.
- **Every model has its own licence.** rembg's README says model weights carry their own licences, independent of rembg's MIT licence. The `ben3` model also falls under Meta's DINOv3 licence.
- **Cloud models send your pictures out.** `withoutbg` and `atlascloud` upload pictures to those services, with a 20 MB limit. The server refuses them unless started with `--allow-remote-models`.
- **Halos at the edge.** Faint fringes are common. Use `-dc`, `-a`, or erode and soften the mask.
- **First run downloads the model.** The default model is about 1 GB. Run `rembg d` to download models ahead of time.
- **Old model folder.** Older versions kept models in `~/.u2net`. `rembg m` moves them to the new place.

---

## Resources

- **Repo:** https://github.com/danielgatis/rembg
- **PyPI:** https://pypi.org/project/rembg/
- **Models list:** https://github.com/danielgatis/rembg#models
- **BRIA RMBG-2.0 licence:** https://huggingface.co/briaai/RMBG-2.0
