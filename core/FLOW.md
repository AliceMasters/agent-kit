# Flow

```
Issue ─▶ Ready ─▶ Brief ─▶ Branch ─▶ PR ─▶ CI green ─▶ Review ─▶ Owner merges ─▶ Release
```

## Definition of Ready (before a brief goes out)
- One outcome, stated as **Done when** with something a command or a person can check.
- **Scope**: the folders or files the worker may touch.
- Fits in one PR. If not, split it into issues first.

## Definition of Done
- CI green on the PR, including the adapter's gate.
- `CODEMAP.md` and `STATE.md` updated if the change made them wrong.
- PR description has Before / After and how it was checked.
- Anything only a human or the local executor can confirm is listed as a `Playtest:` item.

## WIP limits
- At most **3** open worker PRs per repo. Finish or close before starting more.
- One worker per file area at a time. The brief's Scope is the lock; when several agents run
  at once, their lanes (`core/LANES.md`) are the standing lock.

## Board
Use GitHub Issues with labels: `type:feature|fix|chore|qa`, `area:<name>`, `status:ready|in-progress|review|blocked`.
The coordinator moves the labels; workers only set `status:review` or `status:blocked`.

## Releases
Release notes follow the owner's patch-notes style: `## Patch X.Y: *"Name"*`, a date,
then New / Fixed / Polish with commit links.
