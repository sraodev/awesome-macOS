#!/usr/bin/env python3
"""Checks the entries in README.md: format, order, duplicates and contents."""
import re
import sys
from pathlib import Path

ENTRY = re.compile(r"^- \[([^\]]+)\]\((https://[^)\s]+)\)(?: !\[Stars\]\(([^)\s]+)\))? - (\S.*)$")
REPO = re.compile(r"https://github\.com/([^/\s]+/[^/\s#]+)/?$")
BADGE = "https://img.shields.io/github/stars/{}?style=flat&label=%E2%98%85&color=555"
# Several tools on one site, most of them with their own repository.
NO_LABEL = {"Objective-See"}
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
            problems.append((number, "write it like the example in CONTRIBUTING.md"))
            continue
        name, link, badge, description = match.groups()
        repo = REPO.match(link)
        if repo and (badge or "").casefold() != BADGE.format(repo[1]).casefold():
            wanted = f"![Stars]({BADGE.format(repo[1])})"
            problems.append((number, f"{name}: after the link, put {wanted}"))
        if not repo and not badge and name not in NO_LABEL and not description.startswith("Closed source. "):
            problems.append((number, f'{name}: start the description with "Closed source.", or link to the source code'))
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
