#!/usr/bin/env python3
"""Checks the entries in README.md: format, order, duplicates and contents."""
import re
import sys
from pathlib import Path

ENTRY = re.compile(r"^- \[([^\]]+)\]\((https://[^)\s]+)\) - (\S.*)$")
NOT_LISTS = {"Contents", "Add your app", "Thank you", "License"}


def check(text):
    problems, sections, contents = [], {}, []
    section, names, links = None, {}, {}
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
            if section not in NOT_LISTS:
                sections[section] = []
            continue
        if section == "Contents" and line.startswith("- ["):
            contents.append(line[3:line.index("]")])
        if not re.match(r"\s*[-*+] ", line) or section is None or section in NOT_LISTS:
            continue
        match = ENTRY.match(line)
        if not match:
            problems.append((number, "write it as: - [App Name](https://link) - What it does."))
            continue
        name, link, description = match.groups()
        words = description.removesuffix("🔓").rstrip()
        if not words.endswith((".", "!", "?")):
            problems.append((number, f"{name}: end the description with a period"))
        for key, seen, what in (
            (name.casefold(), names, "name"),
            (link.casefold().rstrip("/"), links, "link"),
        ):
            if key in seen:
                problems.append((number, f"{name}: same {what} as line {seen[key]}"))
            seen.setdefault(key, number)
        entries = sections[section]
        if entries and name.casefold() < entries[-1].casefold():
            problems.append((number, f"{name}: goes before {entries[-1]} (alphabetical order)"))
        entries.append(name)
    if contents != list(sections):
        problems.append((1, "the contents and the category headings do not match"))
    problems += [(1, f"{name}: this category is empty") for name, e in sections.items() if not e]
    return problems, sum(map(len, sections.values()))


if __name__ == "__main__":
    readme = Path(__file__).resolve().parent.parent / "README.md"
    found, count = check(readme.read_text(encoding="utf-8"))
    for number, message in found:
        print(f"::error file=README.md,line={number}::{message}")
    print(f"{count} entries, {len(found)} problems")
    sys.exit(bool(found))
