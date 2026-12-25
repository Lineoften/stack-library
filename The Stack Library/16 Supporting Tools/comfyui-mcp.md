---
id: ATL134
type: Tool
title: "comfyui-mcp"
description: "An open-source MCP server that lets an AI agent drive ComfyUI: pick models, build and run workflows, and return the images, from any MCP client and any model."
resource: https://comfyui-mcp.artokun.io/docs
name: comfyui-mcp
homepage: https://comfyui-mcp.artokun.io/docs
repo: https://github.com/artokun/comfyui-mcp
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false for the server; ComfyUI itself wants a GPU or Apple Silicon
ram: minimal for the server; ComfyUI needs what its models need
difficulty: 2
interface: MCP server (stdio or HTTP), started with npx; Claude Code plugin; ComfyUI sidebar panel
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [mcp, comfyui, image-generation, agent-tool, local-first]
---

# comfyui-mcp

> **What it is.** An open-source MCP server that lets an AI agent drive ComfyUI. The agent picks models, builds and runs workflows, and returns the images, from any MCP client and any model.

> **Why it exists.** [[ComfyUI]] is powerful but its node graphs take time to learn. comfyui-mcp, a community project by artokun, exposes ComfyUI to agents through the Model Context Protocol, so you can ask in plain words and the agent wires the graph. The README lists 38 MCP tools and 42 skills, and calls it "local-first", with remote and cloud modes as options (per https://github.com/artokun/comfyui-mcp, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Making images from your coding agent or chat client without opening ComfyUI: a set of product mock-ups in one style, blog header drafts, quick variations on a concept, or a parameter sweep to compare settings. With ComfyUI and the agent's model both local, nothing leaves your computer.

**What it saves.** Free and open source. Saves the time it takes to learn and rebuild ComfyUI workflows by hand.

**Your files.** Images and prompts stay with your local ComfyUI. Only model downloads (for example from Civitai or Hugging Face) reach outside, and only when you ask for them.

---

## Stop here if…

- You do not have ComfyUI running. Install [[ComfyUI]] first.
- You want one finished image with no agent. Use ComfyUI or [[Fooocus]] directly.
- You run an old Node.js. It needs Node 22.14 or newer in the 22 line, or 24 and newer (per `npm view comfyui-mcp engines`, checked 2026-12-24).

---

## Try it in 60 seconds

With ComfyUI running, add this to your MCP client's config (the README's example):

```json
{
  "mcpServers": {
    "comfyui": {
      "command": "npx",
      "args": ["-y", "comfyui-mcp"]
    }
  }
}
```

Then ask the agent: "Generate an image of a sunset over mountains." It finds or downloads a checkpoint, builds a workflow, runs it and returns the image. The latest release is v1.2.6, 24 December 2026 (per https://github.com/artokun/comfyui-mcp/releases, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install node          # Node 22.14+ or 24+
node --version
# then add the JSON block above to your MCP client
```

### Windows

Install Node.js 24 from https://nodejs.org, then add the JSON block above to your MCP client.

### Linux

Install Node.js 22.14+ or 24+, then add the JSON block above to your MCP client.

For [[opencode]], the same server goes in `~/.config/opencode/opencode.json` under `"mcp"`, as a `"type": "local"` entry with `"command": ["npx", "-y", "comfyui-mcp"]`.

For Claude Code there is also a plugin with slash commands, agents and hooks:

```text
/plugin marketplace add artokun/comfyui-mcp
/plugin install comfy
```

---

## First commands that prove it works

1. Start ComfyUI and note its port. The server tries 8188 (the usual default) and then 8000 (the Desktop app's default).
2. Restart your MCP client so it loads the server, and ask: "What ComfyUI models are installed?"
3. Ask for a small image. Success looks like a new file in ComfyUI's output folder and the image in the chat.

To skip the port probe, set `COMFYUI_URL`, for example `http://127.0.0.1:8000`. To let the agent start and stop ComfyUI, also set `COMFYUI_PATH` to your ComfyUI folder.

---

## What you can build

- An image step inside an agent workflow: the agent writes a post, then makes its header image
- Parameter sweeps across samplers, steps and seeds, for picking settings
- New workflows described in words, saved for reuse
- A sidebar agent inside ComfyUI itself, with the separate ComfyUI Agent Panel node

---

## Line of Ten verdict

We tested it and we recommend it for anyone who already has ComfyUI and an MCP-capable agent. In testing with [[opencode]] as the client, the bridge worked well and the agent could list models and run workflows from plain requests.

Two settings save trouble. Pin `COMFYUI_URL` so it does not probe the wrong port first. And leave `COMFYUI_PATH` unset only if you are happy to start and stop ComfyUI yourself; without it, the process-control tools fail. Keep the agent's permission to run it on "ask" until you trust the workflows it builds.

The project moves very fast: we tested a 0.9 release and it is now past 1.2. Read the release notes before you update.

---

## Pairs with

- [[ComfyUI]] - the image engine it drives
- [[opencode]], [[Claude Code]], [[Cline]], [[Goose]] - MCP clients that can use it
- [[Playwright MCP]] - another MCP server, for the browser

---

## Closest alternatives

- **Comfy-Org's own agent tools** - Comfy Cloud MCP and other first-party tools, mostly for Comfy Cloud. [Docs](https://docs.comfy.org/agent-tools)
- **ComfyUI's own HTTP API** - a script that posts workflow JSON to ComfyUI, with no agent

---

## Gotchas

- **Process control needs `COMFYUI_PATH`.** Without it, start, stop and restart from the agent fail; start ComfyUI from a terminal instead.
- **Two common ports.** 8188 for the command-line ComfyUI and 8000 for the Desktop app. Set `COMFYUI_URL` to avoid the wrong one.
- **Plugin features are Claude Code only.** Slash commands, hooks such as the VRAM watchdog, and its agents load only in Claude Code. Other clients get the MCP tools.
- **`--tunnel` makes it public.** That flag opens a Cloudflare tunnel with a token, so a remote client can reach it. Leave it off for local use.
- **Model downloads can need tokens.** Some Civitai models need a `CIVITAI_API_TOKEN`; keep it in the client's environment, not in a shared file.
- **Very fast releases.** Pin a version with `comfyui-mcp@<version>` if a setup must not change.

---

## Resources

- **Docs:** https://comfyui-mcp.artokun.io/docs
- **Repo:** https://github.com/artokun/comfyui-mcp
- **npm:** https://www.npmjs.com/package/comfyui-mcp
- **Agent Panel:** https://github.com/artokun/comfyui-mcp-panel
- **Discord:** https://discord.gg/cW9arBhzCu
