#!/usr/bin/env python3
"""Fail if CODEMAP.md is missing, too long, or doesn't mention every top-level entry.

Usage: check_codemap.py [repo_dir] [--max-lines N] [--ignore name,name]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

DEFAULT_IGNORE = {".git", ".github", ".gitignore", ".gitattributes", ".editorconfig",
                  "CODEMAP.md", "STATE.md", "AGENTS.md", "CLAUDE.md", "README.md",
                  "LICENSE", "CHANGELOG.md"}


def check(repo: Path, max_lines: int, ignore: set[str]) -> list[str]:
    codemap = repo / "CODEMAP.md"
    if not codemap.is_file():
        return ["CODEMAP.md is missing"]
    text = codemap.read_text(encoding="utf-8")
    errors = []
    lines = text.count("\n") + 1
    if lines > max_lines:
        errors.append(f"CODEMAP.md has {lines} lines (max {max_lines}); trim it")
    for entry in sorted(repo.iterdir()):
        if entry.name in ignore:
            continue
        token = entry.name + ("/" if entry.is_dir() else "")
        if f"`{token}`" not in text and f"`{entry.name}`" not in text:
            errors.append(f"top-level entry not in CODEMAP.md: {token}")
    return errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", nargs="?", default=".")
    ap.add_argument("--max-lines", type=int, default=150)
    ap.add_argument("--ignore", default="")
    args = ap.parse_args(argv)
    ignore = DEFAULT_IGNORE | {s for s in args.ignore.split(",") if s}
    errors = check(Path(args.repo), args.max_lines, ignore)
    for e in errors:
        print(f"CODEMAP: {e}")
    if not errors:
        print("CODEMAP: ok")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
