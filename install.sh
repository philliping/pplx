#!/bin/sh
# Install the pplx skills into any Agent Skills-compatible harness.
#
#   ./install.sh [target-skills-dir]
#
# Default target is ~/.agents/skills (the cross-tool standard location).
# Each skill is installed as pplx-<name>/ (self-contained: SKILL.md + pplx.py),
# with the frontmatter name rewritten to match the folder, per the spec.
#
# Common targets:
#   ~/.agents/skills            Codex CLI, Copilot, Amp, Junie, Roo Code, ...
#   ~/.codex/skills             OpenAI Codex CLI
#   ~/.gemini/skills            Gemini CLI
#   ~/.cursor/skills            Cursor
#   ~/.config/opencode/skills   OpenCode
#   ~/.config/goose/skills      Goose
#   ~/.qwen/skills              Qwen Code
#
# Claude Code users: don't run this — clone the repo into ~/.claude/skills/pplx
# instead and it auto-loads as a plugin (skills become /pplx:ask etc.).

set -e
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
TARGET="${1:-$HOME/.agents/skills}"

mkdir -p "$TARGET"
for name in search ask reason research; do
    dest="$TARGET/pplx-$name"
    mkdir -p "$dest"
    sed "s/^name: $name\$/name: pplx-$name/" "$REPO_DIR/skills/$name/SKILL.md" > "$dest/SKILL.md"
    cp "$REPO_DIR/skills/$name/pplx.py" "$dest/pplx.py"
    echo "installed $dest"
done

echo
echo "Done. Make sure PERPLEXITY_API_KEY is exported in your shell profile."
