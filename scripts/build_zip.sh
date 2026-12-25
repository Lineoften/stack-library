#!/usr/bin/env bash
# Builds dist/stack-library-VERSION.zip with the top folder "The Stack Library VERSION".
# Usage: scripts/build_zip.sh 0.17.0
set -euo pipefail
version="${1:?give the version, for example 0.17.0}"
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "version must look like 0.17.0" >&2; exit 1; }
root="$(cd "$(dirname "$0")/.." && pwd)"
for f in "READ ME FIRST.md" "The Stack Library/README.md"; do
  grep -qF "Version $version." "$root/$f" || { echo "\"$f\" does not say Version $version." >&2; exit 1; }
done
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
top="$work/The Stack Library $version"
mkdir -p "$top"
cp -R "$root/READ ME FIRST.md" "$root/The Stack Library" "$root/stack-library-installer" "$top/"
find "$top" -name .DS_Store -delete
mkdir -p "$root/dist"
out="$root/dist/stack-library-$version.zip"
rm -f "$out"
(cd "$work" && zip -qrX "$out" "The Stack Library $version")
echo "$out"
