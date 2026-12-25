---
id: ATL051
type: Tool
title: "Segment Anything (SAM)"
description: "Meta's open model for image segmentation - give it an image and a click (or a point, box, or text prompt), get a precise mask of the object."
resource: https://github.com/facebookresearch/sam2
name: Segment Anything (SAM)
homepage: https://github.com/facebookresearch/sam2
repo: https://github.com/facebookresearch/segment-anything
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: optional (GPU recommended)
ram: 8GB minimum, 16GB comfortable for larger models
difficulty: 3
interface: Python + ComfyUI nodes + web demos
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [vision, segmentation, masking, design, cutout]
capabilities: [vision]
---

# Segment Anything (SAM)

> **Note (checked 2026-11-10):** Meta has released SAM 3 (November 2025) and SAM 3.1 (2026-03-27) at https://github.com/facebookresearch/sam3. SAM 3 uses the separate "SAM License", not Apache 2.0, and its Hugging Face weights are gated. The SAM 2 repo is not archived but its last commit was 2024-12-16. The `segment-anything-2` package used in earlier versions of this card does not exist on PyPI, and `sam2` on PyPI is a third-party upload, so the commands below now install from the official repo.

> **What it is.** Meta's open model for image segmentation - give it an image and a click (or a point, box, or text prompt), get a precise mask of the object.

**The family.** SAM 2 and SAM 2.1 each come in four sizes: tiny (38.9M parameters), small (46M), base+ (80.8M) and large (224.4M). Meta publishes full-precision checkpoints, on its own download server and on Hugging Face as `facebook/sam2-hiera-*` and `facebook/sam2.1-hiera-*`; the release lists no quantized builds (per https://github.com/facebookresearch/sam2 and https://huggingface.co/api/models?author=facebook&search=sam2, checked 2026-12-24).

**Capabilities.** Vision (image and video input, mask output). It is a segmentation model, not a chat model, so tool use and reasoning do not apply.

> **Why it exists.** Cutting out an object from an image used to require careful manual masking - half an hour in Photoshop with the magic wand and lots of edge cleanup. SAM does it in milliseconds: click on the object, get a pixel-precise mask. For design work, UI mockups, background removal, motion graphics - anything that needs "isolate this thing from that image" - SAM (and now SAM 2) is the foundation.

---

## What it does for a business

**Use it for.** Removing backgrounds from product photos, cutting out shapes for marketing materials, presentations and brand graphics, isolating UI elements from screenshots, and making masks for inpainting. It runs on your own computer, so unreleased photos never leave it.

**What it saves.** Replaces a per-image background-removal service. Free (Apache 2.0).

**Your files.** Photos are processed on your own computer, so unreleased product pictures are not uploaded.

---

## Stop here if…

- You only need rough background removal for blog photos - use a lightweight tool like `rembg`
- You don't have at least 8GB RAM (SAM models are large)
- You're not doing visual design work. SAM is a tool for images and video, not a chat model

---

## Try it in 60 seconds

```bash
pip install git+https://github.com/facebookresearch/sam2.git
# download model weights (one-time):
# https://github.com/facebookresearch/sam2#download-checkpoints

# minimal Python:
python -c "
from sam2.sam2_image_predictor import SAM2ImagePredictor
predictor = SAM2ImagePredictor.from_pretrained('facebook/sam2-hiera-large')
import numpy as np
from PIL import Image
img = np.array(Image.open('your_image.jpg'))
predictor.set_image(img)
# click point at (x=300, y=200) for example:
masks, _, _ = predictor.predict(point_coords=np.array([[300, 200]]), point_labels=np.array([1]))
print(f'Got {len(masks)} masks')
"
```

For interactive use, install the ComfyUI Segment Anything plugin instead - far easier than coding.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

**Via ComfyUI (recommended for visual work):**
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/storyicon/comfyui_segment_anything
cd ..
source venv/bin/activate
pip install -r custom_nodes/comfyui_segment_anything/requirements.txt
# restart ComfyUI
```

**Standalone Python:**
```bash
# SAM 2 (needs python>=3.10, torch>=2.5.1, torchvision>=0.20.1)
pip install git+https://github.com/facebookresearch/sam2.git

# or from a clone:
git clone https://github.com/facebookresearch/sam2.git && cd sam2
pip install -e .

# download model checkpoints from:
# https://github.com/facebookresearch/sam2#download-checkpoints
```

Apple Silicon runs SAM via PyTorch MPS (auto-detected). CPU also works but slower.

### Windows

```powershell
# install PyTorch with CUDA first
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

pip install git+https://github.com/facebookresearch/sam2.git
```

For ComfyUI integration, same as macOS: clone into `custom_nodes/`.

### Linux

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
pip install git+https://github.com/facebookresearch/sam2.git
```

For AMD ROCm, install ROCm-compatible PyTorch first.

---

## First commands that prove it works

The easiest demo path is the **web demo at https://sam2.metademolab.com/** - try it without installing.

For local Python:

```python
from sam2.sam2_image_predictor import SAM2ImagePredictor
import numpy as np
from PIL import Image

# load image
img = np.array(Image.open('photo.jpg'))

# load predictor (downloads model on first run)
predictor = SAM2ImagePredictor.from_pretrained('facebook/sam2-hiera-large')

# set the image
predictor.set_image(img)

# predict mask from a click point
# point at the object you want to segment
masks, scores, logits = predictor.predict(
    point_coords=np.array([[300, 200]]),  # x, y
    point_labels=np.array([1]),  # 1 = foreground point
    multimask_output=True,  # returns 3 candidate masks
)

# save the best mask as an image
best_mask = masks[scores.argmax()]
Image.fromarray((best_mask * 255).astype('uint8')).save('mask.png')
```

For ComfyUI: load the SAM nodes, connect an image input, drop a "SAM Detector" node, click on the preview to set the segmentation point, run the workflow.

---

## What you can build

- Precise background removal for product photos
- Cutout designs for marketing materials and presentations
- Mask-based image editing (combine with [[ComfyUI]] for advanced workflows)
- Subject isolation for motion graphics
- UI component extraction from screenshots
- Video object tracking (with SAM 2 which extends to video)
- Data annotation pipelines (automatic mask generation)
- "Erase from image" workflows (mask, then inpaint)

---

## Line of Ten verdict

Indispensable for design and UI work. Background removal on generated images, isolating UI elements from screenshots and cutouts for motion graphics are all jobs SAM does well. It is free, runs locally, and produces production-quality masks.

It suits designers and anyone who edits images often. For non-design work you will rarely need it.

ComfyUI is the easiest interface. SAM is rarely used alone: it is usually one node in a longer image pipeline (generate, then mask, then composite, then upscale, then export).

SAM 2 extends to video segmentation, so it can track and isolate a subject across frames. Video needs more memory than single images. Start with the large model unless memory is tight.

The model is from Meta, the SAM 2 licence is Apache 2.0, and the project is mature. SAM 3 is newer but uses a different, gated licence, so check it before you switch.

---

## Pairs with

- [[ComfyUI]] - the primary visual interface for using SAM
- [[Fooocus]] / image generators - pre-process generated images for background removal
- Inpainting tools - pair mask from SAM with inpaint workflows

---

## Closest alternatives

- **SAM (original)** - Older version, image-only. [Homepage](https://github.com/facebookresearch/segment-anything)
- **`rembg`** - Lightweight background-removal library. Easier for simple cases. [Homepage](https://github.com/danielgatis/rembg)
- **U^2-Net** - Older segmentation model, still used by some tools.
- **GroundingDINO + SAM** - Text-prompted segmentation (combine "find the dog" + "mask the dog"). [Homepage](https://github.com/IDEA-Research/Grounded-Segment-Anything)
- **Florence-2** - Microsoft's multitask vision model, includes segmentation. [Homepage](https://huggingface.co/microsoft/Florence-2-large)

---

## Gotchas

- **Model size matters.** SAM 2 has variants from "tiny" to "large." Larger = better quality, more memory, slower. Start with large unless memory-constrained.
- **First mask prediction is slow** (model loading); subsequent predictions are fast. Cache or persist the predictor across calls.
- **Edge accuracy varies on hair, transparent objects, complex edges.** Sometimes needs Photoshop-style cleanup downstream.
- **Video version (SAM 2) requires more memory** than image-only use. Plan accordingly.
- **The web demo limits filesize.** For testing your own images, local install is needed.
- **Apple Silicon performance is OK but not great.** Some SAM ops fall back to CPU on MPS. Plan for slower iterations on Apple Silicon.

---

## Resources

- **Web demo (try without installing):** https://sam2.metademolab.com/
- **SAM 2 repo:** https://github.com/facebookresearch/sam2
- **SAM 3 / SAM 3.1 repo (SAM License):** https://github.com/facebookresearch/sam3
- **Original SAM repo:** https://github.com/facebookresearch/segment-anything
- **ComfyUI SAM nodes:** https://github.com/storyicon/comfyui_segment_anything (last commit March 2024)
- **Grounded-SAM (text-prompted):** https://github.com/IDEA-Research/Grounded-Segment-Anything
