---
id: ATL132
type: Tool
title: "LuLu"
description: "A free, open-source firewall for macOS that alerts you to outgoing connections, so you can see and block what your AI tools send out."
resource: https://objective-see.org/products/lulu.html
name: LuLu
homepage: https://objective-see.org/products/lulu.html
repo: https://github.com/objective-see/LuLu
license: GPL 3.0
platforms: [macOS]
needs-gpu: false
ram: minimal
difficulty: 1
interface: Menu bar app + alert windows
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [firewall, privacy, security, macos, network, mac-only]
---

# LuLu

> **What it is.** A free, open-source firewall for macOS that alerts you to outgoing connections, so you can see and block what your AI tools send out. **Mac only.**

> **Why it exists.** The firewall built into macOS only blocks incoming connections. LuLu, from Objective-See, watches the other direction: when an app tries to connect out for the first time, it asks you to allow or block it (per https://objective-see.org/products/lulu.html, checked 2026-12-24). For local AI, that is the quickest way to check whether a "local" tool is quietly calling home.

---

## What it does for a business

**Use it for.** Checking a new AI tool before you trust it with client files. Install the tool, run it with LuLu on, and see every server it tries to reach: update checks, analytics, model downloads or uploads. Block what you do not want and keep the rule. It is also a general guard against unknown apps sending data out.

**What it saves.** Free and open source. Paid alternatives with similar alerts cost a licence fee.

**Your files.** LuLu runs entirely on your Mac. It does not send your traffic anywhere.

---

## Stop here if…

- You are on Windows or Linux. LuLu is macOS only. See Closest alternatives.
- You are on an old macOS 15.x. The site says Apple broke parts of networking in the first macOS 15.0 release and asks for at least 15.3. It supports macOS 10.15 and newer overall.
- You need to block browsers by host name. On macOS this only works for apps that use Apple's networking frameworks; Chrome can only be blocked by IP address (per the LuLu page, checked 2026-12-24).

---

## Try it in 60 seconds

```bash
brew install --cask lulu
```

Or download `LuLu.dmg` from https://objective-see.org/products/lulu.html and drag LuLu.app into Applications. Launch it from Applications and follow the approval steps. The latest release is v4.6.0, 27 November 2026 (per https://github.com/objective-see/LuLu/releases, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

1. Install with Homebrew (above) or the DMG. LuLu must run from `/Applications`.
2. On first launch, macOS asks you to approve LuLu's **System Extension** and **Network Filter**. Click **Open System Settings**, then allow LuLu in each prompt. This is driven by macOS and takes a few clicks.
3. Keep the default options: they allow Apple's software and apps you already have, so you are only asked about new ones.
4. LuLu then starts at each login and sits in the menu bar.

If you are reinstalling, quit LuLu from its menu bar item first, or the install fails with "LuLu.app is in use".

### Windows

Not available. LuLu is Mac only.

### Linux

Not available. LuLu is Mac only.

---

## First commands that prove it works

```bash
# from a terminal, make a new outgoing connection
curl -sI https://example.com
```

If `curl` has not been allowed before, a LuLu alert names the program, the address and the port, with **Allow** and **Block**. Open the menu bar item, then **Rules**, to see what you have allowed and blocked.

---

## What you can build

- A privacy check for every new AI tool: run it once with alerts on and write down what it contacts
- A "local only" setup where your model server and agents may talk to localhost and nothing else
- Block lists loaded from a file or URL, which LuLu reloads when they change (a local file at once, a remote list once a day)

---

## Line of Ten verdict

We tested it and we recommend it for anyone running AI tools on a Mac. Alerts are clear, rules are easy to change, and it shows straight away when a tool that says "local" opens an outside connection.

Use it as a watch window when you try a new tool, then leave it running. Keep the default rules for Apple and existing apps, or the first day is a flood of alerts. Passive mode applies your rules with no alerts when you want quiet, but new connections then follow the passive setting, so check the Rules list now and then.

---

## Pairs with

- [[Ollama]] and [[LM Studio]] - check what a local model server contacts
- [[Goose]], [[DeepSeek Harness]] and other agents - see their outside requests for yourself
- [[Docker]] - containers are another way to fence a tool off

---

## Closest alternatives

- **Little Snitch** - a paid, closed-source macOS firewall with similar alerts. [Homepage](https://www.obdev.at/products/littlesnitch/)
- **OpenSnitch** - an open-source application firewall for Linux. [Repo](https://github.com/evilsocket/opensnitch)
- **simplewall** - an open-source firewall front end for Windows. [Repo](https://github.com/henrypp/simplewall)

---

## Gotchas

- **Approval is a few steps.** If you skip the System Extension or Network Filter prompt, LuLu cannot filter anything. Approve both.
- **Host-name blocks miss some browsers.** Chrome and others that do not use Apple's frameworks can only be blocked by IP address. Safari and Firefox are not affected, per the site.
- **Blocking a tool can break it quietly.** A blocked model download or licence check may show up as a vague error in the tool, not as a LuLu message.
- **Uninstall from LuLu itself.** Use the menu bar item's uninstall option; it asks for your password.
- **It watches outgoing traffic only.** Keep the macOS firewall on for incoming connections.

---

## Resources

- **Homepage and guide:** https://objective-see.org/products/lulu.html
- **Repo:** https://github.com/objective-see/LuLu
- **Releases:** https://github.com/objective-see/LuLu/releases
- **Maker:** https://objective-see.org
