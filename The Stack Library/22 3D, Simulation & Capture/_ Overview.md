---
id: ATL151
type: Category Overview
title: "3D, Simulation & Capture - Overview"
description: "Free, open-source desktop tools that sit beside the AI tools: 3D scenes and renders, physics simulation, and screen and camera recording."
category: 3D, Simulation & Capture
tier: Situational
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [overview, 3d, rendering, simulation, robotics, recording, open-source]
---

# 22 3D, Simulation & Capture - overview

Not AI tools themselves, but the free desktop tools that AI work keeps needing. All three on these cards are open source and run on your own computer.

---

## The problem this category solves

AI tools make text, images and video. Around them sit jobs they do not do well on their own:

- **3D scenes and renders.** A product shot, a 3D logo, a clean background or a B-roll clip you control down to the light. An image model guesses; a 3D tool lets you place every object and render it again tomorrow exactly the same.
- **Physics simulation.** Testing a robot, a walking character or an agent's actions in a world with real gravity and contact, before anything is built.
- **Screen and camera recording.** Capturing a demo, a tutorial or a talking-head take, with the screen and the camera in one file.

---

## The field in 2026

**[[Blender]] is the open 3D tool.** Modelling, lighting, rendering, animation and video editing in one free app, scriptable in Python. Version 5.3.1 is current (per https://download.blender.org/release/Blender5.3/, checked 2026-12-24). It also takes meshes from the tools in [[17 Image-to-3D Generation/_ Overview|17 Image-to-3D Generation]], such as [[TRELLIS]], and turns them into finished renders.

**[[MuJoCo]] is the open physics engine for robots.** Google DeepMind's simulator, Apache 2.0, installs with one `pip` command and runs fast on an ordinary computer. Version 4.0.0 (6 November 2026) split it into a core package and a new MuJoCo Studio app, and 4.2.0 is current (per https://mujoco.readthedocs.io/en/stable/changelog.html and https://mujoco.readthedocs.io/en/stable/python.html, checked 2026-12-24).

**[[OBS Studio]] is the open recorder.** Free, GPL, on Windows, Mac and Linux. It records the screen, cameras and microphones as layered scenes, and streams live.

---

## Start here

- **Need a 3D render, a product shot or a 3D logo?** Use [[Blender]].
- **Need to simulate a robot or test movement with real physics?** Use [[MuJoCo]].
- **Need to record your screen, a camera, or both?** Use [[OBS Studio]].
- **Need to cut or convert the recordings afterwards?** Use [[ffmpeg]].

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Blender]] | 3 | Mac (Apple Silicon) / Win / Linux | GPL-2.0-or-later | **Yes - in-production** | The free 3D studio. Script it in Python for repeatable renders. |
| [[MuJoCo]] | 3 | Mac (Apple Silicon) / Win (x86-64) / Linux | Apache 2.0 | **Yes - tested** | Fast robot physics from one `pip install`. |
| [[OBS Studio]] | 2 | Mac / Win / Linux | GPL-2.0-or-later | **Yes - in-production** | The free standard for screen and camera recording. |

---

## Field watch

- **Isaac Sim** - NVIDIA's robot simulator. Its README lists Windows 11 and Linux only, with NVIDIA GPUs (per https://github.com/isaac-sim/IsaacSim, checked 2026-12-24). Not a Mac tool.
- **MuJoCo Menagerie** - Google DeepMind's collection of ready robot models for MuJoCo. https://github.com/google-deepmind/mujoco_menagerie

---

## Last reviewed

2026-12-24 (facts and links checked against primary sources). Re-review by 2027-06-24.
