# CODEMAP
<!-- The one map every agent reads first. Keep it under 150 lines. Every top-level
     entry in the repo must appear below (CI checks this). Mark skip-folders "SKIP". -->

**What this is:** <one sentence>
**Entry point:** `<file>` · **Engine/stack:** <e.g. Godot 4.x, GDScript>

## Top level
| Path | What it holds | Read when |
|------|---------------|-----------|
| `<dir>/` | <purpose> | <task types> |
| `<export-dir>/` | built output — SKIP | never |

## Core systems
| System | Files | Owns | Talks to |
|--------|-------|------|----------|
| <name> | `<path>` | <state/behaviour> | <other systems> |

## Fragile spots
- <thing that breaks easily, and why>

## Commands
- Fast check: `<cmd>` · Gate: `<cmd>` · Build: `<cmd>`
