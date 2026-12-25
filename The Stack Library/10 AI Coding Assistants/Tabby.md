---
id: ATL092
type: Tool
title: "Tabby"
description: "A self-hosted coding assistant server that gives your editor code completion and chat from models running on your own computer or your team's GPU box."
resource: https://github.com/TabbyML/tabby
name: Tabby
homepage: https://www.tabbyml.com
repo: https://github.com/TabbyML/tabby
license: Apache 2.0 (everything outside ee/); ee/ folder under the proprietary Tabby Enterprise licence
platforms: [macOS, Windows, Linux]
needs-gpu: optional (CPU works for small models; CUDA, Apple Silicon Metal or Vulkan recommended)
ram: 8GB minimum for the 1B to 1.5B quick-start models, 16GB+ comfortable
difficulty: 3
interface: Server + web UI + IDE extensions (VS Code, JetBrains, Vim/Neovim)
status: archived
first-added: 2026-11-11
last-reviewed: 2026-12-24
tags: [archived, coding-assistant, code-completion, self-hosted, ide, copilot-alternative]
---

# Tabby

> **Archived. No longer maintained.** TabbyML archived the Tabby repository on 9 December 2026, so it is now read-only and gets no fixes (per https://api.github.com/repos/TabbyML/tabby and https://github.com/TabbyML/tabby, checked 2026-12-24). This card is kept for reference. It is no longer a pick. For a maintained way to get AI help with code on your own computer, see [[11 Coding Agents/_ Overview|Coding Agents]].

**Status.** Archived (was on-radar). Not tested by Line of Ten.

> **What it is.** A self-hosted coding assistant server that gives your editor code completion and chat from models running on your own computer or your team's GPU box.

> **Why it exists.** Hosted coding assistants send your code to someone else's servers, which rules them out for many companies and for anyone working on private code. TabbyML built Tabby as a self-contained server, written in Rust, that serves a completion model and a chat model, indexes your repositories for context, and talks to editor extensions. It is for individuals who want completion without a cloud account, and for small teams who want one shared assistant on their own hardware with a web admin panel.

---

## What it does for a business

**Use it for.** It was built for code completion and chat inside your editor, for one developer or a whole team on a shared machine. Now that it is archived, do not start new work on it.

**What it saves.** Replaces a per-developer assistant subscription with one self-hosted server (Apache 2.0, apart from an enterprise folder under a separate licence).

**Your files.** Your code never leaves your own computer or server. That is the point: hosted assistants send your code to someone else.

---

## Stop here if…

- You want a maintained tool. The repository was archived on 9 December 2026. The last tagged release is v0.32.0, published on 2026-01-25 (UTC), and the last push was on 2026-06-30. No further fixes, including security fixes, are coming.
- You need a strictly open-source build for production team features. Code under `ee/` (the web server, admin UI and database crates) carries the Tabby Enterprise licence, which only allows production use with a paid subscription; development and testing are allowed without one.
- You want an agent that edits files and runs commands. Tabby is completion and chat; for agents see the [[11 Coding Agents/_ Overview|Coding Agents]] section.
- You are on an Intel Mac and expect GPU speed. The macOS guide targets Apple Silicon with Metal.

---

## Try it in 60 seconds

For reference only: the project is archived and gets no fixes.

On an Apple Silicon Mac, install with Homebrew and start the server with the two small models from the official quick start. Open http://localhost:8080 when it is up.

```bash
brew install tabbyml/tabby/tabby
tabby serve --device metal --model StarCoder-1B --chat-model Qwen2-1.5B-Instruct
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install tabbyml/tabby/tabby
tabby serve --device metal --model StarCoder-1B --chat-model Qwen2-1.5B-Instruct
```

The official guide targets Apple M1/M2 with `--device metal` and says that compute is "likely to be sufficient only for individual usage". For a shared team server it recommends Docker on a CUDA or ROCm machine. The default port is 8080; change it with `--port`.

### Windows

Download the release zip from https://github.com/TabbyML/tabby/releases: `tabby_x86_64-windows-msvc.zip` for CPU, or `tabby_x86_64-windows-msvc-cuda117.zip` for an NVIDIA GPU (CUDA 11 or higher, check with `nvcc --version`). Unzip, go to the `dist` folder, open PowerShell as administrator next to `tabby.exe`, then:

```powershell
# CPU only
.\tabby.exe serve --model StarCoder-1B --chat-model Qwen2-1.5B-Instruct

# NVIDIA GPU
.\tabby.exe serve --model StarCoder-1B --chat-model Qwen2-1.5B-Instruct --device cuda
```

The docs also have a WSL2 page.

### Linux

Download the zip for your hardware from the releases page: `tabby_x86_64-manylinux2014.zip` (CPU), `tabby_x86_64-manylinux2014-cuda117.zip` (NVIDIA) or `tabby_x86_64-manylinux2014-vulkan.zip` (other GPUs). Unzip, then:

```bash
chmod +x tabby llama-server

# CPU only
./tabby serve --model StarCoder-1B --chat-model Qwen2-1.5B-Instruct

# GPU, where DEVICE is cuda or vulkan
./tabby serve --model StarCoder-1B --chat-model Qwen2-1.5B-Instruct --device $DEVICE
```

CUDA builds need the CUDA toolkit (`sudo apt install nvidia-cuda-toolkit` on Ubuntu); Vulkan builds need `sudo apt install libvulkan1`.

Docker with an NVIDIA GPU needs the NVIDIA Container Toolkit:

```bash
docker run -d \
  --name tabby \
  --gpus all \
  -p 8080:8080 \
  -v $HOME/.tabby:/data \
  registry.tabbyml.com/tabbyml/tabby \
    serve \
    --model StarCoder-1B \
    --chat-model Qwen2-1.5B-Instruct \
    --device cuda
```

---

## First commands that prove it works

```bash
# start the server (first run downloads both models)
tabby serve --device metal --model StarCoder-1B --chat-model Qwen2-1.5B-Instruct

# in a browser
# http://localhost:8080
```

Success looks like the server logging that it is listening on port 8080, and the web page asking you to create the first admin account. From the web UI you copy a token, install the Tabby extension in VS Code, a JetBrains IDE or Vim/Neovim, point it at `http://localhost:8080`, and grey completion text starts appearing as you type.

---

## What you can build

- A private code completion setup on a laptop, with no cloud account and no code leaving the machine
- One shared assistant for a small team on a single GPU server, with users managed from the web UI
- Completion and chat that know your own repositories, through Tabby's repository indexing
- A teaching lab where every student's editor points at one classroom server

---

## Line of Ten verdict

Not tested by Line of Ten, and now archived. Do not start new work on Tabby. TabbyML archived the repository on 9 December 2026, after almost a year without a stable release, so it will get no further fixes.

If you already run it, it will keep working as it is, but plan a move. For AI help with code on your own computer, see the [[11 Coding Agents/_ Overview|Coding Agents]] category: [[11 Coding Agents/Cline|Cline]] and [[11 Coding Agents/Kilo Code|Kilo Code]] work inside VS Code (Kilo Code: not tested by Line of Ten yet), and [[11 Coding Agents/opencode|opencode]] runs as a desktop app. The `ee/` licence split also meant the team features were never open source for production use.

---

## Pairs with

- [[16 Supporting Tools/VS Code|VS Code]] - the most common editor for the Tabby extension
- [[16 Supporting Tools/Docker|Docker]] - the recommended way to host a shared team server
- [[11 Coding Agents/Cline|Cline]] - an agent for multi-file changes, alongside Tabby's inline completion
- [[11 Coding Agents/Aider|Aider]] - terminal agent for repo-wide edits, while Tabby handles completion in the editor

---

## Closest alternatives

- **Cline** - VS Code agent rather than a completion server; works with local models. See [[11 Coding Agents/Cline|Cline]].
- **Kilo Code** - VS Code agent with local model support. See [[11 Coding Agents/Kilo Code|Kilo Code]].
- **Refact.ai** - another self-hostable completion and chat server. [Homepage](https://github.com/smallcloudai/refact)

---

## Gotchas

- **Two licences in one repo.** The top-level LICENSE applies Apache 2.0 to everything outside `ee/`; `ee/LICENSE` is the Tabby Enterprise licence. Read both before building a product or running it for a team.
- **Archived.** The repository is read-only since 9 December 2026. Issues and pull requests are closed to new activity, and the `nightly` tag at the top of the releases page dates from 2023.
- **The Windows and Linux CUDA zips are named for CUDA 11.7.** The docs ask for CUDA 11 or higher; mismatched drivers are the usual cause of a GPU not being used.
- **Small default models.** The quick-start models are 1B to 1.5B parameters, chosen to run anywhere. Larger models from the Tabby model registry need more memory.
- **Port 8080 is a common default** for other local tools; use `--port` if something else already holds it.

---

## Resources

- **Homepage:** https://www.tabbyml.com
- **Docs:** https://tabby.tabbyml.com/docs/
- **Install guides:** https://tabby.tabbyml.com/docs/quick-start/installation/docker/
- **Repo:** https://github.com/TabbyML/tabby
- **Releases:** https://github.com/TabbyML/tabby/releases
- **Licences:** https://github.com/TabbyML/tabby/blob/main/LICENSE and https://github.com/TabbyML/tabby/blob/main/ee/LICENSE
- **Community:** GitHub issues and discussions on the repo
