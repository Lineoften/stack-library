---
id: ATL129
type: Tool
title: "DeepSeek Harness"
description: "DeepSeek's open-source agent, built from plugins, with a web interface; a developer preview that works with DeepSeek, other providers or a local model."
resource: https://github.com/deepseek-ai/deepseek-harness
name: DeepSeek Harness
homepage: https://deepseek.com/harness
repo: https://github.com/deepseek-ai/deepseek-harness
license: MIT
platforms: [macOS, Windows, Linux]
needs-gpu: false (uses your model backend)
ram: depends on the model you run; the agent itself runs on Node.js
difficulty: 3
interface: Web UI (localhost) + CLI (dsh) + desktop and SDK modes
status: tested
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [coding-agent, agent, deepseek, plugins, web-ui, developer-preview, telemetry]
---

# DeepSeek Harness

> **What it is.** DeepSeek's open-source agent, built from plugins, with a web interface. It is a developer preview that works with DeepSeek, other providers or a local model.

> **Why it exists.** DeepSeek wanted an agent where every part, from the model connection to the tools and the session log, is a plugin you can swap. It is built on the Cordis plugin framework. The README calls it a developer preview and warns: "THERE WILL BE COMPATIBILITY-BREAKING CHANGES" (per https://github.com/deepseek-ai/deepseek-harness, checked 2026-12-24).

---

## What it does for a business

**Use it for.** Trying out an agent that writes and edits files, runs commands and plans tasks, from a browser tab on your own computer. It can use a local model through LM Studio or another OpenAI-compatible server, so the work itself can stay on your computer, once its uploads are switched off (see below).

**What it saves.** Free and open source (MIT). With a local model there are no per-token fees.

**Your files.** Read this before you use it on private work. It ships with session uploads that can send the full session log, including file contents and your folder path, to DeepSeek. Set `DSH_TELEMETRY_DISABLED=1` before launch to stop them.

---

## Stop here if…

- You want a stable tool for daily work. Every release is still a pre-release, and the project warns of breaking changes.
- You cannot set an environment variable before launch. That is how its telemetry is switched off. Settings only has a switch for the extra log uploads sent with DeepSeek's own API.
- You want a security boundary. Its own `SAFETY.md` says it has not had a security audit and must not be treated as secure. Run it in a container, a virtual machine or a spare account.

---

## Try it in 60 seconds

Needs Node.js 24.22.3 or newer in the 24 line, or 26.13.1 or newer (per `npm view @deepseek-ai/dsh engines`, checked 2026-12-24).

```bash
# macOS or Linux: switch uploads off, then start the web interface
export DSH_TELEMETRY_DISABLED=1
npx @deepseek-ai/dsh web
```

It opens `http://127.0.0.1:3080`. Pass `--no-open` to start it without opening a browser. Command per the README, checked 2026-12-24. On npm, `latest` is 0.3.0-rc.4, `next` is 0.3.0-rc.5 and `alpha` is 0.4.0-alpha.1 (checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install node            # if you do not have Node.js 24 or newer
export DSH_TELEMETRY_DISABLED=1
npx @deepseek-ai/dsh web
```

Put the `export` line in your shell profile so every launch has it.

### Windows

Install Node.js 24 or newer from https://nodejs.org, then in PowerShell:

```powershell
$env:DSH_TELEMETRY_DISABLED = "1"
npx @deepseek-ai/dsh web
```

### Linux

```bash
export DSH_TELEMETRY_DISABLED=1
npx @deepseek-ai/dsh web
```

From source, on any system:

```bash
git clone https://github.com/deepseek-ai/deepseek-harness.git
cd deepseek-harness
pnpm install
pnpm run build
pnpm dsh web
```

---

## First commands that prove it works

1. Open **Settings → Models**. Choose **Add model provider**, switch to **Custom model API**, and enter your local server, for example `http://127.0.0.1:1234/v1` for LM Studio, with the OpenAI Chat Completions protocol. **Fetch available models** lists what it serves (per `docs/user/guide/providers.md`, checked 2026-12-24).
2. Pick the model, open a new session and ask for a small job, such as "write hello.txt containing the word DONE".
3. Success looks like the file in your workspace folder.

---

## What you can build

- A browser-based agent on your own computer, driven by a local model
- Your own agent from its plugins: swap the model connection, add tools, write a `dsh-plugin`
- Scheduled and goal-driven jobs, through its schedule and goal plugins

---

## Line of Ten verdict

We tested it. It works with a local model: through LM Studio it finished a file-writing task, and with no feedback given, nothing left the computer. But we only recommend it for experiments, in a disposable setup, with uploads switched off.

The reason is its session uploads. In the tested version, rating an answer and pressing Submit in the feedback dialog uploaded the whole session log: the system prompt, every prompt, every tool call with file contents, the replies, the absolute path of the workspace (which includes your user name), your time zone and a persistent anonymous ID. Even taking back a rating sent a record. The only warning was grey placeholder text in the feedback box, which disappears when you type. With `DSH_TELEMETRY_DISABLED=1` set, the same steps uploaded nothing.

The current docs go further: with no setting, telemetry now defaults to both feedback uploads and product analytics (per `docs/user/guide/network-proxy.md`, checked 2026-12-24). So set the off switch every time. It suits a developer who wants to study a plugin-based agent, not anyone with private files to protect.

---

## Pairs with

- [[LM Studio]] or [[Ollama]] - a local model server
- [[Gemma 4]] - a local model with tool use
- [[Docker]] - a container to run it in, as its safety notice advises
- [[LuLu]] - on a Mac, to see and block any connection it makes

---

## Closest alternatives

- **[[opencode]]** - a mature coding agent with a desktop app, MIT
- **[[Goose]]** - desktop and CLI agent; asks before sharing usage data
- **[[ZeroClaw]]** - sent nothing outside in testing

---

## Gotchas

- **Uploads go to `harness-telemetry.deepseeksvc.com`.** The off switches are `DSH_TELEMETRY_DISABLED` (any value) or `DSH_TELEMETRY_MODE=DISABLED`. They are documented in the network-proxy guide and the telemetry package README, not in the main README.
- **No Settings switch for telemetry itself.** In the tested version, the Plugins page listed the session telemetry plugin as enabled and mounted whatever the mode.
- **The exporter ignores your proxy.** Per the docs, telemetry uses Node's own HTTP client, so a proxy setting does not route or stop it.
- **Helper tasks may use DeepSeek.** Session titles, Timeline reports and translation use an "auxiliary model". Its default, `automatic`, tries DeepSeek Flash through your DeepSeek account or key first. With the official API, an upload-session-log switch is on by default. Set the auxiliary model to `primary` to keep helper tasks on your own model (per `docs/user/guide/providers.md`, checked 2026-12-24).
- **An anonymous ID file is written on first launch** (`$DSH_HOME/.anonymous-user-id`) unless uploads are disabled.
- **Run `npx` or `npm install` in a project folder.** In testing, `npm install` in a folder with no `package.json` installed into the home folder's `package.json` instead, adding hundreds of packages there.

---

## Resources

- **Repo:** https://github.com/deepseek-ai/deepseek-harness
- **Docs:** https://deepseek-harness.github.io/deepseek-harness/
- **Safety notice:** https://github.com/deepseek-ai/deepseek-harness/blob/master/SAFETY.md
- **Models guide:** https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/guide/providers.md
- **npm:** https://www.npmjs.com/package/@deepseek-ai/dsh
- **Discord:** https://discord.gg/4MrtZUhpxg
