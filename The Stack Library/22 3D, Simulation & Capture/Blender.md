---
id: ATL152
type: Tool
title: "Blender"
description: "The free, open-source 3D studio: modelling, lighting, rendering and animation, scriptable in Python."
resource: https://www.blender.org
name: Blender
homepage: https://www.blender.org
repo: https://projects.blender.org/blender/blender
license: GPL-2.0-or-later
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: not stated here; see https://www.blender.org/download/requirements/
difficulty: 3
interface: Desktop app + Python (bpy) + command line
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [3d, rendering, cycles, python, open-source, b-roll]
---

# Blender

> **What it is.** The free, open-source 3D studio. You model, light, texture, animate and render in one app, and you can drive all of it from Python.

> **Why it exists.** 3D software used to cost thousands a seat. The Blender Foundation makes a full production tool that anyone can use for any purpose, under the GNU GPL. It has grown into the default 3D tool for independent studios.

---

## What it does for a business

**Use it for.** Product shots and mockups without a photo shoot. A 3D version of your logo for a site header or an intro. Clean, controlled B-roll clips and backgrounds for videos. Finishing a rough mesh from an image-to-3D model into a usable render. Because a Python script can build the whole scene, you can render the same shot again in a new colour or size in minutes.

**What it saves.** No licence fee, for any number of seats or any commercial work. A scripted scene replaces a reshoot.

**Your files.** Everything runs and renders on your computer. Nothing is uploaded unless you add an online add-on yourself.

---

## Stop here if…

- You want an AI to make a 3D object from a picture. Start with [[TRELLIS]] (not tested by Line of Ten yet) or another tool in [[17 Image-to-3D Generation/_ Overview|17 Image-to-3D Generation]], then bring the mesh here.
- You are on an Intel Mac. Blender 5.3 ships for Apple Silicon Macs only (per https://download.blender.org/release/Blender5.3/, checked 2026-12-24).
- You need a quick 2D graphic. Blender is a deep tool and takes time to learn.

---

## Try it in 60 seconds

```bash
# macOS
brew install --cask blender
/Applications/Blender.app/Contents/MacOS/Blender --version
```

Then open Blender, press F12 on the default scene, and you have your first render.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install --cask blender
# or download blender-5.3.1-macos-arm64.dmg from https://www.blender.org/download/
```

The Homebrew cask is version 5.3.1 and needs macOS 13 or newer (per https://formulae.brew.sh/api/cask/blender.json, checked 2026-12-24). Cycles renders on the Apple GPU through Metal.

### Windows

```powershell
winget install BlenderFoundation.Blender
# or download the .msi (x64 or arm64) from https://www.blender.org/download/
```

### Linux

```bash
flatpak install flathub org.blender.Blender
# or download blender-5.3.1-linux-x64.tar.xz from https://www.blender.org/download/
```

Release files per https://download.blender.org/release/Blender5.3/; the winget package per https://github.com/microsoft/winget-pkgs/tree/master/manifests/b/BlenderFoundation/Blender; the Flathub app per https://flathub.org/apps/org.blender.Blender, all checked 2026-12-24.

---

## First commands that prove it works

```bash
# print the version (on macOS the binary is inside the app)
blender --version

# run a Python script with no window
blender -b -P make_scene.py

# render frame 1 of a saved file to render_0001.png beside it
blender -b scene.blend -o //render_ -f 1
```

`-b` runs Blender in the background, `-P` runs a Python script, `-o` sets the output path and `-f` renders one frame (per https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html, checked 2026-12-24). `//` means the folder of the .blend file.

---

## What you can build

- A 3D logo, rendered as stills and a looping turntable, from your SVG
- Product shots on a clean studio background, in every colour, from one script
- B-roll and background plates for videos
- Finished renders of meshes made by [[TRELLIS]] or [[Hunyuan3D-2 mini]]
- Render frames that [[ffmpeg]] turns into a video file

---

## Line of Ten verdict

We tested it and we recommend it. It is free, complete, and the renders from Cycles look real when the light is right. It suits anyone who needs repeatable renders: product shots, logos and video B-roll. The learning curve is steep if you only click through the interface.

Advice from testing:

- **Script the scene in Python and run it in the background.** It is repeatable, and it avoids clicking through a deep interface. Some `bpy.ops` commands behave differently in the window than in background mode, so test the script the way you will run it.
- **Do not trust an operator's "FINISHED".** An operator can report success and change nothing. Check the geometry or the file afterwards, or use the data API (`bpy.data`) instead.
- **Light first.** Good shape and good light do more for realism than any material trick.
- **Start with a small test frame.** Raise samples and resolution only when the test shows a need.

---

## Pairs with

- [[ffmpeg]] - turn rendered frames into a video, or cut the result
- [[TRELLIS]], [[Hunyuan3D-2 mini]], [[Stable Fast 3D]] - make a first mesh from an image
- [[Claude Code]] or [[opencode]] - write and fix the Python scene scripts
- [[MuJoCo]] - simulate the physics, then render the motion in Blender

---

## Closest alternatives

- **Commercial 3D suites** such as Cinema 4D, Maya and 3ds Max - paid, closed source.
- **Image-to-3D models** - fast first drafts, not finished scenes. See [[17 Image-to-3D Generation/_ Overview|17 Image-to-3D Generation]].

---

## Gotchas

- **Video needs even sizes.** H.264 output fails if the width or height is an odd number of pixels. Round both down to even.
- **Check transparency on the object, not the middle of the frame.** A logo with a hole in the centre is meant to be transparent there.
- **Check the render finished before you call it done.** A background render can still be running when you look.
- **Waiting on a render from a script.** `pgrep -f` can match the shell running the command itself. Wait on the render's process id instead.
- **GPU rendering needs setting.** Go to Preferences, System, Compute Device and pick your GPU type (CUDA or OptiX for NVIDIA, HIP for AMD, oneAPI for Intel, Metal for Apple), then set the scene's device to GPU (per https://docs.blender.org/manual/en/latest/render/cycles/gpu_rendering.html, checked 2026-12-24).

---

## Resources

- **Homepage:** https://www.blender.org
- **Download:** https://www.blender.org/download/
- **Manual:** https://docs.blender.org/manual/en/latest/
- **Python API:** https://docs.blender.org/api/current/
- **Source:** https://projects.blender.org/blender/blender
- **Licence:** https://www.blender.org/about/license/
