---
id: ATL153
type: Tool
title: "MuJoCo"
description: "Google DeepMind's open-source physics engine for robots and moving bodies, installed with one pip command."
resource: https://mujoco.org
name: MuJoCo
homepage: https://mujoco.org
repo: https://github.com/google-deepmind/mujoco
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: small; the Python package is about 53 MB, and memory grows with the model
difficulty: 3
interface: Python bindings + C library + MuJoCo Studio app
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [simulation, physics, robotics, python, open-source, mac-native]
---

# MuJoCo

> **What it is.** A fast physics engine for robots, characters and anything with joints and contact. MuJoCo stands for Multi-Joint dynamics with Contact. Google DeepMind maintains it as open source.

> **Why it exists.** Training or testing a robot in the real world is slow, costly and breaks hardware. MuJoCo simulates the physics accurately and many times faster than real time, so you can try thousands of movements on your own computer first. Robot makers and the community publish ready models for it.

---

## What it does for a business

**Use it for.** Testing how a robot model stands, walks or falls before you buy or build it. Making clear videos of robot movement for an article, a pitch or a class. Training or checking a control policy for a robot or an agent. Replaying motion-capture data on a robot model. All of it runs on your own computer.

**What it saves.** No licence fees, and no hardware to break. A cluster is not needed for small models: one laptop simulates hundreds of times faster than real time.

**Your files.** Everything runs locally. Models are plain XML files you can read and change.

---

## Stop here if…

- You want photoreal rendering. MuJoCo shows the physics clearly but plainly. Render the motion in [[Blender]] if it must look real.
- You are on an Intel Mac or Windows on Arm. Prebuilt binaries cover Linux (x86-64 and AArch64), Windows (x86-64 only) and macOS (arm64 only) (per https://github.com/google-deepmind/mujoco, checked 2026-12-24).
- You need NVIDIA's Isaac Sim with its RTX rendering. That runs on Windows 11 or Linux with an NVIDIA GPU, not on a Mac.

---

## Try it in 60 seconds

```bash
python3 -m venv .venv-mujoco
.venv-mujoco/bin/pip install mujoco
.venv-mujoco/bin/python -c "import mujoco; print(mujoco.__version__)"
```

The current release is 4.2.0, 16 December 2026, and it needs Python 3.11 or newer (per https://pypi.org/pypi/mujoco/json, checked 2026-12-24). The pip package ships no sample models. Get one from the repo's `model/` folder, for example `model/humanoid/humanoid.xml`.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
uv venv .venv-mujoco && uv pip install --python .venv-mujoco mujoco
# or: python3 -m venv .venv-mujoco && .venv-mujoco/bin/pip install mujoco
```

Apple Silicon only. To open the live viewer from your own script, run it with `mjpython` instead of `python` (see Gotchas).

### Windows

```powershell
py -m venv .venv-mujoco
.venv-mujoco\Scripts\pip install mujoco
```

x86-64 only.

### Linux

```bash
python3 -m venv .venv-mujoco
.venv-mujoco/bin/pip install mujoco
```

x86-64 and AArch64. On a server with no screen, `pip install mujoco-core` installs only the simulation bindings, which depend on numpy alone (per https://mujoco.readthedocs.io/en/stable/python.html, checked 2026-12-24).

Since 4.0.0, `mujoco` is a metapackage. It installs `mujoco-core`, `mujoco-studio` (MuJoCo Studio and Filament rendering) and the classic OpenGL viewer's dependencies.

---

## First commands that prove it works

```python
import mujoco

model = mujoco.MjModel.from_xml_path("humanoid.xml")
data = mujoco.MjData(model)
for _ in range(1000):
    mujoco.mj_step(model, data)
print("simulated", round(data.time, 2), "seconds")

# render one frame with no window
renderer = mujoco.Renderer(model, 480, 640)
renderer.update_scene(data)
image = renderer.render()      # a numpy array you can save as PNG
```

```bash
# open the standalone viewer with a model
.venv-mujoco/bin/python -m mujoco.viewer --mjcf=humanoid.xml
```

---

## What you can build

- Side-by-side videos of two robots under the same push, to show why one stays up
- Many copies of a model simulated at once, for testing or training
- Robot models from MuJoCo Menagerie (https://github.com/google-deepmind/mujoco_menagerie) running on your computer
- Motion-capture clips replayed on a humanoid model
- Frames exported for [[ffmpeg]] to turn into a video

---

## How fast it runs

On an Apple M4 Pro with 48 GB, with MuJoCo 3.13.0 from pip:

| Model | Method | Steps a second | Times real time |
|---|---|---|---|
| MuJoCo humanoid (falling, no control) | Python loop, 1 thread | 61,756 | 309 |
| MuJoCo humanoid | `rollout`, 10 threads, 40 copies | 602,702 | 3,014 |
| Unitree G1 (Menagerie) | 1 thread | 38,596 | 77 |
| Unitree G1 (Menagerie) | 10 threads, 40 copies | 357,134 | 714 |

Offscreen rendering of the humanoid ran at 187 frames a second at 640 by 480, with no window and no extra settings. Speed scaled almost in line with the 10 performance cores; the 4 efficiency cores added about 5 per cent.

---

## Line of Ten verdict

We tested it and we recommend it. It is the easiest serious physics engine to run on your own computer: one `pip install`, no compiler, and fast on a laptop. It suits anyone who wants to see how a robot or a moving body behaves before building it, and anyone making clear robot videos.

Advice from testing:

- **Robots with torque motors fall over on their own.** The Unitree G1 in Menagerie uses position servos and holds its pose. The Unitree H1 uses raw torque motors and collapses in under 2 seconds unless you add a controller. Check a model's actuators before you blame the physics.
- **Check that a model has a floor.** A model with no ground plane free-falls, and its speed figures mean nothing.
- **Use threads for many copies.** `mujoco.rollout` with one thread per performance core gave close to a tenfold speed-up.

---

## Pairs with

- [[Python with uv]] - a clean environment in seconds
- [[Blender]] - render the motion so it looks real
- [[ffmpeg]] - encode rendered frames to video
- [[Claude Code]] or [[opencode]] - write the simulation and rendering scripts

---

## Closest alternatives

- **Isaac Sim** - NVIDIA's simulator, with RTX rendering. Windows 11 or Linux, NVIDIA GPU (per https://github.com/isaac-sim/IsaacSim, checked 2026-12-24). [Homepage](https://developer.nvidia.com/isaac/sim)
- **MuJoCo Studio** - the new desktop app that ships with MuJoCo 4, for opening and inspecting models without code.

---

## Gotchas

- **The live viewer on macOS needs `mjpython`.** `mujoco.viewer.launch_passive` raises an error under plain `python` on macOS. Run your script with `mjpython script.py`; it is installed with the package (per https://mujoco.readthedocs.io/en/stable/python.html, checked 2026-12-24).
- **`mjpython` breaks if the folder path has a space.** Its first line points at the venv's Python by full path, and a space splits it, so you get "permission denied". Run it through Python instead: `.venv-mujoco/bin/python .venv-mujoco/bin/mjpython script.py`, or keep the venv in a path with no spaces.
- **Offscreen renders are capped by the model's framebuffer.** A 1280 by 720 render can fail with "Image height 720 > framebuffer height 480". Set `model.vis.global_.offwidth` and `offheight` to at least your render size before creating the `Renderer`.
- **Resetting to a keyframe rewinds the clock.** `mj_resetDataKeyframe` sets `data.time` back to 0, so a loop timed on `data.time` can restart or never end. Keep your own counter.
- **Version 4 changed the packages.** Guides written for 3.x still work for simulation, but `mujoco` is now a metapackage, and the changelog lists breaking changes in 4.0, 4.1 and 4.2.

---

## Resources

- **Homepage:** https://mujoco.org
- **Docs:** https://mujoco.readthedocs.io
- **Python docs:** https://mujoco.readthedocs.io/en/stable/python.html
- **Repo:** https://github.com/google-deepmind/mujoco
- **Changelog:** https://mujoco.readthedocs.io/en/stable/changelog.html
- **Robot models:** https://github.com/google-deepmind/mujoco_menagerie
