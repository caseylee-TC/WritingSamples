"""Rebuild the open source contributions list in README.md.

Each case study in OpenSourceContributions/ must start with a heading of the form:

    # [Project name](https://github.com/owner/repo)

followed by a short summary paragraph (one or two sentences) before the first
"## " section. The summary is shown as a nested bullet under the project in the README; a case
study without one is still listed, with a warning.

The list is written between the CONTRIBUTIONS:START and CONTRIBUTIONS:END
markers in README.md. Anything outside the markers is left untouched.
"""

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
FOLDER = ROOT / "OpenSourceContributions"
START = "<!-- CONTRIBUTIONS:START -->"
END = "<!-- CONTRIBUTIONS:END -->"
HEADING = re.compile(r"^#\s*\[(?P<name>[^\]]+)\]\((?P<url>[^)]+)\)")
SECTION_HEADING = re.compile(r"^## Open Source contributions.*$", re.MULTILINE | re.IGNORECASE)


def ordinal(day: int) -> str:
    suffix = "th" if 11 <= day % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    return f"{day}{suffix}"


def read_entry(path: Path):
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    lines = [line for line in lines if line]
    match = HEADING.match(lines[0]) if lines else None
    if not match:
        print(f"Skipped {path.name}: first line is not '# [Name](repo-url)'", file=sys.stderr)
        return None

    summary_lines = []
    for line in lines[1:]:
        if line.startswith("#"):
            break
        summary_lines.append(line)
    summary = " ".join(summary_lines)
    if not summary:
        print(f"Warning: {path.name} has no summary paragraph under its heading", file=sys.stderr)
    return match["name"].strip(), match["url"].strip(), summary


def main() -> int:
    entries = []
    for path in sorted(FOLDER.glob("*.md")):
        entry = read_entry(path)
        if entry:
            name, url, summary = entry
            link = f"{FOLDER.name}/{path.name}"
            line = f"- [{name}]({url}) ([Case Study]({link}))"
            if summary:
                line += f"\n    - {summary}"
            entries.append((name.lower(), line))

    block = "\n".join(line for _, line in sorted(entries))
    readme = README.read_text(encoding="utf-8")

    if START not in readme or END not in readme:
        print(f"README.md needs {START} and {END} markers.", file=sys.stderr)
        return 1

    before, rest = readme.split(START, 1)
    old_block, after = rest.split(END, 1)
    if old_block.strip() == block.strip():
        print("README.md already up to date.")
        return 0

    today = date.today()
    stamp = f"{ordinal(today.day)} {today:%B %Y}"
    before, count = SECTION_HEADING.subn(f"## Open Source contributions (last updated {stamp})", before)
    if count == 0:
        print("Could not find the '## Open Source contributions' heading.", file=sys.stderr)
    updated = f"{before}{START}\n{block}\n{END}{after}"

    README.write_text(updated, encoding="utf-8", newline="\n")
    print(f"README.md updated with {len(entries)} contributions (dated {stamp}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
