# Call Insights Generator

Automatically transcribes daily call recordings and generates a daily insights report — entirely on your own Mac, no cloud transcription service involved.

## What this does

Every day:
1. Drop the day's call recordings (video or audio) into `recordings/`
2. A local Whisper model transcribes them (`transcribe.py`) — nothing leaves your machine
3. Claude Code reads the transcripts and writes a daily insights report (the workflow is defined in `CLAUDE.md`), covering themes, sentiment, recurring objections, and follow-up priorities

## Folder structure

- `recordings/` — today's call recordings (not tracked in git — stays local only)
- `transcripts/` — generated transcripts (not tracked in git)
- `insights/` — daily reports land here (not tracked in git)
- `venv/` — Python environment (not tracked in git)
- `transcribe.py` — local transcription script (faster-whisper)
- `CLAUDE.md` — instructions Claude Code follows for the daily task
- `setup.sh` — one-time setup (installs dependencies)
- `run_daily.sh` / `com.dhwani.callinsights.daily.plist` — scheduling for automatic daily runs via macOS launchd
- `SCHEDULING.md` — setup guide for the automated daily schedule

## Privacy

Call recordings, transcripts, and generated insights never leave this machine and are excluded from version control via `.gitignore`. Only the code and instructions in this repo are tracked — never actual call data.

## Setup

See `SCHEDULING.md` for full setup and scheduling instructions, or to get started manually:

```bash
chmod +x setup.sh run_daily.sh
./setup.sh
```
