"""Refresh only the generated package table from the published index."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def packages():
    # The flat index contains every architecture, including "all", once.
    for block in (ROOT / "Packages").read_text().strip().split("\n\n"):
        fields = dict(line.split(": ", 1) for line in block.splitlines()
                      if not line.startswith((" ", "\t")) and ": " in line)
        yield fields["Package"], fields["Version"], fields["Architecture"]


def main():
    rows = sorted(set(packages()), key=lambda row: (row[0].casefold(), row))
    if not rows or any(not field for row in rows for field in row):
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
        "| Package | Version | Architecture |",
        "| --- | --- | --- |",
    ]
    lines.extend(f"| `{name}` | `{version}` | `{arch}` |" for name, version, arch in rows)
    updated = before + start + "\n\n" + "\n".join(lines) + "\n\n" + end + after
    if updated != original:
        if "--check" in sys.argv:
            raise SystemExit("Package list is stale. Run python3 scripts/update-readme.py")
        path.write_text(updated)


if __name__ == "__main__":
    main()
