# Lanes

Several agents change this repo at once. Each owns a lane; the map is `.github/lanes`
(last match wins). Rules and the why: agent-kit `core/LANES.md`.

| Lane | Agent | Owns |
|------|-------|------|
| **<agent>** | <tool> | <folders and files> |
| **shared** | any, one PR at a time | <hotspots: huge files, project settings, `.github/`, agent files> |
| **owner** | the owner says so | <release and production switches> |
| **open** | anyone | `STATE.md`, `CODEMAP.md`, `docs/` |

## Merge rules
1. Fetch, then branch from the newest `main` as `<lane>/<topic>`. One change per PR.
2. Start the PR description with `Lane: <lane>`.
3. Another lane's file or a shared hotspot: small edit plus `Cross-lane: <who agreed and why>`.
4. Update from `main` before merge, re-run tests, merge when CI, `lanes` and `lanes/fresh` are green.
5. Never force-push `main` or rewrite another agent's branch.

Local agents on one machine each use their own `git worktree` of this repo.
