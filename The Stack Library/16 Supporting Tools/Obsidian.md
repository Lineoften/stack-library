---
id: ATL059
type: Tool
title: "Obsidian"
description: "A local-first markdown knowledge management app. Lets you view, edit, and link plain markdown files in a folder as an interconnected \"vault.\""
resource: https://obsidian.md
name: Obsidian
homepage: https://obsidian.md
repo: https://github.com/obsidianmd
license: Proprietary (free for all uses, including commercial; optional paid Commercial license)
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 500MB
difficulty: 1
interface: Desktop app
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [editor, markdown, knowledge, vault, foundation]
---

# Obsidian

> **What it is.** A local-first markdown knowledge management app. Lets you view, edit, and link plain markdown files in a folder as an interconnected "vault."

> **Why it exists.** Notes apps come and go. Markdown is forever. Obsidian treats your folder of `.md` files as the source of truth - no proprietary database, no cloud lock-in, no migration anxiety. Bidirectional links (`[[wiki-links]]`), tags, frontmatter properties, and a plugin ecosystem turn a folder into a knowledge graph. The Stack Library is itself an Obsidian vault.

---

## What it does for a business

**Use it for.** Notes, research and documentation kept as plain files in a folder on your own computer, linked together. This library reads best in it.

**What it saves.** Free for all uses, including commercial. The paid commercial licence is optional.

**Your files.** Your notes are plain files on your disk, not in someone else's cloud. Any sync service is optional and yours to choose.

---

## A note on the OSS status

Obsidian is **proprietary, free for all uses, including commercial** (the paid Commercial license is optional, per https://obsidian.md/license, checked 2026-11-10). Line of Ten recommends it anyway because:
- The vault is plain markdown - there's no lock-in
- The free tier covers personal and small-team use fully
- The plugin ecosystem and overall polish have no real OSS equivalent in 2026
- The Stack Library is built on it

If you need a fully OSS vault tool, **Logseq** ([logseq.com](https://logseq.com)) is the closest match - also markdown-first, outliner-style instead of document-style. **Joplin** ([joplinapp.org](https://joplinapp.org)) is more notes-app-style. Both are good. Neither has Obsidian's polish or plugin community.

---

## Stop here if…

- You only want to read individual markdown files - any text editor works
- You strictly require fully OSS tooling - use Logseq instead
- You want cloud-first sync (Notion-style) - Obsidian is local-first

---

## Try it in 60 seconds

```bash
# macOS
brew install --cask obsidian
# then: open Obsidian, click "Open folder as vault", select this Stack Library
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install --cask obsidian
# or download .dmg from https://obsidian.md
```

### Windows

```powershell
winget install Obsidian.Obsidian
# or download installer from https://obsidian.md
```

### Linux

AppImage (recommended):
```bash
# download from https://obsidian.md
chmod +x Obsidian-*.AppImage
./Obsidian-*.AppImage
```

Also available as `.deb`, `.rpm`, snap, and flatpak.

---

## First commands that prove it works

No commands - everything is GUI.

1. Launch Obsidian
2. Click **"Open folder as vault"**
3. Navigate to the `The Stack Library/` folder
4. Click Open
5. The vault loads. Open `[[00 Index]]` (Cmd/Ctrl+O, type "Index")
6. Click any `[[wiki-link]]` to navigate

---

## What it enables

- Reading the Stack Library with full navigation (links, backlinks, tags, graph view)
- Personal knowledge management - your own notes, research, journals
- Team wikis - shared vaults via Git or any sync tool
- Project documentation - keep design docs alongside code

---

## How to set it up for the Stack Library

After opening the Stack Library as a vault:

1. **Enable Dataview plugin** (Settings, then Community plugins, then Browse, then "Dataview", then Install, then Enable)
2. **Enable Outline core plugin** (usually on by default)
   - Adds a section outline to the right sidebar
3. **Enable Tag Pane core plugin**
   - Lets you browse by `#tag` instead of folder
4. **Optional: Excalidraw** for sketching workflows

---

## Line of Ten verdict

The Stack Library runs on Obsidian. It suits project notes, research, journals and documentation. The combination of "your files are plain markdown" and "the app is genuinely good" has no real OSS competitor.

Trade-offs:
- Not OSS, which conflicts with the Stack Library's spirit elsewhere. That is acceptable because the vault is plain markdown - switch to Logseq tomorrow if you want, with zero data loss.
- Mobile app is fine but pales next to the desktop experience
- The free sync option requires you to use Git, iCloud, Syncthing, or similar - Obsidian's hosted Sync ($) is the easy alternative

For team-wide adoption, Obsidian + Git is a strong combination - vault in a repo, every change versioned.

---

## Pairs with

- Every file in this Stack Library - the vault format
- [[Git]] - for versioning and syncing the vault across machines
- [[VS Code]] - for editing markdown when you want a code editor instead

---

## Closest alternatives

- **Logseq** - Fully OSS, outliner-style. [Homepage](https://logseq.com)
- **Joplin** - Fully OSS, notes-app-style with E2E encryption. [Homepage](https://joplinapp.org)
- **Notable** - OSS, simple markdown notes. [Homepage](https://notable.app)
- **Notion** - Cloud, proprietary, database-feature-rich. Not local-first.
- **Roam Research** - Cloud, proprietary, paid, the original networked-thought tool.

---

## Gotchas

- **Mobile sync requires you to pick a method.** iCloud (Mac/iOS), Obsidian Sync (paid), Syncthing (free, complex), Git (technical), or others.
- **Plugins from "Community plugins"** are user-submitted. They're vetted but not Obsidian-blessed - read the plugin's GitHub before installing.
- **Wiki-links break if you rename files** unless you have the "Update internal links" setting on (which it is by default in recent versions).
- **The `.obsidian/` folder** inside a vault stores workspace settings, plugin configs, theme. Commit it to Git for team setups, ignore it for personal preferences.
- **Correction (2026-11-10): no free-tier limitation.** An earlier version said commercial use needed a commercial license. Obsidian's license page now says it is free for all purposes, including commercial use; the Commercial license is optional (https://obsidian.md/license).

---

## Resources

- **Homepage:** https://obsidian.md
- **Help docs:** https://obsidian.md/help/
- **Plugins directory:** https://community.obsidian.md
- **Forum:** https://forum.obsidian.md
- **Discord:** https://discord.gg/obsidianmd
