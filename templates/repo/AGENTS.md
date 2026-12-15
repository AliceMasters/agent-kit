# AGENTS.md

This repo follows **agent-kit**: https://github.com/AliceMasters/agent-kit
Read, in order: `STATE.md` → `CODEMAP.md` → agent-kit `core/RULES.md` → the adapter below.

- **Adapter:** <e.g. agent-kit adapters/godot.md>
- **Gate (must pass before "done"):** `<one command>`
- **Fast check (run after each change):** `<one command>`
- **Never read:** <generated/export/vendor folders>
- **Lanes:** `LANES.md` (who owns which files; map in `.github/lanes`). Start every PR with `Lane: <your lane>`.

## Repo-specific rules
- <rules that only apply here, one line each>
