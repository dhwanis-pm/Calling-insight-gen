#!/usr/bin/env python3
"""
Transcribes every video/audio file in recordings/ into transcripts/.
Runs entirely locally via faster-whisper — no API calls, no data leaving the machine.

Usage:
    venv/bin/python3 transcribe.py
"""

from pathlib import Path
from faster_whisper import WhisperModel

BASE_DIR = Path(__file__).parent
RECORDINGS_DIR = BASE_DIR / "recordings"
TRANSCRIPTS_DIR = BASE_DIR / "transcripts"

AUDIO_VIDEO_EXTENSIONS = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".aac", ".webm", ".mkv", ".avi"}

# Model size tradeoff: tiny/base = fastest, least accurate. small = good default balance.
# medium/large-v3 = most accurate, noticeably slower on CPU. Bump up if calls are noisy
# or accuracy matters more than speed.
MODEL_SIZE = "medium"


def main():
    TRANSCRIPTS_DIR.mkdir(exist_ok=True)

    if not RECORDINGS_DIR.exists():
        print(f"No recordings/ folder found at {RECORDINGS_DIR}. Nothing to do.")
        return

    files = sorted(f for f in RECORDINGS_DIR.iterdir() if f.suffix.lower() in AUDIO_VIDEO_EXTENSIONS)

    if not files:
        print("No recordings found in recordings/. Nothing to transcribe.")
        return

    print(f"Loading Whisper model ({MODEL_SIZE})... this can take a moment on first run.")
    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")

    for f in files:
        out_path = TRANSCRIPTS_DIR / f"{f.stem}.txt"
        print(f"Transcribing {f.name}...")
        try:
            segments, info = model.transcribe(str(f), beam_size=5)
            text = " ".join(segment.text.strip() for segment in segments)
            if not text.strip():
                text = "[No speech detected or transcription failed for this file.]"
            out_path.write_text(text, encoding="utf-8")
            print(f"  -> {out_path.name}  ({info.duration:.0f}s audio, language={info.language})")
        except Exception as e:
            print(f"  ERROR transcribing {f.name}: {e}")
            out_path.write_text(f"[Transcription failed: {e}]", encoding="utf-8")
            continue

    print(f"\nDone. {len(files)} file(s) processed -> {TRANSCRIPTS_DIR}")


if __name__ == "__main__":
    main()
