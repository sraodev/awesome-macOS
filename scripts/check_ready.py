#!/usr/bin/env python3
"""Checks linked GitHub projects against the readiness rules in CONTRIBUTING.md.

Usage: check_ready.py [OLD_README]

Problems with entries that are not in OLD_README are errors, and the others are warnings.
Only facts that GitHub knows are checked. A person still has to read the project's page.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ENTRY = re.compile(r"^- \[([^\]]+)\]\(https://github\.com/([^/)\s]+/[^/)\s#]+)/?\)(?: !\[Stars\]\([^)\s]+\))? - ", re.M)
MIN_AGE = timedelta(days=30)
MAX_QUIET = timedelta(days=365)


def get(path):
    request = urllib.request.Request(f"https://api.github.com/{path}")
    request.add_header("Accept", "application/vnd.github+json")
    if os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(request, timeout=30) as answer:
        return json.load(answer)


def date(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def all_releases(repo, fetch):
    found = []
    for page in range(1, 11):
        some = fetch(f"repos/{repo}/releases?per_page=100&page={page}")
        found += [r for r in some if not r["draft"] and r["published_at"]]
        if len(some) < 100:
            break
    return found


def problems(repo, fetch=get, now=None):
    now = now or datetime.now(timezone.utc)
    about, found = fetch(f"repos/{repo}"), []
    if not about.get("license"):
        found.append("no license found")
    if about["archived"]:
        found.append("the project is archived")
    elif now - date(about["pushed_at"]) > MAX_QUIET:
        found.append(f"no changes since {about['pushed_at'][:10]}")
    releases = all_releases(repo, fetch)
    if not releases:
        found.append("no GitHub releases, so check by hand how people install it")
        return found
    first = min(date(r["published_at"]) for r in releases)
    if now - first < MIN_AGE:
        ready = (first + MIN_AGE).date()
        found.append(f"first released on {first.date()}, less than 30 days ago (ready on {ready})")
    if all(r["prerelease"] for r in releases):
        found.append("only pre-releases so far")
    return found


def main():
    root = Path(__file__).resolve().parent.parent
    entries = ENTRY.findall((root / "README.md").read_text(encoding="utf-8"))
    old = None
    if len(sys.argv) > 1:
        old = Path(sys.argv[1]).read_text(encoding="utf-8").casefold()
    errors = warnings = 0
    for name, repo in entries:
        is_new = old is not None and not re.search(
            re.escape(f"github.com/{repo}".casefold()) + r"(?![\w.-])", old)
        try:
            found = problems(repo)
        except (urllib.error.URLError, TimeoutError) as error:
            found, is_new = [f"could not be checked ({error})"], False
        for problem in found:
            print(f"::{'error' if is_new else 'warning'} file=README.md::{name}: {problem}")
            errors += is_new
            warnings += not is_new
    print(f"{len(entries)} GitHub projects, {errors} errors, {warnings} warnings")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
