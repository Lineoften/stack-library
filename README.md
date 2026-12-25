# The Stack Library

A guide to open source AI tools that run on your own computer, from [Line of Ten](https://lineoften.com).
It covers 22 kinds of tool, names our picks, says what to skip, and gives install steps for macOS, Windows and Linux.

## Get it

Download the newest zip from [Releases](https://github.com/Lineoften/stack-library/releases/latest), unzip it and open
**READ ME FIRST.md**. It reads best in Obsidian (free): "Open folder as vault", then start at **00 Index**.

## How it stays current

- **Every week** a check tests every link in the library and opens an issue listing any that are broken.
- **Every month** a check lists the cards not reviewed for 90 days, in an issue.
- Changes come in as pull requests and go in only once Line of Ten approves them.
- Each approved version is tagged and published as a release with its own zip.

## Releasing a version

1. Change the line `Version X.Y.Z.` in `READ ME FIRST.md` and `The Stack Library/README.md`.
2. Commit, then tag and push: `git tag vX.Y.Z && git push origin vX.Y.Z`.
3. The release check builds `stack-library-X.Y.Z.zip` and publishes the release. It stops if the tag and the version line differ.

To build the zip on your own computer: `scripts/build_zip.sh X.Y.Z` (it lands in `dist/`).

## Licence

The words are under CC BY-SA 4.0 (see `The Stack Library/LICENSE.md`). Each tool has its own licence, set by its makers.
