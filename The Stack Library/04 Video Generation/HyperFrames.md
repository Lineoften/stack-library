---
id: ATL113
type: Tool
title: "HyperFrames"
description: "HeyGen's open-source framework that turns an HTML page with seekable animation into a deterministic MP4, built so coding agents can write the video."
resource: https://github.com/heygen-com/hyperframes
name: HyperFrames
homepage: https://hyperframes.heygen.com
repo: https://github.com/heygen-com/hyperframes
license: "Apache-2.0 (framework and CLI); the hosted Studio and cloud rendering are HeyGen services"
platforms: [macOS, Windows, Linux]
needs-gpu: false (renders in headless Chrome; WebGL scenes use whatever GPU Chrome can reach)
ram: not published by the project; each extra render worker starts its own copy of Chrome
difficulty: 3
interface: CLI (npx) + browser preview; agent skills for coding agents
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [video, html-to-video, motion-graphics, rendering, agents, deterministic]
---

# HyperFrames

> **What it is.** HeyGen's open-source framework that turns an HTML page with seekable animation into a deterministic MP4, built so coding agents can write the video.

> **Why it exists.** Motion graphics usually mean After Effects or a React project in Remotion. HyperFrames bets on plain HTML instead. A video is an `index.html` with data attributes for timing and tracks, animated with GSAP, CSS, Lottie, Three.js, Anime.js or the Web Animations API. The renderer seeks each frame in headless Chrome and encodes with FFmpeg, so the same input gives the same video (per https://github.com/heygen-com/hyperframes, checked 2026-12-24). Coding agents already write HTML, so it ships agent skills for Claude Code, Codex, Cursor, Gemini CLI and others.

This is not a generative video model. It does not make footage from a prompt. It renders what the HTML describes. It sits in this category because it is how many people now make explainer films, captions, charts and titles with an AI agent.

---

## What it does for a business

**Use it for.** Explainer films, product demos, animated charts, captions and title cards, written as HTML by you or by a coding agent and rendered on your own computer. Brand-consistent templates you can re-render with new words or numbers. Changelog and walkthrough videos from a script.

**What it saves.** Apache 2.0, with no per-render fee and no commercial-use threshold (per the README). It replaces hand-built screenshot loops: measured by Onticpost on an Apple M4 Pro with 48 GB, HyperFrames 0.9.6 rendered a 63-second, 1280 by 720 film in a median 14 seconds, against 88 seconds for a Playwright screenshot loop, with near-identical output (per https://onticpost.com/hyperframes-vs-playwright-render-speed/, checked 2026-12-24).

**Your files.** CLI renders run on your computer. HeyGen also offers a browser Studio, a desktop Studio app, cloud rendering and sharing; those need a HeyGen sign-in. The CLI sends anonymous usage telemetry by default. Turn it off with `npx hyperframes telemetry disable`, `HYPERFRAMES_NO_TELEMETRY=1` or `DO_NOT_TRACK=1` (per https://hyperframes.heygen.com/privacy, checked 2026-12-24).

---

## Stop here if…

- You want footage generated from a text prompt. Use [[LTX Desktop]], or [[LTX-2]] or [[Wan2.2]] (not tested by Line of Ten yet).
- You do not want to touch HTML, CSS or JavaScript and do not use a coding agent. A timeline editor will suit you better.
- You need to edit long camera footage by hand. HyperFrames is built for compositions written as code.

---

## Try it in 60 seconds

Needs Node.js 22.19 or newer and FFmpeg (per the README).

```bash
npx hyperframes init my-video
cd my-video
npx hyperframes preview      # live preview in the browser
npx hyperframes render       # render to MP4
```

The latest release is v0.10.69, 24 December 2026, and it releases several times a week (per https://github.com/heygen-com/hyperframes/releases and https://registry.npmjs.org/hyperframes, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install node ffmpeg
npx hyperframes init my-video
```

### Windows

Install Node.js 22.19 or newer from https://nodejs.org and FFmpeg (see [[ffmpeg]]), then run the same `npx hyperframes` commands. Not tested by Line of Ten on Windows.

### Linux

Install Node.js 22.19 or newer and FFmpeg from your package manager, then run the same `npx hyperframes` commands. Not tested by Line of Ten on Linux.

### With a coding agent

```bash
npx skills add heygen-com/hyperframes     # pick "Core Skills" in the picker
# or, with no picker:
npx hyperframes skills update
```

The skills teach an agent to plan the video, write valid HTML, add media, lint, preview and render. `npx hyperframes init` also adds the core skills when they are missing. Set `HYPERFRAMES_SKIP_SKILLS=1` if you do not want it to write into your agent's skill folder.

---

## First commands that prove it works

```bash
npx hyperframes init demo
cd demo
npx hyperframes render -o demo.mp4
```

Success is an MP4 that plays the scaffold's animation. Render it twice: the two files should be byte-identical. Add a block from the catalog to see the component library:

```bash
npx hyperframes add data-chart            # animated chart
```

---

## What you can build

- Explainer and faceless videos from a script and a voiceover
- Animated charts, chart races and map animations from your own data
- Caption tracks and title cards over your footage
- Product demos and launch videos from a web page or screen recording
- A rendering step in an automated pipeline, since the same input always gives the same file

---

## Line of Ten verdict

Tested, not yet in production. We tested the CLI on an Apple M4 Pro with 48 GB and we recommend it for motion graphics written as code. It installs with `npx` and nothing global, and it is deterministic: repeated renders of the same composition came out byte-identical, including GPU-drawn WebGL scenes of fire, water and fluid.

Know the cost model. A scene where every frame is a pure function of time renders in parallel and fast. A stateful scene, such as a fluid simulation, must either precompute at load or replay from the start in each worker, and then extra workers stop helping. The built-in `check` cannot see pixels drawn on a canvas, so look at real frames before you trust a WebGL render.

It suits people who make explainers or branded clips with a coding agent and want the same result every time.

---

## Pairs with

- [[ffmpeg]] - HyperFrames encodes with it; use it to trim, join and re-encode the output
- [[Claude Code]], [[Codex CLI]] and [[opencode]] - coding agents that can write the HTML with the HyperFrames skills
- [[Kokoro]], [[Qwen3-TTS]] or [[Orpheus]] - a local voiceover to lay under the film
- [[whisper.cpp]] - word timings for captions
- [[LTX Desktop]] - generated clips to drop into a composition

---

## Closest alternatives

- **Remotion** - The React-based tool that inspired it. More mature cloud rendering, but under the source-available Remotion License. [Homepage](https://www.remotion.dev)
- **Playwright screenshot loop** - Write the frame loop yourself. Slower, and more code to keep. [Homepage](https://playwright.dev)
- **Motion Canvas** - Code-first animation in TypeScript, MIT. [Homepage](https://motion-canvas.io)

---

## Gotchas

- **Network at render time.** The scaffold and README examples load GSAP from cdn.jsdelivr.net. Keep libraries and fonts in the project folder if you need offline renders.
- **Telemetry is on by default.** Opt out as above.
- **Canvas is invisible to `check`.** Its motion and contrast checks miss anything drawn on a `<canvas>`.
- **Stateful scenes do not parallelise.** Precompute at load, or expect one worker.
- **Fast-moving project.** Several releases a week. Pin a version (`npx hyperframes@<version>`) for repeatable builds.
- **Hosted extras need an account.** Studio, sharing and cloud render use a HeyGen sign-in. The CLI does not.

---

## Resources

- **Homepage and docs:** https://hyperframes.heygen.com
- **Repo:** https://github.com/heygen-com/hyperframes
- **Package:** https://www.npmjs.com/package/hyperframes
- **Privacy and telemetry:** https://hyperframes.heygen.com/privacy
- **Speed test:** https://onticpost.com/hyperframes-vs-playwright-render-speed/
