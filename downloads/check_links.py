#!/usr/bin/env python3
"""Check links, section links, and image paths in the library's reader pages.

Run from the repository root:  python3 downloads/check_links.py

Checks every Markdown link and image outside fenced blocks in the guides,
prompt pages, and skills. Relative links and full links to this repository's
main branch must point to a file that exists; a #section must match a heading
in the target page. Other web links are not fetched. Exits 1 on any problem.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/Productside/Productside-Playbook-Skills/blob/main/"
GUIDES = [
    "README.md",
    "prompts-and-skills.md",
    "HANDOFF.md",
    "AGENTS.md",
    "CLAUDE.md",
    "prompts/README.md",
    "skills/README.md",
    "projects/README.md",
    "downloads/README.md",
    "downloads/MAINTAINING.md",
    "downloads/bundles/README.md",
    "downloads/plugins/README.md",
]
FENCE = re.compile(r"^```.*?^```", re.S | re.M)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def slug(heading: str) -> str:
    """Approximate GitHub's heading anchors."""
    text = heading.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    if path not in cache:
        text = FENCE.sub("", path.read_text(encoding="utf-8"))
        cache[path] = {
            slug(line.lstrip("#"))
            for line in text.splitlines()
            if line.startswith("#")
        }
    return cache[path]


def pages() -> list[Path]:
    found = [ROOT / name for name in GUIDES if (ROOT / name).exists()]
    found += sorted((ROOT / "prompts").glob("*/*.md"))
    found += sorted((ROOT / "skills").glob("*/SKILL.md"))
    return found


def check() -> list[str]:
    problems: list[str] = []
    cache: dict[Path, set[str]] = {}
    for page in pages():
        text = FENCE.sub("", page.read_text(encoding="utf-8"))
        for link in LINK.findall(text):
            if link.startswith(REPO):
                rest = link[len(REPO):]
                target_part, _, anchor = rest.partition("#")
                target = ROOT / target_part
            elif link.startswith(("http://", "https://", "mailto:")):
                continue
            else:
                target_part, _, anchor = link.partition("#")
                target = (page.parent / target_part) if target_part else page
            where = page.relative_to(ROOT)
            if not target.exists():
                problems.append(f"missing  {where}: {link}")
            elif anchor and target.suffix == ".md" and anchor not in anchors(target.resolve(), cache):
                problems.append(f"section  {where}: {link}")
    return problems


def main() -> int:
    problems = check()
    for problem in problems:
        print(problem)
    if problems:
        print(f"FAIL: {len(problems)} link problems.")
        return 1
    print(f"PASS: links, sections, and images resolve in {len(pages())} pages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
