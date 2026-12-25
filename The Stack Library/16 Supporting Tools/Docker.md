---
id: ATL057
type: Tool
title: "Docker"
description: "A container runtime. Lets you run software (and its dependencies) in isolated, portable units called containers."
resource: https://www.docker.com
name: Docker
homepage: https://www.docker.com
repo: https://github.com/moby/moby
license: Engine - Apache 2.0; Desktop - proprietary
platforms: [macOS, Windows, Linux]
needs-gpu: false (but supports GPU passthrough)
ram: 4GB recommended for Docker Desktop overhead
difficulty: 2
interface: CLI + Desktop GUI
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [container, dependency, runtime, infrastructure]
---

# Docker

> **What it is.** A container runtime. Lets you run software (and its dependencies) in isolated, portable units called containers.

> **Why it exists.** Installing AI tools natively is often painful - Python versions, system libraries, GPU drivers all conflicting. Docker images package everything the tool needs. `docker run` and it works the same on every machine. For tools like [[02 LLM Chat UIs/Open WebUI|Open WebUI]], [[11 Coding Agents/OpenHands|OpenHands]], [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]] (server version), and many others in the Stack Library, Docker is the easiest install path - sometimes the only sane one.

---

## What it does for a business

**Use it for.** Running tools in sealed containers, so a new tool is installed in one step and cannot touch the rest of the computer.

**What it saves.** The engine is free (Apache 2.0). Docker Desktop is proprietary: free for businesses under 250 employees and 10 million dollars of annual revenue, paid above that. Colima is a free alternative on a Mac.

**Your files.** Containers keep a tool inside its own box. They are a way to limit what a tool can see, not a promise that nothing leaves.

---

## A note on Engine vs Desktop

There are two things to know:

- **Docker Engine** is the actual container runtime. **Open source (Apache 2.0)**.
- **Docker Desktop** is the GUI wrapper that bundles Engine + a Linux VM (Mac/Windows) + a UI. **Proprietary**, free for personal use, education, non-commercial open source and small businesses (fewer than 250 employees and less than $10 million annual revenue); larger organisations need a paid subscription.

On Linux, you only need Engine - install it with `apt install docker.io` and you're done, fully OSS.

On Mac and Windows, you need a Linux VM to run containers (because Linux is the kernel they run on). Docker Desktop is the easy answer; **OrbStack** (proprietary, paid for business) is the faster Mac alternative; **Colima** (OSS, free) is the pure-OSS Mac path.

---

## Stop here if…

- You won't use any tool that requires Docker - then skip it. But Open WebUI, OpenHands, and AnythingLLM all benefit from it.
- You're allergic to background services - Docker Desktop runs a VM. Use Colima or native Docker (Linux) for less overhead.

---

## Try it in 60 seconds

```bash
# macOS
brew install --cask docker
# launch Docker Desktop once to start the engine
docker run hello-world
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

**Docker Desktop (recommended for ease):**
```bash
brew install --cask docker
# or download from https://docker.com/products/docker-desktop
# launch Docker Desktop from Applications
```

**OrbStack (faster, paid for business):**
```bash
brew install --cask orbstack
```

**Colima + Docker CLI (fully OSS):**
```bash
brew install colima docker
colima start
```

### Windows

**Docker Desktop:**
```powershell
winget install Docker.DockerDesktop
# launch and configure to use WSL2 backend
```

Requires Windows 10 or 11 with WSL2 enabled.

### Linux

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install docker.io docker-compose
sudo systemctl enable --now docker

# add your user to the docker group (avoid sudo)
sudo usermod -aG docker $USER
# log out and back in for this to take effect

# verify
docker run hello-world
```

For NVIDIA GPU passthrough, also install `nvidia-container-toolkit`.

---

## First commands that prove it works

```bash
# verify Docker is running
docker version
docker ps

# run a test container (downloads tiny image and exits)
docker run hello-world

# run something useful - Open WebUI:
docker run -d -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --name open-webui \
  --restart always \
  ghcr.io/open-webui/open-webui:main

# now visit http://localhost:3000

# common commands
docker ps              # running containers
docker ps -a           # all containers (including stopped)
docker images          # images on disk
docker logs <name>     # see container logs
docker stop <name>     # stop a container
docker rm <name>       # remove a stopped container
docker rmi <image>     # remove an image
docker system prune    # clean up disk space
```

---

## What it enables

- [[02 LLM Chat UIs/Open WebUI|Open WebUI]] - the recommended install path
- [[11 Coding Agents/OpenHands|OpenHands]] - Docker is mandatory (sandboxed agent environment)
- [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]] - server version is Docker-based
- [[09 UI-UX Generation/OpenUI|OpenUI]] - Docker is the easiest path
- LibreChat, kotaemon, RAGFlow, n8n, and many others
- Running databases (Postgres, Redis) locally for testing
- Trying tools without polluting your system Python

---

## Line of Ten verdict

Worth installing on any computer that runs AI tools. The 30 minutes of setup pays back many times over in saved hours of "why won't this install."

For Mac users with a budget for tools, **OrbStack** is faster and slicker than Docker Desktop. Worth the cost. For everyone else, Docker Desktop's free tier is fine for personal use.

For pure OSS on Mac, **Colima** is the answer - same Docker CLI, no proprietary VM wrapper. Less polished UX but fully OSS. Use it where a computer must stay fully open source.

The disk-usage situation is real - Docker images accumulate. Run `docker system prune` monthly.

---

## Pairs with

- Many AI tools throughout the Stack Library - see "What it enables" above
- [[Git]] - for cloning Dockerfile-based projects
- [[VS Code]] - has a Docker extension for inspecting containers and images

---

## Closest alternatives

- **OrbStack (Mac)** - Faster, slicker, paid for business. [Homepage](https://orbstack.dev)
- **Colima (Mac)** - Fully OSS, less polished. [Homepage](https://github.com/abiosoft/colima)
- **Podman** - Daemon-less Docker alternative. Compatible CLI. Fully OSS. [Homepage](https://podman.io)
- **containerd** - Lower-level runtime Docker is built on. Rarely used directly.
- **Lima** - Linux VM on Mac, what Colima is built on. [Homepage](https://github.com/lima-vm/lima)

---

## Gotchas

- **Docker Desktop license:** free for personal use and small businesses (fewer than 250 employees and less than $10 million annual revenue). Larger orgs need a paid subscription. Source: https://docs.docker.com/subscription/desktop-license/
- **Disk space.** Docker images and volumes can eat tens of GB. `docker system prune -a` clears unused.
- **Memory allocation on Mac/Windows** is configurable in Docker Desktop preferences. Default is conservative - bump to 8GB+ if running multiple containers.
- **GPU passthrough on Mac:** not supported. GPU-accelerated containers need Linux or Windows.
- **GPU passthrough on Linux:** works with `nvidia-container-toolkit`. Add `--gpus all` to `docker run`.
- **Networking on Mac/Windows:** containers can't reach the host's `localhost` directly. Use `host.docker.internal` instead.
- **`docker.sock` mounted into a container** gives that container the ability to spawn sibling containers on your host - a real security consideration. Only do this for trusted images.

---

## Resources

- **Homepage:** https://www.docker.com
- **Docs:** https://docs.docker.com
- **Engine source:** https://github.com/moby/moby
- **Docker Hub (image registry):** https://hub.docker.com
- **GHCR (GitHub Container Registry, used by many AI tools):** https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry
