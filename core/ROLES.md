# Roles

| Role | Who | Does | Never does |
|------|-----|------|-----------|
| **Owner** | the human | sets priorities, approves merges, publishing and releases | — |
| **Coordinator** | Duet channel | turns asks into briefs, starts threads, tracks the board, relays reports | edits code itself |
| **Cloud worker** | Duet thread, Codex cloud, Claude Code cloud | code, tests, reviews, docs, CI fixes on a branch; opens the PR | playtest, judge visuals, merge |
| **Local executor** | Codex or Claude Code on the owner's PC | playtests, screenshots, exports builds, checks feel, audio and visuals | work outside the brief |
| **Reviewer** | a separate cloud worker | reviews a PR against its brief and RULES.md | review its own PR |

## Handoffs
- Coordinator → worker: a **brief** (templates/BRIEF.md), never a chat transcript.
- Worker → coordinator: a **report** (templates/REPORT.md) plus the PR link.
- Lead → another lane's agent: a **hand-off block** (templates/HANDOFF.md) that the owner pastes.
- Cloud → local: a PR comment or issue titled `Playtest: <thing>` with exact steps and what to look for.
- Local → cloud: screenshots or notes as an issue comment, never only in a local chat.

## Single source of truth
GitHub `main` is the truth. A local checkout, a chat or an exe is a copy. If something
isn't pushed, it doesn't exist for the other agents.
