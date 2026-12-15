# Hand-off: <one-line goal>

The lead agent writes this for a part of the job in another lane. The owner pastes it, whole,
into that agent. Fill every line; write "none" where nothing applies.

```
HAND-OFF → <agent>        (from <lead agent>, via <owner>)

FOR: <issue or PR link> · <the goal in one line>

GET THE FILES
- Repo: <owner/repo>. Start from: <origin/main | a branch, if you need code that isn't merged yet>
- On a shared machine, work in your own worktree:
    git fetch origin
    git worktree add ../<repo>-<lane> -b <lane>/<topic> <origin/main | origin/branch>
- Read: <paths to read first>
- Change only: <paths in your lane>
- Upload from <owner>: <none | what file, which format and size, where it will be, where it goes in the repo>

DO
1. <step>
2. <step>
DONE WHEN: <a test, a command, or something the owner can check>

AFTER
- Commit on <lane>/<topic>, push it, open a PR into main.
- PR title: <title>
- PR description starts with: Lane: <lane>   (add Cross-lane: <why> only if you touched another lane)
- Link: <issue or PR link>
- Tell <owner>: "<lane> part of <topic> is up: PR #<n>"   → next: <who does what>
- Don't merge. <owner> merges when CI is green.
```
