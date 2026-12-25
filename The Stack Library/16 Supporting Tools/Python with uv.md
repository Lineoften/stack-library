---
id: ATL061
type: Tool
title: "Python with uv"
description: "Python is the programming language most AI tools are built in. uv is the modern, fast package manager that makes Python projects easy to set up and maintain."
resource: https://www.python.org / https://docs.astral.sh/uv/
name: Python with uv
homepage: https://www.python.org / https://docs.astral.sh/uv/
repo: https://github.com/astral-sh/uv
license: Python - PSF; uv - MIT / Apache 2.0
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: minimal for Python; tool-dependent
difficulty: 1
interface: CLI
status: in-production
first-added: 2026-05-17
last-reviewed: 2026-11-10
tags: [runtime, python, foundation, package-manager]
---

# Python with uv

> **What it is.** Python is the programming language most AI tools are built in. uv is the modern, fast package manager that makes Python projects easy to set up and maintain.

> **Why this card.** Many tools in the Stack Library - [[11 Coding Agents/Aider|Aider]], [[05 Transcription/WhisperX|WhisperX]], [[12 Document & OCR/Marker|Marker]], [[15 Agent Frameworks/smolagents|smolagents]], parts of [[03 Image Generation/ComfyUI|ComfyUI]] - install via Python's package manager. The traditional pip + venv flow works but is slow and fiddly. **uv** (from Astral, the makers of Ruff) is 10-100x faster and handles environments cleanly. In 2026, uv has become the default modern Python toolchain.

> **Ownership note (2026-11-10).** Astral agreed to join OpenAI as part of the Codex team (announced 2026-03-19, https://astral.sh/blog). uv is still MIT / Apache 2.0; latest release 0.13.7 (2026-11-03).

---

## What it does for a business

**Use it for.** The language most AI tools are built in, and a fast, tidy way to install their dependencies without breaking the rest of the computer.

**What it saves.** Free. It saves hours of setup trouble and keeps each tool in its own tidy environment.

**Your files.** Setting up downloads packages. It does not send your files anywhere.

---

## Stop here if…

- You don't plan to install any Python-based AI tools - but you almost certainly will
- You're already happy with conda or poetry - no need to switch

---

## Try it in 60 seconds

```bash
# install uv (also installs Python if you don't have it)
curl -LsSf https://astral.sh/uv/install.sh | sh

# verify
uv --version

# install Python (uv-managed)
uv python install 3.12

# create a venv with one command
uv venv

# install a package
uv pip install aider-chat
```

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

### macOS

**Python:**
```bash
# via Homebrew
brew install python@3.12

# or let uv manage Python versions for you (recommended)
curl -LsSf https://astral.sh/uv/install.sh | sh
uv python install 3.12
```

**uv:**
```bash
# official installer
curl -LsSf https://astral.sh/uv/install.sh | sh

# or via Homebrew
brew install uv
```

### Windows

**Python:**
```powershell
winget install Python.Python.3.12
# or let uv install Python:
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv python install 3.12
```

**uv:**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
# or via winget
winget install astral-sh.uv
```

### Linux

**Python:**
```bash
# Debian/Ubuntu
sudo apt install python3.12 python3.12-venv

# Fedora
sudo dnf install python3.12

# or let uv install Python
curl -LsSf https://astral.sh/uv/install.sh | sh
uv python install 3.12
```

**uv:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## First commands that prove it works

### The modern uv workflow

```bash
# create a new project directory
mkdir my-ai-project
cd my-ai-project

# create a venv (much faster than python -m venv)
uv venv

# activate (same as a regular venv)
source .venv/bin/activate          # macOS / Linux
.venv\Scripts\activate             # Windows

# install packages (10-100x faster than pip)
uv pip install aider-chat whisperx marker-pdf

# list installed
uv pip list

# freeze for reproducibility
uv pip freeze > requirements.txt

# reinstall from a requirements file
uv pip install -r requirements.txt
```

### Project-aware mode (uv as a poetry alternative)

```bash
# init a new project with a pyproject.toml
uv init my-project
cd my-project

# add dependencies
uv add aider-chat
uv add --dev pytest

# run something in the project's env (no manual activate)
uv run python script.py
uv run pytest
```

---

## What it enables

- Installing [[11 Coding Agents/Aider|Aider]], [[05 Transcription/WhisperX|WhisperX]], [[12 Document & OCR/Marker|Marker]], [[07 Audio Production/audio-separator|audio-separator]], [[15 Agent Frameworks/smolagents|smolagents]], [[13 Evaluation & Testing/Promptfoo|Promptfoo]] (Node uses similar patterns), and many more
- Running [[03 Image Generation/ComfyUI|ComfyUI]] from source
- Setting up [[01 Local LLM Runtimes/MLX|MLX]] on Apple Silicon
- Any Python-based AI tool you'll encounter

---

## Line of Ten verdict

Python is non-negotiable for AI work. uv is the right way to manage it in 2026.

Why uv specifically:
- **Speed.** A `pip install torch` on a slow machine can take minutes; `uv pip install torch` takes seconds. Compounds across hundreds of installs.
- **Reliability.** Better dependency resolution than pip. Fewer "cannot resolve dependencies" errors.
- **Python version management.** `uv python install 3.11` and `uv python install 3.12` coexist cleanly. No need for pyenv on top.
- **Single binary.** No bootstrapping. No Python required to install uv itself.

`uv` can replace `pip + venv + pyenv + sometimes poetry` on its own. Less to learn, less to maintain.

The catch: some AI tool docs still say "pip install ...". uv's `uv pip install ...` is a drop-in replacement - works the same, just faster.

---

## Pairs with

- [[Package Managers]] - Python often installed via brew/winget/apt; uv installed similarly
- [[Git]] - needed for cloning Python tools from source
- [[Docker]] - alternative path that avoids Python environment juggling

---

## Closest alternatives

- **pip + venv** - The traditional Python toolchain. Slower, more steps.
- **Poetry** - Project-focused, slower than uv. [Homepage](https://python-poetry.org)
- **pipx** - Install Python CLI tools globally with isolation. Good for things like Aider. [Homepage](https://pipx.pypa.io)
- **conda / mamba** - Heavier, includes binary dependencies (C libs). Useful for some scientific tools.
- **pyenv** - Python version manager. Less needed with uv (which handles versions natively).
- **Rye** - Astral's earlier project; uv is now the future.

---

## Gotchas

- **Don't `pip install` globally.** Always work in a venv. Globally installed packages cause version conflicts forever.
- **Activate the venv before running.** A common mistake: `pip install X` then immediately `python script.py` outside the venv. Activate first.
- **`uv pip install` works inside a venv.** Same as pip, just faster. Most existing docs work as-is.
- **Python version matters.** Some tools need exactly Python 3.10 or 3.11 - check before installing. uv makes switching easy.
- **PATH issues on Mac.** Python from Homebrew may conflict with system Python. Use `which python3` to verify. Better: use uv-managed Python and avoid this entirely.
- **Disk space.** Each venv is ~50-500MB of dependencies. For many projects, this adds up. uv's caching helps.

---

## Resources

- **Python homepage:** https://www.python.org
- **uv docs:** https://docs.astral.sh/uv/
- **uv repo:** https://github.com/astral-sh/uv
- **Real Python (tutorials):** https://realpython.com
- **PEP 668 (why you shouldn't install system-wide):** https://peps.python.org/pep-0668/
