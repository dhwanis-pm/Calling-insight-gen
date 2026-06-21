#!/bin/zsh
# One-time setup for the Call Insights project.
# Run this once: chmod +x setup.sh && ./setup.sh

set -e

echo "Setting up Call Insights project..."

# --- Homebrew check ---
if ! command -v brew &> /dev/null; then
  echo "Homebrew not found. Install it first: https://brew.sh"
  exit 1
fi

# --- ffmpeg (faster-whisper needs this to decode audio/video) ---
if ! command -v ffmpeg &> /dev/null; then
  echo "Installing ffmpeg..."
  brew install ffmpeg
else
  echo "ffmpeg already installed."
fi

# --- Folder structure ---
mkdir -p recordings transcripts insights

# --- Python virtual environment ---
if [ ! -d "venv" ]; then
  echo "Creating Python virtual environment..."
  python3 -m venv venv
fi

echo "Installing faster-whisper (this downloads ~100MB+ on first run)..."
venv/bin/pip install --upgrade pip --quiet
venv/bin/pip install faster-whisper --quiet

echo ""
echo "Setup complete."
echo ""
echo "Next steps:"
echo "  1. Drop today's recordings into: $(pwd)/recordings/"
echo "  2. Test transcription manually:   venv/bin/python3 transcribe.py"
echo "  3. Test the full daily task:      claude -p \"Follow the daily call insights workflow described in CLAUDE.md\" --allowedTools \"Read,Write,Bash(venv/bin/python3 *)\""
echo "  4. Once that works, set up the scheduled job (see SCHEDULING.md)"
