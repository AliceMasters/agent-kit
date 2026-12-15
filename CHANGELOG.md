# 📜 Patch Notes: agent-kit

## Patch 1.1: *"Stay in Your Lane"*
**Unreleased**

**✨ New**
- Lanes for several agents on one repo at once: `core/LANES.md`, a lane map (`.github/lanes`), and a `lanes` CI workflow that fails a PR that is behind `main` or touches another lane without a `Cross-lane:` note, marks open PRs red when `main` moves past them, and warns when two open PRs change the same file.
- Branch protection payload (`.github/branch-protection.json`), prepared, not applied.
- `install.sh` adds the lane files; worktree recipe for local agents on one machine.
- Hand-off block (`templates/HANDOFF.md`): the owner pastes another lane's part into its agent, with where to get the files and what to do after.

## Patch 1.0: *"One Playbook"*
**Unreleased**

**✨ New**
- Shared agent rules, roles and flow for Claude Duet, Claude Code and Codex.
- Brief and report templates with high / medium / low confidence marks.
- Repo templates: AGENTS.md, CLAUDE.md, CODEMAP.md, STATE.md, PR and task templates.
- Godot 4 adapter.
- `install.sh` (never overwrites) and a CODEMAP gate you can reuse from any repo's CI.
