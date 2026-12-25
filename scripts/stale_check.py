"""Lists cards whose last-reviewed date is older than a number of days.

Usage: python3 scripts/stale_check.py [days]   (default 90)
Prints a Markdown report. Exit code 0 always; the report says if nothing is stale.
"""
import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "The Stack Library"
FIELD = re.compile(r"^(last-reviewed|status|title):\s*\"?([^\"\n]*)\"?\s*$", re.M)


def frontmatter(text):
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    return {k: v.strip() for k, v in FIELD.findall(text[4:end])}


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 90
    today = datetime.date.today()
    stale, undated = [], []
    for path in sorted(ROOT.rglob("*.md")):
        meta = frontmatter(path.read_text(encoding="utf-8"))
        if "last-reviewed" not in meta or meta.get("status") == "archived":
            continue
        rel = path.relative_to(ROOT.parent)
        try:
            reviewed = datetime.date.fromisoformat(meta["last-reviewed"])
        except ValueError:
            undated.append(f"- `{rel}`: last-reviewed is `{meta['last-reviewed']}`, not a date")
            continue
        age = (today - reviewed).days
        if age > days:
            stale.append((age, f"- `{rel}`: {meta.get('status', 'no status')}, last reviewed {reviewed} ({age} days)"))
    print(f"# Cards not reviewed in {days} days\n")
    print(f"Checked on {today}.\n")
    if not stale and not undated:
        print("Nothing is stale.")
        return
    for _, line in sorted(stale, reverse=True):
        print(line)
    for line in undated:
        print(line)
    print("\nCheck each tool's own site, fix the card, then set last-reviewed to the day you checked it.")


if __name__ == "__main__":
    main()
