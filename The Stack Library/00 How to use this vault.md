---
id: ATL004
type: Guide
title: "How to use this vault"
description: "Obsidian basics for navigating the Stack Library."
tags: [index, getting-started]
---

# How to use this vault

The Stack Library is built as an [Obsidian](https://obsidian.md) vault. You can read it as plain markdown anywhere, but Obsidian unlocks the navigation experience.

---

## Open in Obsidian

1. Download Obsidian (free, cross-platform): https://obsidian.md
2. Click "Open folder as vault"
3. Select this folder (`The Stack Library/`)
4. Open `[[00 Index]]` to start

---

## Recommended plugins

These aren't required, but they make the Stack Library significantly more useful.

### Core (built-in, just enable)
- **Outline** - see the section structure of any note
- **Tag pane** - browse by tag instead of folder
- **Quick switcher** - Cmd/Ctrl + O to jump anywhere by name

### Community (install via Settings, then Community plugins)
- **Excalidraw** (optional) - for sketching workflows.

---

## How navigation works

### By category
Use `[[00 Index]]` or the file explorer. Categories are numbered `01-22` and sort in priority order (most-used at top).

### By tag
Every tool has tags in its frontmatter. Click any tag (or use the Tag pane) to see all tools with that tag across categories. Useful tags:
- `#foundation` - base tools other things rely on
- `#beginner-friendly` - install in under 15 minutes
- `#mac-native` - built or optimized for Apple Silicon
- `#windows-native` - same for Windows
- `#needs-gpu` - requires a discrete GPU
- `#cpu-only` - runs without GPU
- `#docker` - Docker-based install

### By backlink
On any note, the right-hand panel shows backlinks - every other note that mentions this one. Useful for seeing what workflows use a given tool.

### By search
Cmd/Ctrl + Shift + F. Search all content. Cmd/Ctrl + O for "open by name."

---

## How the cards work

Every tool gets a **card** - a standardized note with frontmatter (the YAML block at top) and a fixed section order.

### Frontmatter fields
- `name`, `homepage`, `repo`, `license` - basics
- `platforms` - array, any of `macOS`, `Windows`, `Linux`
- `needs-gpu`, `ram`, `difficulty` (1-5) - what you need to run it
- `interface` - CLI, GUI, web, API, etc.
- `status` - `in-production` / `tested` / `on-radar` / `dropped`
- `first-added`, `last-reviewed` - dates for tracking freshness
- `tags` - for cross-category browsing

### Card sections (always in this order)
1. What it is - one line
2. Why it exists - one paragraph
3. What it does for a business - what to use it for, what it saves, where your files go
4. **Stop here if…** - honest gating
5. **Try it in 60 seconds** - fastest proof of life
6. Full install - macOS, Windows, Linux
7. First commands that prove it works
8. What you can build
9. Line of Ten verdict
10. Pairs with
11. Closest alternatives
12. Gotchas
13. Resources

---

## How the category overviews work

Each category folder contains a `_ Overview.md` file (the leading underscore keeps it pinned to the top of the folder).

The overview:
- States the problem the category solves
- Gives our take on the field
- Pointers by user situation ("if you're new, start here")
- Comparison table of all tools in the category
- Names our pick(s)
- Lists emerging tools to watch

---

## How to make changes

If you're a collaborator, copy an existing card in the same category and keep its sections and frontmatter fields.

---

## What Obsidian can't do that you might miss

- **No automated link checking.** If a tool's homepage URL changes, the link breaks silently. We catch this during manual reviews.
- **No image generation in this vault.** Output samples (screenshots, generated images) are a v2 feature.
- **No execution.** This vault documents how to run things, but it doesn't run them for you.

---

## Reading order if you're new

1. [[README]] - what this is
2. [[ABOUT]] - why it exists
3. [[00 Hardware & Setup]] - what you need before installing anything
4. [[01 Local LLM Runtimes/_ Overview]] - start with the foundation category
5. [[01 Local LLM Runtimes/Ollama]] - install your first local LLM
6. Pick a category that matches what you want to do next
