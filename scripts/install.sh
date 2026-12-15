#!/usr/bin/env bash
# Copy agent-kit's repo templates into a target repo. Never overwrites an existing file.
# Usage: install.sh [target-repo-dir]   (default: current directory)
set -euo pipefail
TARGET="${1:-.}"
KIT_RAW="https://raw.githubusercontent.com/AliceMasters/agent-kit/main/templates/repo"
FILES=(AGENTS.md CLAUDE.md CODEMAP.md STATE.md .github/pull_request_template.md .github/ISSUE_TEMPLATE/task.yml)
SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd)/../templates/repo"

for f in "${FILES[@]}"; do
  dest="$TARGET/$f"
  if [[ -e "$dest" ]]; then echo "skip   $f (exists)"; continue; fi
  mkdir -p "$(dirname "$dest")"
  if [[ -f "$SRC_DIR/$f" ]]; then cp "$SRC_DIR/$f" "$dest"
  else curl -fsSL "$KIT_RAW/$f" -o "$dest"; fi
  echo "added  $f"
done
echo "Next: fill in CODEMAP.md and STATE.md, then add the codemap check to CI."
