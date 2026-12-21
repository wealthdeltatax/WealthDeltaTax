#!/usr/bin/env python3
"""457r: report which wanted source files are in research/drop/.

A wanted item counts as present when a file in research/drop/ (any subfolder)
has the expected file name, or starts with its code (D05, P12 ...) followed by
a non-alphanumeric character, or has the expected name's stem. Extension does
not matter. Prints a table; --write puts it in research/drop/STATUS.md.
"""
import csv
import re
import sys
from pathlib import Path

DROP = Path(__file__).resolve().parents[2] / "research" / "drop"
SKIP = {"README.md", "WANTED.csv", "STATUS.md"}


def load():
    with open(DROP / "WANTED.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def present(item, files):
    stem = Path(item["file_name"]).stem.lower()
    code = item["code"].lower()
    for p in files:
        n = p.name.lower()
        if n == item["file_name"].lower() or p.stem.lower() == stem:
            return p
        if re.match(re.escape(code) + r"(?![a-z0-9])", n):
            return p
    return None


def report():
    files = [p for p in DROP.rglob("*") if p.is_file() and p.name not in SKIP]
    items = load()
    lines = ["| code | priority | state | file | rows |", "|---|---|---|---|---|"]
    have = 0
    for it in items:
        p = present(it, files)
        have += bool(p)
        lines.append("| {} | {} | {} | {} | {} |".format(
            it["code"], it["priority"], "HAVE" if p else "missing",
            p.name if p else it["file_name"], len(it["settles_rows"].split())))
    lines.append("")
    lines.append(f"{have} of {len(items)} wanted files present.")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    out = report()
    if "--write" in sys.argv:
        (DROP / "STATUS.md").write_text("# Drop folder status\n\n" + out, encoding="utf-8")
    print(out)
