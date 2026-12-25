---
id: ATL031
type: Category Overview
title: "UI/UX Generation - Overview"
description: "AI tools that generate user interfaces - HTML, React, design mockups - from text or sketches."
category: UI/UX Generation
tier: Frequent
last-reviewed: 2026-11-10
tags: [overview, ui, ux, design, generation]
---

# 09 UI/UX Generation - overview

AI tools that generate user interfaces - HTML, React, design mockups - from text or sketches. The youngest "production-useful" category in this Stack Library.

---

## The problem this category solves

You have an idea for a UI. You want to see it without spending an hour in Figma or writing HTML. Or you want to give a developer a starting point that's better than a wireframe.

These tools take a text description (or a sketch) and produce working UI code.

---

## The field in 2026

**The cloud leaders dominate.** v0 (Vercel) and Claude artifacts produce great UI from text. But they're cloud, paid, and proprietary.

**Open source is catching up.** Not at the same quality yet, but viable for prototyping and for organizations that need local-only.

**OpenUI is Line of Ten's pick.** Built by Weights & Biases as an open alternative to v0. Connects to local LLMs via Ollama. Generates HTML, JSX, and Svelte. The output is usable starting code, not finished UI.

**screenshot-to-code** does what it says - feed it a screenshot of a UI you want to copy, get HTML back. Useful for "make me a clone of this" scenarios.

**Draw-a-UI** is a fun proof of concept - sketch on a canvas, get HTML. Less practical for production but a great demo.

**Penpot** is an open-source Figma alternative. Not AI-first, but has plugins and is the leading open design tool. Pairs well with the AI tools above for handoff.

**v0 and Claude artifacts (cloud, proprietary)** are still ahead on raw quality. Open tools are 70-80% of the experience for prototyping, less for polished production UI.

---

## Start here

- **Want to generate UI from text?** Use [[OpenUI]]
- **Want to copy a UI from a screenshot?** Use screenshot-to-code (homepage below)
- **Need an open-source Figma replacement?** Use Penpot (homepage below)
- **Just sketching ideas?** Use Draw-a-UI (homepage below)

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[OpenUI]] | 3 | All (Docker or Python) | Apache 2.0 | **Yes - tested** | The open v0. Text to HTML/JSX. |
| **screenshot-to-code** | 3 | All | MIT | On-radar | Image to HTML clone. [Homepage](https://github.com/abi/screenshot-to-code) |
| **Draw-a-UI** | 2 | All | MIT | No (toy) | Sketch to HTML. Fun demo. [Homepage](https://github.com/SawyerHood/draw-a-ui) |
| **Penpot** | 2 | All (Docker for self-host) | MPL 2.0 | On-radar (not AI itself) | Open Figma alternative. [Homepage](https://penpot.app) |
| **v0** | 1 | Cloud only | Proprietary | Excluded | The leader, but closed and cloud. [Homepage](https://v0.app) |
| **Claude artifacts** | 1 | Cloud only | Proprietary | Excluded | Strong UI generation, cloud. |

---

## Field watch - emerging

- **OpenAI Codex CLI / GPT-Image-1** for UI generation when run locally via API
- **Onlook** - open-source Figma + Cursor hybrid for designer-developer flow
- **Tldraw + AI** integrations for sketch-to-UI

This is the youngest category. Expect rapid change.

---

## Last reviewed

2026-11-10.
