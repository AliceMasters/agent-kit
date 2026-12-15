# Adapter: Godot 4

Commands are typical defaults **[M]**. Each repo's `AGENTS.md` gives the real ones.

| Need | Command |
|------|---------|
| Import assets headless (first run in a fresh clone) | `godot --headless --path <project> --import` (4.2+) or `--editor --quit` on older 4.x |
| Run tests (GUT) | `godot --headless --path <project> -s addons/gut/gut_cmdln.gd -gexit` |
| Run tests (gdUnit4) | `<project>/addons/gdUnit4/runtest.sh --godot_binary godot -a res://test` |
| Smoke-boot the game | `godot --headless --path <project> --quit-after 300` |
| Export Windows build | `godot --headless --path <project> --export-release "<preset name>" <out.exe>` |

## What cloud workers can and can't check
- **Can:** scripts parse, tests pass, scenes load headless, resources resolve, export succeeds.
- **Can't:** how it looks, sounds or feels, frame pacing on real hardware. Write a `Playtest:` item.

## Token rules for Godot repos
- Never read `.import/`, `.godot/`, export folders, `*.import` files or binary assets.
- `.tscn`/`.tres` are text but long: `rg` for the node or resource, read only that block.
- Prefer reading the script attached to a scene over the scene file.

## Fragile by default
- Renamed files break `res://` paths in scenes that aren't open. Grep for the old path after any move.
- Export presets live in `export_presets.cfg`; one preset name change breaks every build script.
- A build can boot headless and still fail with a window: mark it "booted", not "played".
