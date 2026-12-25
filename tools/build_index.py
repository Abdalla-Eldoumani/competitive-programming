"""Regenerate the README table and the per-platform problem indexes.

The tree gives the problem list, extensions give the language, and git history
gives the day each folder was added. Problems stay in one flat folder per
platform because moving one between topics would break every link to it.

    python tools/build_index.py           rewrite the generated files
    python tools/build_index.py --check   fail if they are stale (CI)
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.parse

import repo

REPO = repo.REPO
PLATFORMS = repo.platforms()

BEGIN = "<!-- BEGIN GENERATED: {} -->"
END = "<!-- END GENERATED: {} -->"

# Folder name to problem id and rating. A folder that isn't in here gets a dash.
with open(os.path.join(REPO, "tools", "codeforces.json"), encoding="utf-8") as fh:
    CODEFORCES = json.load(fh)


class Problem:
    def __init__(self, platform: str, name: str, sources: list[str], images: list[str]):
        self.platform = platform
        self.name = name
        self.sources = sources
        self.images = images
        self.added: dt.date | None = None

    @property
    def path(self) -> str:
        return f"{self.platform}/problems/{self.name}"

    @property
    def languages(self) -> list[str]:
        seen = []
        for src in self.sources:
            lang = repo.language(src)
            if lang not in seen:
                seen.append(lang)
        return seen


def collect() -> list[Problem]:
    problems = []
    for platform in PLATFORMS:
        base = os.path.join(REPO, platform, "problems")
        if not os.path.isdir(base):
            continue
        for name in sorted(os.listdir(base), key=str.lower):
            full = os.path.join(base, name)
            if not os.path.isdir(full):
                continue
            files = sorted(os.listdir(full))
            images = [f for f in files if repo.kind(f) == "image"]
            sources = [f for f in files if repo.kind(f) == "source"]
            if sources:
                problems.append(Problem(platform, name, sources, images))
    return problems


def added_dates() -> dict[str, dt.date]:
    """Map each problem directory to the date its first file landed in git.

    Renames are followed, so tidying a folder's name does not reset its date.
    """
    out = subprocess.run(
        ["git", "-c", "core.quotepath=false", "log", "--reverse", "-M",
         "--name-status", "--format=C|%ct"],
        cwd=REPO, capture_output=True, encoding="utf-8", errors="replace", check=True,
    ).stdout

    dates: dict[str, dt.date] = {}
    stamp = None
    for line in out.splitlines():
        if line.startswith("C|"):
            stamp = dt.datetime.fromtimestamp(int(line[2:]), dt.timezone.utc).date()
            continue
        if not line.strip() or stamp is None:
            continue
        parts = line.split("\t")
        status = parts[0]
        if status.startswith("R") and len(parts) >= 3:
            old, new = os.path.dirname(parts[1]), os.path.dirname(parts[2])
            if old in dates:
                dates.setdefault(new, dates[old])
            continue
        if status.startswith("A") and len(parts) >= 2:
            folder = os.path.dirname(parts[1])
            if folder and folder not in dates:
                dates[folder] = stamp
    return dates


def link(path: str, label: str) -> str:
    return f"[{label}]({urllib.parse.quote(path)})"


def codeforces_cells(name: str) -> list[str]:
    if name not in CODEFORCES:
        return ["-", "-"]
    problem, rating = CODEFORCES[name]
    contest, letter = re.fullmatch(r"(\d+)(\w+)", problem).groups()
    return [f"[{problem}](https://codeforces.com/problemset/problem/{contest}/{letter})", str(rating)]


def platform_index(platform: str, problems: list[Problem]) -> str:
    rows = [p for p in problems if p.platform == platform]
    table = [
        ["#", "Problem", "Solution", "Language", "Added"],
        ["--:", ":--------", ":---------", ":---------", ":------"],
    ]
    for i, p in enumerate(rows, 1):
        sources = ", ".join(
            link(f"problems/{p.name}/{s}", f"`{s}`") for s in p.sources
        )
        added = p.added.isoformat() if p.added else "-"
        table.append([str(i), link(f"problems/{p.name}", p.name), sources,
                      ", ".join(p.languages), added])
    if platform == "CodeForces":
        extra = [["Id", "Rating"], [":---", "-------:"]] + [codeforces_cells(p.name) for p in rows]
        for row, cells in zip(table, extra):
            row[2:2] = cells
    lines = [
        f"# {platform}",
        "",
        f"{len(rows)} solved. Each folder holds the solution and a screenshot of the",
        "problem statement, so the repository reads on its own without visiting the site.",
        "",
    ]
    lines += ["| " + " | ".join(row) + " |" for row in table]
    lines.append("")
    return "\n".join(lines)


def stats_block(problems: list[Problem]) -> str:
    by_platform = collections.Counter(p.platform for p in problems)
    by_language: collections.Counter[str] = collections.Counter()
    for p in problems:
        for lang in p.languages:
            by_language[lang] += 1

    lines = [
        "| Platform | Solved | Index |",
        "|:---------|-------:|:------|",
    ]
    for platform in PLATFORMS:
        count = by_platform.get(platform, 0)
        lines.append(f"| {platform} | {count} | [browse]({platform}/README.md) |")
    lines += [f"| **Total** | **{len(problems)}** | |", ""]

    lines.append("Languages: " + ", ".join(
        f"{lang} ({count})" for lang, count in by_language.most_common()
    ))
    return "\n".join(lines)


def splice(text: str, marker: str, body: str) -> str:
    begin, end = BEGIN.format(marker), END.format(marker)
    if begin not in text or end not in text:
        raise SystemExit(f"README is missing the {marker} markers")
    head = text.split(begin)[0]
    tail = text.split(end)[1]
    return f"{head}{begin}\n{body}\n{end}{tail}"


def write(path: str, content: str, check: bool) -> bool:
    full = os.path.join(REPO, path)
    current = None
    if os.path.exists(full):
        with open(full, encoding="utf-8") as fh:
            current = fh.read()
    if current == content:
        return False
    if check:
        print(f"out of date: {path}")
        return True
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    print(f"wrote {path}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="exit non-zero if generated files need regenerating")
    args = parser.parse_args()

    problems = collect()
    dates = added_dates()
    for p in problems:
        p.added = dates.get(p.path)

    stale = False
    for platform in PLATFORMS:
        stale |= write(f"{platform}/README.md", platform_index(platform, problems), args.check)

    readme = os.path.join(REPO, "README.md")
    with open(readme, encoding="utf-8") as fh:
        text = fh.read()
    stale |= write("README.md", splice(text, "STATS", stats_block(problems)), args.check)

    if stale and args.check:
        print("\nRun: python tools/build_index.py")
        return 1
    if not stale:
        print(f"up to date ({len(problems)} problems)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
