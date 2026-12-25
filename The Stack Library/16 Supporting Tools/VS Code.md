---
id: ATL062
type: Tool
title: "VS Code (and VSCodium)"
description: "A free, cross-platform code editor with a massive extension ecosystem. The most-used editor among developers as of 2026."
resource: https://code.visualstudio.com / https://vscodium.com
name: VS Code (and VSCodium)
homepage: https://code.visualstudio.com / https://vscodium.com
repo: https://github.com/microsoft/vscode
license: MIT (source code); the Microsoft build is under the proprietary Microsoft Software License Terms and adds telemetry
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 500MB minimum, 2GB+ comfortable
difficulty: 1
interface: Desktop app
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [editor, foundation, coding]
---

# VS Code (and VSCodium)

> **What it is.** A free, cross-platform code editor with a massive extension ecosystem. The most-used editor among developers as of 2026.

> **Why it exists in this Stack Library.** Two of the AI coding tools in this Stack Library - [[11 Coding Agents/Cline|Cline]] and [[11 Coding Agents/Kilo Code|Kilo Code]] - work as VS Code extensions. If you'll use them, you need VS Code (or VSCodium). Plus, VS Code is just an excellent markdown editor, terminal host, and Git client - useful for managing this Stack Library and everything around it.

---

## What it does for a business

**Use it for.** A free editor for code, text and markdown, and the home for several AI coding tools in this library.

**What it saves.** The editor is free. Several AI extensions that run in it replace per-developer assistant fees.

**Your files.** The Microsoft build reports usage to Microsoft by default and uses a Microsoft extension store. VSCodium is the build without that tracking.

---

## A note on VS Code vs VSCodium

VS Code's source is MIT-licensed. But Microsoft's official binary build adds:
- Telemetry that reports usage to Microsoft
- A non-OSS license on the binary itself
- Access to the Microsoft-hosted extension marketplace (which has terms-of-service restrictions)

**VSCodium** is a community build of the same source code with telemetry removed and a different extension marketplace (Open VSX). Same editor, no surveillance, fully OSS.

For pure OSS, use VSCodium. For maximum extension compatibility (some extensions are MS-marketplace-only), use VS Code. A sensible split: VS Code where extensions matter, VSCodium where fully open source tooling is required.

---

## Stop here if…

- You're a vim/emacs/Sublime person and won't switch - fair. Skip this. Use Aider in the terminal instead. (Aider: not tested by Line of Ten yet)
- You don't write code and won't use Cline or Kilo Code - skip this card.

---

## Try it in 60 seconds

```bash
# macOS
brew install --cask visual-studio-code
# launch from Applications
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

**VS Code (Microsoft build):**
```bash
brew install --cask visual-studio-code
# or download .dmg from https://code.visualstudio.com
```

**VSCodium (OSS build):**
```bash
brew install --cask vscodium
```

### Windows

**VS Code:**
```powershell
winget install Microsoft.VisualStudioCode
```

**VSCodium:**
```powershell
winget install VSCodium.VSCodium
```

### Linux

**VS Code (Microsoft build):**
```bash
# Debian/Ubuntu - add Microsoft's apt repo
wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
sudo install -o root -g root -m 644 packages.microsoft.gpg /etc/apt/trusted.gpg.d/
sudo sh -c 'echo "deb [arch=amd64] https://packages.microsoft.com/repos/code stable main" > /etc/apt/sources.list.d/vscode.list'
sudo apt update
sudo apt install code

# also available as snap or flatpak
sudo snap install --classic code
```

**VSCodium:**
```bash
# Debian/Ubuntu - community apt repo
sudo apt install codium  # if repo is configured; see VSCodium docs

# or AppImage, snap, flatpak, deb, rpm - all on https://vscodium.com
```

---

## First commands that prove it works

After install:

1. Launch VS Code (or VSCodium)
2. Open a folder: File, then Open Folder, then pick a project or the Stack Library
3. Press **Cmd/Ctrl + Shift + P** - opens the Command Palette
4. Type "Install Extensions" and pick the option - opens the Extensions panel
5. Install at minimum:
   - **Kilo Code** (if you'll use [[11 Coding Agents/Kilo Code|Kilo Code]])
   - **Cline** (if you'll use [[11 Coding Agents/Cline|Cline]])
   - **Markdown All in One** (better markdown editing)
   - **Even Better TOML** (frontmatter visibility for Obsidian)

The integrated terminal: **Ctrl + `** (backtick) opens it. Useful for running git commands without leaving the editor.

---

## What it enables

- [[11 Coding Agents/Kilo Code|Kilo Code]] - extension installed in VS Code
- [[11 Coding Agents/Cline|Cline]] - extension installed in VS Code
- Editing markdown in the Stack Library
- Git operations via the built-in source control panel
- Running terminal commands without leaving the editor
- Code editing in any language you might write Python, JavaScript, Bash for

---

## Line of Ten verdict

A strong default editor. It suits:
- Writing scripts and tooling (with [[11 Coding Agents/Kilo Code|Kilo Code]] for inline AI assist; Kilo Code not tested by Line of Ten yet)
- Running coding agents like [[11 Coding Agents/Cline|Cline]] in your own repos
- Editing markdown for this Stack Library (it's a nice complement to Obsidian)
- Git operations
- Quick file edits across any language

For beginners, Line of Ten recommends VS Code (the Microsoft build) for ease - the extension marketplace is fuller and most tutorials assume it. For strictly open source work, use VSCodium.

Trade-offs:
- The telemetry in MS VS Code is real, even if benign-looking. VSCodium addresses this.
- Some extensions are MS-marketplace-only (e.g., some proprietary debuggers). VSCodium can't install those without manually downloading VSIX files.
- For a fully terminal-based workflow, [[11 Coding Agents/Aider|Aider]] alone may suffice. Then you don't need VS Code at all. (Aider: not tested by Line of Ten yet)

---

## Pairs with

- [[11 Coding Agents/Kilo Code|Kilo Code]] - agent and inline autocomplete in the editor (not tested by Line of Ten yet)
- [[11 Coding Agents/Cline|Cline]] - primary use case
- [[Git]] - built-in source control
- [[Obsidian]] - complement for markdown work
- [[Python with uv]] - Python extension provides syntax + debugging

---

## Closest alternatives

- **VSCodium** - Same editor, no telemetry. The OSS choice.
- **JetBrains IDEs** (IntelliJ, PyCharm, WebStorm) - Heavier, language-specific, paid for commercial use. Kilo Code has a plugin.
- **Cursor** - VS Code fork with AI built-in. Closed source, freemium. [Homepage](https://cursor.com)
- **Zed** - Newer editor, fast, less mature extension ecosystem. [Homepage](https://zed.dev)
- **Neovim** - Terminal editor, steep learning curve, supreme keyboard ergonomics. [Homepage](https://neovim.io)
- **Sublime Text** - Fast, proprietary, paid. [Homepage](https://www.sublimetext.com)

---

## Gotchas

- **Microsoft account sign-in is optional.** Skip it unless you specifically want Settings Sync.
- **Extensions can be heavy.** Disable ones you don't use - they consume memory and slow startup.
- **The integrated terminal launches your default shell.** On Mac, this is zsh by default. Configure in settings if you want bash or fish.
- **Workspace settings vs user settings.** Workspace `.vscode/settings.json` applies to one project; user settings apply globally. Easy to mix up.
- **VSCodium's Open VSX marketplace** is a subset of the MS marketplace. Most popular extensions (Cline, Kilo Code) are present; some niche ones aren't.
- **Extensions can be malicious.** Same vetting concerns as any extension marketplace. Stick to well-known publishers.

---

## Resources

- **VS Code homepage:** https://code.visualstudio.com
- **VSCodium homepage:** https://vscodium.com
- **VS Code docs:** https://code.visualstudio.com/docs
- **Open VSX (VSCodium marketplace):** https://open-vsx.org
- **Extensions for Markdown / Obsidian-friendly workflow:** search "Markdown All in One," "Better Folding," "Even Better TOML"
