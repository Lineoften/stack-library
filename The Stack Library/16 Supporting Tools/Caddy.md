---
id: ATL133
type: Tool
title: "Caddy"
description: "An open-source web server and reverse proxy with automatic HTTPS: the simple way to put a local AI tool behind a real web address."
resource: https://caddyserver.com
name: Caddy
homepage: https://caddyserver.com
repo: https://github.com/caddyserver/caddy
license: Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: minimal
difficulty: 2
interface: CLI + Caddyfile (config file) + JSON API
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [web-server, reverse-proxy, https, server, infrastructure]
---

# Caddy

> **What it is.** An open-source web server and reverse proxy with automatic HTTPS. It is the simple way to put a local AI tool behind a real web address.

> **Why it exists.** Serving a web app safely used to mean configuring nginx or Apache and then getting and renewing TLS certificates by hand. Caddy does HTTPS by default: it gets certificates from Let's Encrypt or ZeroSSL for public names, and runs its own local certificate authority for internal names and IP addresses (per https://github.com/caddyserver/caddy, checked 2026-12-24). It is one Go program with no outside dependencies.

---

## What it does for a business

**Use it for.** Putting a self-hosted tool on your own domain with HTTPS: a chat interface such as [[Open WebUI]], a voice or chat agent's web endpoint, an internal dashboard, or a static website. Caddy sits in front, takes the public traffic and passes it to the app on a local port.

**What it saves.** Free and open source. No paid certificates and no hours spent on certificate renewals.

**Your files.** Caddy runs on your own server and only passes on the traffic you point at it.

---

## Stop here if…

- Everything you run is for you, on your own computer. You do not need a web server; use `localhost`.
- You want a private tunnel to your home machine with no open ports. Look at a VPN-style tool such as Tailscale instead.
- You need third-party plugins from a package manager. The official packages ship standard modules only; plugins need a custom build with `xcaddy` (per https://caddyserver.com/docs/install, checked 2026-12-24).

---

## Try it in 60 seconds

```bash
# macOS (community-maintained Homebrew formula)
brew install caddy

# send localhost:2080 to an app on port 9000
caddy reverse-proxy --from :2080 --to :9000
```

Then `curl -v 127.0.0.1:2080` reaches the app. Command per https://caddyserver.com/docs/quick-starts/reverse-proxy, checked 2026-12-24. The latest release is v2.11.9, 5 November 2026 (per https://github.com/caddyserver/caddy/releases, checked 2026-12-24).

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

```bash
brew install caddy
```

Or download the binary from https://github.com/caddyserver/caddy/releases and put it on your PATH.

### Windows

```powershell
choco install caddy
# or
scoop install caddy
```

Both are community-maintained, per the install page. The docs note you may need to adjust Windows firewall rules to accept outside connections.

### Linux

Debian and Ubuntu, from Caddy's official package repository:

```bash
sudo apt install -y debian-keyring debian-archive-keyring apt-transport-https curl
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | sudo gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | sudo tee /etc/apt/sources.list.d/caddy-stable.list
sudo chmod o+r /usr/share/keyrings/caddy-stable-archive-keyring.gpg
sudo chmod o+r /etc/apt/sources.list.d/caddy-stable.list
sudo apt update
sudo apt install caddy
```

The package starts Caddy as a systemd service named `caddy` (per https://caddyserver.com/docs/install, checked 2026-12-24). Fedora, Arch and Docker images are on the same page.

---

## First commands that prove it works

A `Caddyfile` for a real domain, with the app on port 9000:

```
example.com {
    reverse_proxy :9000
}
```

```bash
caddy validate --config Caddyfile
caddy run --config Caddyfile
```

Point the domain's DNS at the server and open ports 80 and 443. Caddy gets the certificate on its own, and `https://example.com` reaches your app. On a Debian package install, edit `/etc/caddy/Caddyfile` and run `sudo systemctl reload caddy`.

---

## What you can build

- A self-hosted chat interface on your own domain, with HTTPS
- One server hosting several tools, each on its own subdomain
- A public web endpoint for an agent or webhook, with the app itself only listening on localhost
- A static site or file share with HTTPS and almost no config

---

## Line of Ten verdict

We tested it and we recommend it as the default web server for self-hosted AI tools. The Caddyfile is short enough to read at a glance, and automatic HTTPS removes the most common way small servers break: an expired certificate.

Keep the app itself listening on `127.0.0.1` and let only Caddy face the internet. Check a config with `caddy validate` before you reload it. For anything more than a simple proxy, read the reverse proxy guide on timeouts and headers.

---

## Pairs with

- [[Open WebUI]] - a chat interface to publish on your own domain
- [[Docker]] - run Caddy and your apps as containers
- [[Ollama]] - keep the model server on localhost behind your app

---

## Closest alternatives

- **nginx** - the most common web server; more manual TLS setup. [Homepage](https://nginx.org)
- **Traefik** - a reverse proxy built around containers. [Repo](https://github.com/traefik/traefik)
- **Tailscale** - private access with no public server. [Homepage](https://tailscale.com)

---

## Gotchas

- **Ports 80 and 443 must be reachable** for public certificates. A closed port is the usual reason HTTPS does not start.
- **Low ports need permission.** Binding to 80 or 443 may need extra rights; the Linux package handles this for you.
- **Local HTTPS uses Caddy's own authority.** For `localhost` and internal names, browsers trust it only after Caddy installs its root certificate, which may ask for your password.
- **Homebrew, Chocolatey and Scoop builds are community-maintained.** The official builds are the release binaries and the Linux packages.
- **Reload, do not restart, after edits.** A reload keeps the server up; a broken config is refused and the old one keeps running.

---

## Resources

- **Homepage:** https://caddyserver.com
- **Docs:** https://caddyserver.com/docs/
- **Install:** https://caddyserver.com/docs/install
- **Reverse proxy quick start:** https://caddyserver.com/docs/quick-starts/reverse-proxy
- **Repo:** https://github.com/caddyserver/caddy
- **Forum:** https://caddy.community
