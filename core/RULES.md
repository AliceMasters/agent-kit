# Agent rules (read every session, ~2 minutes)

These hold for every agent: Duet threads, Claude Code, Codex. A product repo's
`AGENTS.md` may add rules; it never loosens these.

## 1. Start cheap
1. Read the repo's `STATE.md`, then `CODEMAP.md`. Do not explore before you have.
2. Read your brief's **Done when** and **Scope**. Work only inside Scope.
3. If the map is wrong or stale, fix it in the same PR. A stale map costs every later session.

## 2. Read narrowly
- Search before reading: `rg -n "symbol" path/` then read the hit's line range.
- Never read generated, vendored, binary or export folders (the map marks them).
- Long command output: `| tail -50` or `| grep -E "FAIL|ERROR"`. Never paste a full log.
- Don't re-read a file you already read this session unless it changed.

## 3. Change safely
- One task, one branch, one PR into `main`. Branch from the newest `main`. In a repo with lanes,
  name it `<lane>/<short-name>` and start the PR with `Lane: <lane>`; otherwise `<type>/<short-name>`.
- Stay in your lane (`LANES.md`). Touch another lane's file only with a `Cross-lane:` line in the PR.
- Update your branch from `main` before merge. A branch that is behind `main` never merges.
- Never push to `main`. Never force-push a branch you didn't create.
- Never skip, disable or loosen a test to get green. Fix the code or report Blocked.
- Run the targeted tests for what you touched, then the gate the adapter names, before you call it done.
- Keep diffs small. Over ~400 changed lines (excluding assets), split the task.

## 4. Say what's true
- Mark claims **[H]** high, **[M]** medium or **[L]** low confidence.
- "Done" means a command or CI showed it. "Built" is not "played". Say which you did.
- Never claim a visual, audio or feel result you didn't observe. Hand it to the local executor.

## 5. Hand off
- End with a report in `templates/REPORT.md` shape. First word: Done, Ready, Blocked or Waiting.
- Put anything the next session needs into `STATE.md` (short, dated), not into the report alone.

## 6. Hard stops (ask the human first)
- Making anything public, deleting branches/tags/releases, rewriting history, changing CI secrets,
  publishing a release, spending money, or anything outside the brief's Scope.
