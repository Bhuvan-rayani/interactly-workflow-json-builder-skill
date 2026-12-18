#!/usr/bin/env sh
# Installs the skill for Claude Code. Usage: ./install.sh [target-skills-dir]
set -e
DEST="${1:-$HOME/.claude/skills}"
mkdir -p "$DEST"
cp -r "$(dirname "$0")/skills/interactly-workflow-json-builder" "$DEST/"
echo "Installed to $DEST/interactly-workflow-json-builder"
