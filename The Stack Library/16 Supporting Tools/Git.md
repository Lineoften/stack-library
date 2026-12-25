---
id: ATL058
type: Tool
title: "Git"
description: "The version control system everything uses."
resource: https://git-scm.com
name: Git
homepage: https://git-scm.com
repo: https://github.com/git/git
license: GPL v2
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: minimal
difficulty: 1
interface: CLI (plus countless GUIs)
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [version-control, foundation, universal-dependency]
---

# Git

> **What it is.** The version control system everything uses.

> **Why it exists.** You need to clone AI tool repos ([[03 Image Generation/ComfyUI|ComfyUI]], [[11 Coding Agents/Aider|Aider]] for editing its source, [[11 Coding Agents/OpenHands|OpenHands]] config, and dozens more). You'll want to track changes to your prompts, configurations, and (eventually) your Stack Library vault. Git is the universal interchange - every developer tool speaks it. Even non-developers benefit from learning the three commands that matter (`clone`, `commit`, `push`).

---

## What it does for a business

**Use it for.** Keeping a history of every file in a project, so a team can see who changed what and undo a mistake.

**What it saves.** Free (GPL v2). It protects work from accidental loss and lets AI tools make changes you can review and reverse.

**Your files.** Git keeps history on your own computer until you push it to a server you choose.

---

## Stop here if…

- You will literally never download a tool from GitHub - but you will, so install it anyway

---

## Try it in 60 seconds

```bash
# macOS - often pre-installed; if not:
brew install git

# verify
git --version
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

Git often comes pre-installed with Xcode Command Line Tools. To check:

```bash
git --version
```

If not installed:

```bash
# easiest
brew install git

# or trigger Xcode CLI tools install
xcode-select --install
```

### Windows

```powershell
winget install Git.Git
```

Or download Git for Windows: https://git-scm.com/download/win - installs Git, Git Bash (a Unix-like shell), and shell integration.

### Linux

```bash
# Debian/Ubuntu
sudo apt install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

---

## First commands that prove it works

```bash
# verify install
git --version

# one-time setup: tell Git who you are
git config --global user.name "Your Name"
git config --global user.email "you@example.com"

# clone something
git clone https://github.com/Comfy-Org/ComfyUI
cd ComfyUI

# the basics
git status         # what's changed
git add .          # stage changes
git commit -m "msg"  # commit
git log            # see history
```

---

## What it enables

- Cloning any AI tool from GitHub ([[03 Image Generation/ComfyUI|ComfyUI]], [[09 UI-UX Generation/OpenUI|OpenUI]], dozens more)
- Versioning your prompt templates and configurations
- Versioning this Stack Library vault (recommended - Git + Obsidian is a great combination)
- Collaborating on shared projects
- Reverting when AI agents like [[11 Coding Agents/Aider|Aider]] make changes you don't want

---

## How to set it up for the Stack Library

Init the Stack Library vault as a Git repo (optional but recommended):

```bash
cd "/path/to/The Stack Library"
git init
git add .
git commit -m "Initial Stack Library v0.1"
```

For sync across machines, push to a remote (GitHub, GitLab, your own server).

A useful `.gitignore` for an Obsidian vault:

```
# .gitignore
.obsidian/workspace*.json
.obsidian/cache
.trash/
.DS_Store
```

This keeps personal Obsidian state out while preserving shared plugins and settings.

---

## Line of Ten verdict

Foundational. Nearly every AI tool in this library installs or updates through Git. Any project an AI agent edits should be in Git, so you can review and undo its changes.

Non-developers need only the bare-minimum three commands: `clone`, `commit`, `push`. That's enough for 90% of Stack Library-related Git work. The full Git surface area is large but you don't need most of it.

For the Stack Library vault specifically, Line of Ten recommends Git + a private GitHub repo for sync. It works on every platform, costs nothing, gives full history, and integrates with VS Code / Obsidian Git plugin / countless other tools.

---

## Pairs with

- [[Obsidian]] - Git is the recommended way to sync an Obsidian vault across devices
- [[VS Code]] - has built-in Git integration
- [[11 Coding Agents/Aider|Aider]] - uses Git to commit its own edits with descriptive messages
- Every AI tool you install from source

---

## Closest alternatives

- **Mercurial (hg)** - older alternative, less popular today. [Homepage](https://www.mercurial-scm.org)
- **Pijul** - newer, patch-based VCS. Niche. [Homepage](https://pijul.org)
- **Fossil** - all-in-one (VCS + bug tracker + wiki). Niche. [Homepage](https://www.fossil-scm.org)

For practical purposes, Git is the only choice.

---

## Gotchas

- **`git config --global user.name/email`** must be set before your first commit, or Git refuses the commit and asks who you are.
- **Authentication for pushing to GitHub** changed in 2021 - passwords no longer work. Use a Personal Access Token or SSH keys.
- **Line endings on Windows** (`\r\n` vs `\n`) can cause weird diffs. Set `git config --global core.autocrlf true` on Windows.
- **`git clone` of huge repos** can be slow. Use `--depth 1` for shallow clones when you don't need history.
- **Don't `git commit` secrets.** Once they're in Git history, they're recoverable. Use `.gitignore` for `.env` and credentials files.
- **`git pull` with local changes** can cause merge conflicts. Commit or stash before pulling.

---

## Resources

- **Homepage:** https://git-scm.com
- **Official docs:** https://git-scm.com/doc
- **Pro Git book (free, comprehensive):** https://git-scm.com/book
- **GitHub's interactive intro:** https://skills.github.com
- **Quick reference:** https://education.github.com/git-cheat-sheet-education.pdf
