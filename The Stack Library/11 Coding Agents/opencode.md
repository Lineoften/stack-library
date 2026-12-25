---
id: ATL045
type: Tool
title: "opencode"
description: "A coding agent that ships as a native desktop app. Download from opencode.ai/download, double-click, sign in (or use local mode), pick a model, start typing. No terminal. No VS Code. No Docker. The agent reads files, edits them, runs commands, and shows you the work in a regular app window."
resource: https://opencode.ai
name: opencode
homepage: https://opencode.ai
repo: https://github.com/anomalyco/opencode
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your LLM backend)
ram: low for the app itself; model-dependent
difficulty: 1
interface: Native desktop app + terminal CLI + IDE extensions
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-12-24
tags: [coding, agent, desktop-app, no-terminal, multi-interface, lsp, sst]
---

# opencode

> **What it is.** A coding agent that ships as a **native desktop app**. Download from opencode.ai/download, double-click, sign in (or use local mode), pick a model, start typing. No terminal. No VS Code. No Docker. The agent reads files, edits them, runs commands, and shows you the work in a regular app window.

> **Why it exists.** Every other open-source coding agent forces you into a terminal (Aider, Pi, gptme), an editor sidebar (Cline, Continue), or a Docker container (OpenHands). opencode is the only one that ships a polished standalone application. For people who do not live in a terminal, this is the difference between "I have to learn another shell tool" and "I have a new app to open." It also has CLI and IDE-extension modes for people who do want those, but the desktop app is the headline.

---

## What it does for a business

**Use it for.** Everyday coding work in an ordinary desktop app: bug fixes, refactors and new features, with several conversations open at once.

**What it saves.** Free (MIT). It can use a subscription you already hold, so you do not need another set of keys.

**Your files.** Pointed at a local model through Ollama it makes no cloud calls. With a hosted model, your code goes to that provider.

---

## Stop here if...

- You specifically want a terminal-only workflow. Use [[Aider]] - it is more mature for that style. (Aider: not tested by Line of Ten yet)
- You want it embedded inside VS Code as a side panel. Use [[Cline]] - that is exactly what it does.
- You want the agent in a Docker sandbox with browser tools. Use [[OpenHands]].

For anything else, especially "I want a coding agent in a normal app window," this is the right tool.

---

## Try it in 60 seconds

> **Checked 2026-12-24.** The repo is `anomalyco/opencode` (the old `sst/opencode` URL redirects); not archived, licence MIT, about 236K stars (per https://github.com/anomalyco/opencode, checked 2026-12-24). `opencode.ai/download` redirects to https://opencode.ai/product. The README still labels the desktop app BETA. The latest release is v2.6.7, 22 December 2026 (per https://github.com/anomalyco/opencode/releases); `@opencode/cli` on npm is 2.6.7 and the older `opencode-ai` package is at 1.19.6 (per https://www.npmjs.com/package/@opencode/cli and https://www.npmjs.com/package/opencode-ai, checked 2026-12-24). The Homebrew cask `opencode-desktop` is also 2.6.7 (per https://formulae.brew.sh/cask/opencode-desktop, checked 2026-12-24). The homepage now says 200+ providers via Models.dev and lists a mobile app (iPhone via TestFlight). Licence still MIT.

1. Go to **https://opencode.ai/download**
2. Download the macOS / Windows / Linux app for your platform
3. Open the downloaded file, drag to Applications (Mac) or run the installer (Win/Linux)
4. Launch opencode
5. In the app, pick a model provider (Ollama if you want local; or sign in with GitHub Copilot / ChatGPT Pro / Anthropic / etc.)
6. Type a prompt: *"Open this folder and tell me what is in it."* Approve the file-read action. Done.

No commands, no config files, no setup wizard. The app handles everything.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS (desktop app - recommended)

1. Download `opencode-desktop-mac-arm64.dmg` (Apple Silicon) or `opencode-desktop-mac-x64.dmg` (Intel) from https://opencode.ai/download, or `brew install --cask opencode-desktop`
2. Open the .dmg, drag opencode to Applications
3. Launch from Applications
4. First-run: pick a model provider. For fully local, choose **Ollama** and confirm `http://localhost:11434` is reachable.

That is it. No Homebrew, no npm, no terminal.

### Windows (desktop app)

1. Download the Windows installer (`opencode-desktop-win-x64.exe`) from https://opencode.ai/download
2. Run it
3. Launch from Start menu

### Linux (desktop app)

1. Download the AppImage / deb / rpm from https://opencode.ai/download
2. Run AppImage (`chmod +x` first) or install the package

### Terminal CLI (optional, if you also want it from a shell)

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

Or via npm (the package name changed for v2; `opencode-ai` is the v1 line):

```bash
npm install -g @opencode/cli@latest
```

Or `brew install anomalyco/tap/opencode-v2` (the README's recommended tap). There is also an official `brew install opencode` formula, which the README says is updated less often, and `mise use -g opencode` on any OS (per https://github.com/anomalyco/opencode, checked 2026-12-24). The install script puts opencode in `$HOME/.opencode/bin`.

Then `opencode` from any terminal.

### IDE extensions (optional)

opencode also has VS Code and JetBrains extensions for people who want it embedded in their editor. Install from the respective marketplace by searching "opencode."

---

## First commands that prove it works

In the desktop app, there are no "commands" - you type natural-language prompts and click Approve when the agent wants to do something. A useful first prompt:

```
Open the current folder, summarize what is in it, and suggest three things you could help me with.
```

If you went the CLI route, the equivalent is just running `opencode` in a project directory:

```bash
cd ~/some/project
opencode
```

A terminal session opens with the same agent behavior the desktop app has.

---

## What you can build

- Coding work in a normal app window: refactors, bug fixes, new features, full small projects
- Multi-session workflows: keep different conversations open in different windows
- Local-only AI development: the app pointed at Ollama means zero cloud calls
- Using your existing Copilot or ChatGPT Pro subscription via the account-passthrough feature (no separate API keys)
- LSP-aware refactors: the agent reads symbols, definitions, references via Language Server Protocol - more accurate than pattern-matching tools

---

## Line of Ten verdict

`in-production`. Tested hands-on. The desktop app is **the answer** for "I want agentic AI in a regular app window without VS Code or Docker."

What matters:
- This is the only entry in the entire Stack Library that delivers a native, double-click-to-open coding agent. Aider needs terminal. Cline needs VS Code. OpenHands needs Docker. Pi needs terminal. opencode-desktop just opens.
- The star count (about 236K on 2026-12-24) reflects the broader popularity, but the practical reason to pick it is the app. Treat the LSP integration, multi-interface support, and Models.dev provider list as bonuses on top of the headline UX.
- It works well with a local model served by [[01 Local LLM Runtimes/LM Studio|LM Studio]] or [[01 Local LLM Runtimes/Ollama|Ollama]], which keeps your code on your computer. Pointed at a local model, it gives the same privacy story as Pi, with a much better UX.
- It needs little else: LM Studio or Ollama for inference, a local model such as Gemma 4, and the file system for the project. No additional dependencies.

Trade-offs (honest):
- App quality varies by platform; check release notes for your OS
- Auto-update behavior is opinionated; some installs may notify you about new versions you did not ask about
- Model quality is still the ceiling - a weak model in opencode is still a weak agent

---

## Pairs with

- [[01 Local LLM Runtimes/LM Studio|LM Studio]] - a local model server for opencode
- [[01 Local LLM Runtimes/Ollama|Ollama]] - the local model backend that makes opencode-desktop fully local
- [[Aider]] / [[Cline]] / [[OpenHands]] - other coding agents in this category; opencode is the desktop-app slot among them

---

## Closest alternatives

- **[[Aider]]** - mature terminal-first agent, for people who live in the shell (not tested by Line of Ten yet).
- **[[Cline]]** - VS Code-integrated. Pick if you live in VS Code.
- **[[OpenHands]]** - Docker-sandboxed, browser-capable, more autonomous. Pick if you want max autonomy.
- **Pi** - terminal agent with extensibility focus. (See [[Pi]].)
- **Cursor (cloud, paid, closed source)** - the proprietary desktop coding agent that opencode is the open answer to.

---

## Gotchas

- **Download the right architecture.** Apple Silicon Macs want the arm64 build, not x64.
- **First launch may need Gatekeeper override** on macOS (right-click -> Open the first time if it complains about unidentified developer).
- **Model setup is in-app, not terminal.** If you do not see your Ollama models, check that Ollama is running (`ollama list` from a terminal) and that the app's provider settings point at `http://localhost:11434`.
- **Account passthrough features (Copilot, ChatGPT Pro) require login** in the app. Skip these if you want fully local; pick Ollama as the only provider.
- **The desktop app and CLI share config** in some setups but not all. Stick with one mode while learning.

---

## Resources

- **Homepage and download:** https://opencode.ai (the download button is the right answer to "where is the app")
- **Repo:** https://github.com/anomalyco/opencode
- **Install script (CLI route):** https://opencode.ai/v2/install
- **Docs:** https://opencode.ai/docs (or via the homepage)
