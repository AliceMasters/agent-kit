# Lanes (several agents, one repo, same time)

When more than one agent works on a repo at once, give each a **lane**: the files it owns.
Lanes stop two failure modes:

- **Dropped work:** agent B merges a branch cut before agent A's change landed, and the
  merge quietly undoes or conflicts with A's work.
- **Leapfrogging:** two agents edit the same file in parallel and the second merge wins.

## Setup in a product repo
1. `scripts/install.sh` adds `LANES.md`, `.github/lanes`, `.github/workflows/lanes.yml`,
   `tools/lanes_check.py` and `.github/branch-protection.json`.
2. Edit `.github/lanes`: one `<pattern> <lane>` per line, last match wins (like CODEOWNERS).
   Agent lanes are any names you use; `shared`, `open` and `owner` are special.
3. Fill in the lane table in `LANES.md` and point `AGENTS.md` / `CLAUDE.md` at it.
   Codex and Antigravity read `AGENTS.md`; Claude Code reads `CLAUDE.md`.

## Lane types
| Lane | Meaning |
|------|---------|
| an agent's name | only that agent changes these files without a note |
| `shared` | hotspots (huge files, project settings, CI, agent files): anyone, one open PR at a time, with a note |
| `owner` | release and production switches: only with the human owner's say-so in the PR |
| `open` | coordination docs (state, map, decisions): anyone, no note |

## How work flows
The owner gives every order to one agent (the lead, usually the Duet coordinator or Claude).
The lead does its own lane's part. For a part in another lane it doesn't do the work or message
the other agent: it gives the owner a **hand-off block** (`templates/HANDOFF.md`) to paste into
that agent. A block always says what it's for (issue or PR), where to get the working files
(start branch, paths, any upload and its format), what to do and how to tell it's done, and what
to do after (branch, PR title, `Lane:` line, the one line to tell the owner, who's next).

Plan the parts so each lane's PR can merge alone (a feature works with placeholders until the
art lands), so merge order doesn't matter. The finishing agent's one-line "done" goes back to
the lead through the owner, and the lead says what's next.

## Merge rules
1. Fetch, then branch from the newest `main`. Name the branch `<lane>/<topic>`.
2. One change per PR. Start the description with `Lane: <lane>`.
3. Another lane's file or a shared hotspot: small edit plus `Cross-lane: <who agreed and why>`,
   or ask the owning agent to make it.
4. Before merge, update the branch from `main` and re-run tests.
5. Merge only when CI, `lanes` and `lanes/fresh` are green. Squash. The owner approves.
6. Never force-push `main` or rewrite another agent's branch.

## Local agents on one machine
Two agents in one working folder will switch branches under each other. Give each its own
worktree of the same repo (one history, no second clone):

```
git worktree add ../<repo>-codex -b codex/<topic> origin/main
```

## What CI enforces (`lanes.yml`)
- **lanes/fresh** (commit status): the PR has every commit on `main`. Each push to `main`
  turns open PRs that fall behind red until they're updated.
- **lanes** (job): the PR has a lane (declared, from the branch prefix, or inferred when all its
  files sit in one agent lane) and every file outside it is covered by a `Cross-lane:` line.
  It warns when another open PR changes the same files.

## Branch protection
`.github/branch-protection.json` requires `lanes` and an up-to-date branch on `main`; add your CI job names to `contexts`.
GitHub enforces it on public repos, and on private repos only with a paid plan. Apply with
`gh api -X PUT repos/<owner>/<repo>/branches/main/protection --input .github/branch-protection.json`.
Without it, the red checks are the guard and the owner merges by hand.
