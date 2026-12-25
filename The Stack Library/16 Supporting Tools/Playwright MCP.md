---
id: ATL131
type: Tool
title: "Playwright MCP"
description: "Microsoft's MCP server that gives an AI agent a real browser: it reads pages as an accessibility tree and clicks, types and navigates for the agent."
resource: https://github.com/microsoft/playwright-mcp
name: Playwright MCP
homepage: https://github.com/microsoft/playwright-mcp
repo: https://github.com/microsoft/playwright-mcp
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: enough to run one browser
difficulty: 2
interface: MCP server (stdio or HTTP), started with npx
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [mcp, browser-automation, playwright, agent-tool, testing]
---

# Playwright MCP

> **What it is.** Microsoft's MCP server that gives an AI agent a real browser. It reads pages as an accessibility tree and clicks, types and navigates for the agent.

> **Why it exists.** Agents that work from screenshots need a vision model and guess at where to click. Playwright MCP hands the model a structured snapshot of the page instead, built on Playwright's accessibility tree, so even a text-only model can find the right button. The README describes it as "LLM-friendly. No vision models needed" (per https://github.com/microsoft/playwright-mcp, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Letting your agent use the web: check that your own site's pages and forms work after a change, fill in a routine web form, collect prices or details from a list of pages, or reproduce a bug a customer reported. It works with [[Claude Code]], [[Cline]], [[opencode]], [[Goose]] and any other MCP client.

**What it saves.** Free and open source. Replaces hand-written browser scripts for one-off and exploratory jobs.

**Your files.** The browser runs on your computer. What the agent reads from pages goes to whichever model the agent uses; with a local model, it stays on your computer.

---

## Stop here if…

- Your coding agent supports skills and you care about token use. The README itself suggests Playwright CLI with skills for coding agents, as it avoids loading large tool schemas and page trees into the context.
- You want a browser that is safe to point at anything. Its origin allow and block lists are documented as "not a security boundary".
- You need a fixed, repeatable test suite. Write Playwright tests directly instead.

---

## Try it in 60 seconds

Needs Node.js 20 or newer. Add this to your MCP client's config (the README's standard config):

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    }
  }
}
```

In Claude Code, one line does it:

```bash
claude mcp add playwright npx @playwright/mcp@latest
```

Then ask the agent: "Open example.com and tell me the page title." The latest release is v0.0.88, 17 December 2026 (per https://github.com/microsoft/playwright-mcp/releases, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install node
npx @playwright/mcp@latest --help
```

### Windows

Install Node.js 20 or newer from https://nodejs.org, then:

```powershell
npx @playwright/mcp@latest --help
```

### Linux

```bash
# Node.js 20+ from your package manager or nodejs.org
npx @playwright/mcp@latest --help
```

For opencode, the README gives this block for `~/.config/opencode/opencode.json`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "playwright": {
      "type": "local",
      "command": ["npx", "@playwright/mcp@latest"],
      "enabled": true
    }
  }
}
```

To run it as a standalone server over HTTP, for clients on the same machine:

```bash
npx @playwright/mcp@latest --port 8931
```

---

## First commands that prove it works

Ask the agent, in order:

1. "Navigate to https://example.com." (tool `browser_navigate`)
2. "Take a snapshot of the page." (tool `browser_snapshot`)
3. "Click the link on the page." (tool `browser_click`)

Success looks like a browser window opening and the agent naming the page's title and link. Useful options: `--headless` (no window), `--isolated` (profile kept in memory only), `--browser chrome|firefox|webkit|msedge`, and `--caps vision,pdf,devtools` for extra tools.

---

## What you can build

- A "check my site" routine: the agent visits each key page, fills the contact form with test data and reports what broke
- Research runs that read a set of pages and write a summary table
- Bug reproduction from a written report, with screenshots attached
- An agent that works inside your own signed-in browser, through the Playwright Extension (`--extension`, Chrome or Edge)

---

## Line of Ten verdict

We tested it and we recommend it as the default way to give an agent a browser. It is dependable, it works with text-only local models, and it fits any MCP client.

Practical advice:

- **Give it its own browser profile.** By default it keeps a persistent profile, with logins saved, under `ms-playwright-mcp` in your cache folder. Use `--user-data-dir` to choose a separate folder, or `--isolated` for a clean session each time. Do not point it at your everyday profile with saved passwords.
- **One profile, one client.** The README warns that two clients sharing a profile will conflict. Use `--isolated` or separate folders to run several.
- **Headed while you build, headless when it works.** Watching the window makes mistakes obvious.

---

## Pairs with

- [[Claude Code]], [[Cline]], [[opencode]], [[Goose]] - MCP clients that use it
- [[Google ADK]] - can take MCP tools in a custom agent
- [[comfyui-mcp]] - another MCP server, for image generation

---

## Closest alternatives

- **Playwright CLI with skills** - Microsoft's lighter option for coding agents. [Repo](https://github.com/microsoft/playwright-cli)
- **Playwright itself** - write scripted browser tests directly. [Homepage](https://playwright.dev)
- **Chrome DevTools MCP** - Google's MCP server for Chrome debugging. [Repo](https://github.com/ChromeDevTools/chrome-devtools-mcp)

---

## Gotchas

- **Logins persist by default.** Everything signed in stays in the persistent profile until you delete it. Use `--isolated` for throwaway sessions.
- **Allow and block lists are not a security boundary.** The README says `--allowed-origins` and `--blocked-origins` do not serve as a security boundary and do not affect redirects.
- **Secrets masking is a convenience.** The config's `secrets` option hides matching text from the model, but the README says it is "not a security feature".
- **Files are fenced to the workspace.** By default it can only reach files in the client's workspace root and blocks `file://` pages. `--allow-unrestricted-file-access` lifts that; leave it off.
- **Version 0.0.x.** The version number is still below 1, and options change. Pin a version if a setup must not move.

---

## Resources

- **Repo and docs:** https://github.com/microsoft/playwright-mcp
- **npm:** https://www.npmjs.com/package/@playwright/mcp
- **Playwright:** https://playwright.dev
- **Playwright CLI:** https://github.com/microsoft/playwright-cli
