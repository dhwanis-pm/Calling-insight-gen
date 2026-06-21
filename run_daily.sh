#!/bin/zsh
# Wrapper invoked by launchd. Loads your normal shell environment so `claude`
# resolves correctly (launchd doesn't load your .zshrc by default), then runs
# the daily call insights task with a tightly scoped permission set.

source ~/.zprofile 2>/dev/null
source ~/.zshrc 2>/dev/null

PROJECT_DIR="$HOME/CallInsights"
cd "$PROJECT_DIR" || exit 1

claude -p "Follow the daily call insights workflow described in CLAUDE.md" \
  --allowedTools "Read,Write,Bash(venv/bin/python3 *)" \
  --output-format json \
  >> "$PROJECT_DIR/daily_run.log" 2>&1
