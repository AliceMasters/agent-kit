#!/usr/bin/env python3
"""Lane check for pull requests. Standard library only.

Reads a lane map (.github/lanes), the files a PR changes, its description and
branch name, and reports:
  * which lane the PR belongs to: a "Lane: <name>" line, else a branch prefix
    (codex/ claude/ antigravity/), else the one agent lane its files belong to
  * files that belong to another lane or a shared hotspot; these need a
    "Cross-lane: <why>" line in the description
  * files that other open PRs also change (warning only)

Exit 0 when the PR may merge as far as lanes go, 1 when it may not, 2 on bad input.

Usage:
  lanes_check.py --lanes .github/lanes --files files.txt --body body.txt \
      --branch my/branch [--others others.json] [--summary out.md]

others.json maps an open PR number to the list of files it changes.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from pathlib import Path

SPECIAL_LANES = ("shared", "open", "alice", "owner")  # every other lane in the map is an agent lane
FREE_LANES = ("open",)
ALIASES = {"ag": "antigravity"}


def agent_lanes(rules) -> list[str]:
    seen = []
    for _, name in rules:
        if name not in SPECIAL_LANES and name not in seen:
            seen.append(name)
    return seen


def parse_lanes(text: str) -> list[tuple[str, str]]:
    rules = []
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 2:
            raise ValueError(f"lane map line needs '<pattern> <lane>': {raw!r}")
        rules.append((parts[0], parts[1].lower()))
    return rules


def matches(pattern: str, path: str) -> bool:
    if pattern == "*":
        return True
    if pattern.startswith("/") or "/" in pattern.rstrip("/"):
        p = pattern.lstrip("/")
        if p.endswith("/"):
            return path.startswith(p)
        return fnmatch.fnmatchcase(path, p) or path.startswith(p + "/")
    return fnmatch.fnmatchcase(path.rsplit("/", 1)[-1], pattern)


def lane_of(path: str, rules: list[tuple[str, str]]) -> str:
    lane = "unmapped"
    for pattern, name in rules:
        if matches(pattern, path):
            lane = name
    return lane


def field(body: str, name: str) -> str:
    """Value of a 'Name: value' line in the PR description ('' when absent or a placeholder)."""
    m = re.search(rf"^[\s>*_-]*{name}\s*:\s*(.*)$", body or "", re.IGNORECASE | re.MULTILINE)
    if not m:
        return ""
    value = m.group(1).strip().strip("*_`").strip()
    if not value or value.lower() in {"none", "n/a", "-", "<why>", "<lane>"} or value.startswith("<"):
        return ""
    return value


def pr_lane(body: str, branch: str, lanes) -> str:
    declared = field(body, "Lane").lower().split()
    if declared:
        return declared[0].strip(".,")
    prefix = branch.split("/", 1)[0].lower() if "/" in branch else ""
    prefix = ALIASES.get(prefix, prefix)
    return prefix if prefix in lanes else ""


def check(rules, files, body, branch, others=None):
    """Return (ok, lines) where lines is a markdown report."""
    others = others or {}
    lines: list[str] = []
    ok = True
    agents = agent_lanes(rules)
    names = ", ".join(f"`Lane: {a}`" for a in agents)
    lane = pr_lane(body, branch, agents)
    how = "declared" if field(body, "Lane") else "from the branch name"
    if not lane:
        owners = {lane_of(f, rules) for f in files} & set(agents)
        if len(owners) == 1:
            lane, how = owners.pop(), "inferred from its files"
    if lane and lane not in agents:
        ok = False
        lines.append(f"- ❌ **Unknown lane '{lane}'.** Use one of {names}.")
        return ok, lines
    if lane:
        lines.append(f"- Lane: **{lane}** ({how})")
    elif any(lane_of(f, rules) not in FREE_LANES for f in files) and not field(body, "Cross-lane"):
        ok = False
        lines.append(f"- ❌ **No lane.** Add one of {names} to the PR description.")
        return ok, lines

    cross = []
    for f in files:
        owner = lane_of(f, rules)
        if owner in FREE_LANES or owner == lane:
            continue
        cross.append((f, owner))
    note = field(body, "Cross-lane")
    if cross:
        listed = "\n".join(f"  - `{f}` ({o})" for f, o in cross[:40])
        more = f"\n  - … and {len(cross) - 40} more" if len(cross) > 40 else ""
        if note:
            lines.append(f"- ✅ Touches {len(cross)} file(s) outside its lane, explained: {note}\n{listed}{more}")
        else:
            ok = False
            lines.append(
                f"- ❌ **Touches {len(cross)} file(s) outside its lane without a note.** "
                f"Add `Cross-lane: <who agreed and why>` to the PR description, or move these changes to the owning lane.\n{listed}{more}"
            )
    else:
        lines.append("- ✅ Stays inside its lane.")

    mine = set(files)
    overlaps = []
    for number, their_files in sorted(others.items(), key=lambda kv: int(kv[0])):
        both = sorted(mine & set(their_files))
        if both:
            overlaps.append((number, both))
    for number, both in overlaps:
        hot = [f for f in both if lane_of(f, rules) == "shared"]
        tag = " (shared hotspot: merge one, then update the other from main)" if hot else ""
        lines.append(f"- ⚠️ PR #{number} also changes {len(both)} of these file(s){tag}: " + ", ".join(f"`{f}`" for f in both[:10]))
    return ok, lines


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lanes", required=True)
    ap.add_argument("--files", required=True)
    ap.add_argument("--body", required=True)
    ap.add_argument("--branch", default="")
    ap.add_argument("--others")
    ap.add_argument("--summary")
    a = ap.parse_args(argv)
    try:
        rules = parse_lanes(Path(a.lanes).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"::error::lane map: {e}")
        return 2
    files = [l.strip() for l in Path(a.files).read_text(encoding="utf-8").splitlines() if l.strip()]
    body = Path(a.body).read_text(encoding="utf-8") if Path(a.body).exists() else ""
    others = json.loads(Path(a.others).read_text(encoding="utf-8")) if a.others else {}
    ok, lines = check(rules, files, body, a.branch, others)
    report = "### Lanes\n" + "\n".join(lines) + "\n\nRules: see `LANES.md`.\n"
    print(report)
    for line in lines:
        if line.startswith("- ⚠️"):
            print("::warning::" + line.split(" ", 2)[2].split("\n")[0].replace("**", ""))
        elif line.startswith("- ❌"):
            print("::error::" + line.split(" ", 2)[2].split("\n")[0].replace("**", ""))
    if a.summary:
        with open(a.summary, "a", encoding="utf-8") as fh:
            fh.write(report)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
