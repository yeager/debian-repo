"""Refresh only the generated package table from the published index."""
from pathlib import Path
import sys
import html
import json
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]


def packages():
    # The flat index contains every architecture, including "all", once.
    for block in (ROOT / "Packages").read_text().strip().split("\n\n"):
        fields = dict(line.split(": ", 1) for line in block.splitlines()
                      if not line.startswith((" ", "\t")) and ": " in line)
        yield (fields["Package"], fields["Version"], fields["Architecture"],
               fields["Description"], fields.get("Homepage", ""), fields["Filename"])


DETAILS = json.loads((ROOT / "maintenance/package-details.json").read_text())
RELEASES = {item["name"]: item["repo"] for item in
            json.loads((ROOT / "maintenance/release-assets.json").read_text())}
MIRROR = "yeager/debian-repo"


def render(row):
    name, version, arch, summary, homepage, filename = row
    info = DETAILS.get(name, {})
    text = " ".join(info.get("description", summary).split())
    text = html.escape(text, quote=False).replace("|", "&#124;").replace("`", "&#96;")
    match = re.match(r"https?://github[.]com/([\w.-]+/[\w.-]+)", homepage)
    source = info.get("repository") or (match[1].removesuffix(".git") if match else
                                        RELEASES.get(Path(filename).name))
    if source and source != MIRROR and not info.get("mirror"):
        if not re.fullmatch(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+", source):
            raise ValueError(f"Invalid GitHub repository for {name}")
        link = f"[{source}](https://github.com/{source})"
    else:
        path = quote(filename.removeprefix("./"))
        link = f"[Package mirror](https://github.com/{MIRROR}/blob/main/{path})"
    return f"| `{name}` | `{version}` | `{arch}` | {text} | {link} |"


def main():
    rows = sorted(set(packages()), key=lambda row: (row[0].casefold(), row))
    if not rows or any(not field for row in rows for field in row[:4]):
        raise ValueError("Empty or invalid package index")
    path = ROOT / "README.md"
    original = path.read_text()
    start = "<!-- package-list:start -->"
    end = "<!-- package-list:end -->"
    if original.count(start) != 1 or original.count(end) != 1:
        raise ValueError("Expected one package list marker pair")
    before, tail = original.split(start)
    _, after = tail.split(end)
    lines = [
        f"**{len(rows)} package entries** from the APT index. Updated automatically on each import.",
        "",
        "Package mirror links point to the packaged file when no public source repository is known.",
        "",
        "| Package | Version | Architecture | Description | GitHub |",
        "| --- | --- | --- | --- | --- |",
    ]
    lines.extend(render(row) for row in rows)
    updated = before + start + "\n\n" + "\n".join(lines) + "\n\n" + end + after
    if updated != original:
        if "--check" in sys.argv:
            raise SystemExit("Package list is stale. Run python3 scripts/update-readme.py")
        path.write_text(updated)


if __name__ == "__main__":
    main()
