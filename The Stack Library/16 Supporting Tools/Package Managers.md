---
id: ATL060
type: Tool
title: "Package Managers (Homebrew + winget + apt)"
description: "Homebrew, winget, and apt - the system package managers every other install in the Stack Library assumes."
resource: https://brew.sh
name: Package Managers (Homebrew + winget + apt)
homepage: https://brew.sh / https://learn.microsoft.com/windows/package-manager/ / https://wiki.debian.org/Apt
license: Homebrew - BSD; winget - MIT; apt - GPL
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: minimal
difficulty: 1
interface: CLI
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [installer, foundation, universal-dependency]
---

# Package Managers (Homebrew + winget + apt)

> **What they are.** The standard command-line installers for each OS. The "how you install everything else" tools.

> **Why they exist.** Without a package manager, every install means downloading an installer, double-clicking, agreeing to license terms, restarting your terminal. With one, it's `brew install thing` (or `winget install thing`, or `apt install thing`) and done. Every install command in this Stack Library assumes you have your platform's package manager set up. Install yours first, then everything else.

---

## What it does for a business

**Use it for.** Installing tools in one command and keeping them up to date: Homebrew on a Mac, winget on Windows, apt on Linux.

**What it saves.** Free. It saves setup time, and keeps tools current so you are not running an old, unpatched version.

**Your files.** Installing downloads software from the internet. It does not send your files anywhere.

---

## Stop here if…

- You're on Linux - apt (Debian/Ubuntu), dnf (Fedora), or pacman (Arch) is already installed. Skip ahead.

---

## Try it in 60 seconds

### macOS - install Homebrew
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
# follow the prompts (will ask for sudo password)
# then add brew to your PATH (the installer prints the command)
```

### Windows - winget is built in (Windows 10+ recent updates, Windows 11)
```powershell
winget --version
# if missing, install "App Installer" from the Microsoft Store
```

### Linux - apt is already installed on Debian/Ubuntu
```bash
sudo apt update
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS - Homebrew

```bash
# install
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# follow the post-install instructions to add brew to your PATH
# on Apple Silicon this is usually:
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"

# verify
brew --version
```

### Windows - winget (and optionally Chocolatey)

winget ships with modern Windows. Check:

```powershell
winget --version
```

If missing, install "App Installer" from the Microsoft Store.

Optionally, install **Chocolatey** as a fallback (covers some packages winget doesn't):

```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force
iex ((New-Object System.Net.WebClient).DownloadString('https://chocolatey.org/install.ps1'))
```

Or **Scoop** for non-admin installs:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
irm get.scoop.sh | iex
```

### Linux - system package manager

```bash
# Debian / Ubuntu - apt is pre-installed
sudo apt update
sudo apt upgrade

# Fedora - dnf is pre-installed
sudo dnf upgrade

# Arch - pacman is pre-installed
sudo pacman -Syu
```

Optionally on Linux: **Homebrew on Linux** (Linuxbrew) - gives you the same `brew install` commands you'd use on Mac. Useful for cross-platform install scripts.

---

## First commands that prove it works

### Homebrew (macOS)

```bash
# search for a package
brew search ollama

# install
brew install ollama

# list installed
brew list

# upgrade everything
brew upgrade

# clean up old versions
brew cleanup

# uninstall
brew uninstall ollama
```

### winget (Windows)

```powershell
# search
winget search ollama

# install
winget install Ollama.Ollama

# list installed
winget list

# upgrade everything
winget upgrade --all

# uninstall
winget uninstall Ollama.Ollama
```

### apt (Linux)

```bash
# update package list (do this before installing)
sudo apt update

# search
apt search ollama

# install
sudo apt install python3.11

# upgrade everything
sudo apt upgrade

# remove
sudo apt remove python3.11
```

---

## What it enables

- Every other tool in this Stack Library - every install starts with a package manager
- Quick "try a tool" workflows - `brew install`, test, `brew uninstall`
- Reproducible setups - share a setup script that installs everything

---

## Line of Ten verdict

Foundational. The first thing on a new machine after a fresh OS install.

For Mac, Homebrew is universal in the developer community - no real alternative. The `brew install --cask` flag extends to GUI apps (Obsidian, Docker Desktop, VS Code, Chrome) which is convenient.

For Windows, winget has matured to be the primary choice in 2026. Chocolatey was the previous standard and is still useful for packages winget doesn't have. Scoop is great for portable, no-admin installs.

For Linux, your distro's package manager is fine - `apt` (Debian/Ubuntu), `dnf` (Fedora), `pacman` (Arch). For newer software, also know about **Flatpak** and **Snap** as alternatives.

A useful pattern: a `setup.sh` script for your computer that lists all the `brew install`/`winget install`/`apt install` commands. Easy onboarding for a new machine; easy onboarding for a teammate.

---

## Pairs with

- Every other tool in this Stack Library
- [[Git]] - usually installed via package manager
- [[Python with uv]] - Python often comes via package manager
- [[Docker]] - Docker Desktop often installs via brew/winget

---

## Closest alternatives

- **MacPorts (Mac)** - Older Mac package manager, smaller community. [Homepage](https://www.macports.org)
- **Chocolatey (Windows)** - winget's predecessor, still actively maintained. [Homepage](https://chocolatey.org)
- **Scoop (Windows)** - Portable, no-admin, simpler. [Homepage](https://scoop.sh)
- **Flatpak (Linux)** - Distro-agnostic, sandboxed. [Homepage](https://flatpak.org)
- **Snap (Linux)** - Ubuntu's distro-agnostic format. [Homepage](https://snapcraft.io)
- **Nix** - Functional, reproducible, cross-platform, powerful, steep learning curve. [Homepage](https://nixos.org)

---

## Gotchas

- **Homebrew on Apple Silicon** installs to `/opt/homebrew` (not `/usr/local` like Intel Macs). Apps installed there must be in your PATH.
- **`brew update` first** before `brew install` - catches new versions and bug fixes.
- **winget package IDs** are case-sensitive sometimes (`Ollama.Ollama`, not `ollama.ollama`). Use `winget search` to find the exact ID.
- **apt `sudo apt update`** updates the package list, not the packages themselves. Use `apt upgrade` to update packages.
- **Don't mix package managers** on the same software (e.g., installing Python via both Homebrew and pyenv) - leads to PATH confusion.
- **Outdated tool lists** - `brew outdated` (and `apt list --upgradable`) show what needs updating. Run regularly.

---

## Resources

- **Homebrew:** https://brew.sh
- **Homebrew formulae search:** https://formulae.brew.sh
- **winget docs:** https://learn.microsoft.com/windows/package-manager/winget/
- **winget packages search:** https://winget.run
- **apt manual:** https://manpages.debian.org/bookworm/apt/apt.8.en.html
- **Scoop:** https://scoop.sh
- **Chocolatey:** https://chocolatey.org
