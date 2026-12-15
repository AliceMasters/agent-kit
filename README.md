# agent-kit

**One playbook for every agent on the team** — Claude Duet threads, Claude Code and Codex —
so work flows like an enterprise pipeline without burning tokens re-learning the repo.

**Why it exists:** each new agent session starts cold. Without a shared map, rules and
handoff format, every session re-explores the codebase, re-asks settled questions and
reports in a different shape. This kit makes the first 2 minutes of every session cheap
and every handoff predictable.

---

## How it fits together

```
Duet channel (coordinator)  ──brief──▶  Duet thread (cloud worker)  ──PR──▶  GitHub main
        ▲                                     │                               │
        └──────────── report ◀────────────────┘                               ▼
Local executor (Codex / Claude Code on the PC) ── playtest, visuals, export ◀── CI gates
```

| Piece | Lives in | Read by |
|-------|----------|---------|
| `core/RULES.md` | this public repo | every agent, every session |
| `core/ROLES.md`, `core/FLOW.md` | this public repo | coordinators, on planning |
| `core/LANES.md` | this public repo | every agent, when several work on one repo at once |
| `templates/BRIEF.md`, `templates/REPORT.md` | this public repo | whoever starts or ends a task |
| `templates/HANDOFF.md` | this public repo | the owner, pasting work into another lane's agent |
| `AGENTS.md`, `CODEMAP.md`, `STATE.md`, `LANES.md` | **each product repo** (private or public) | every agent working there |
| `adapters/*.md` | this public repo | agents on that engine or stack |
| `duet/channel-instructions.md` | pasted into a Duet channel's instructions | the Duet coordinator |

## Why a public repo

Any Duet thread, Codex cloud task or Claude Code session can read a public repo with no
credentials, so the rules are always reachable. The product repos stay private; each one
carries only a thin `AGENTS.md` that points here, plus its own `CODEMAP.md` and `STATE.md`.
**Nothing from a private repo goes in this one.**

## Adopt it in a repo (3 steps)

```bash
# 1. From the product repo's root
curl -fsSL https://raw.githubusercontent.com/AliceMasters/agent-kit/main/scripts/install.sh | bash
#    (or run scripts/install.sh <path-to-repo> from a local clone; it never overwrites)

# 2. Fill in CODEMAP.md and STATE.md (an agent can draft both in one pass)

# 3. Add the CODEMAP gate to CI (see .github/workflows/codemap.yml)
```

## Token budget, in one table

| Habit | Saves |
|-------|-------|
| Read `CODEMAP.md` + `STATE.md` before anything else | the whole "explore the repo" phase |
| `rg` first, then read line ranges, never whole large files | most file-read tokens |
| Tail logs (`| tail -50`), never paste full CI output | log tokens |
| One task = one branch = one PR, small diffs | review tokens, rework |
| Reports start with a status word and fit a phone screen | coordinator relay tokens |
| Facts that outlive the task go in `STATE.md`, not chat | re-asking next session |

## License

MIT
