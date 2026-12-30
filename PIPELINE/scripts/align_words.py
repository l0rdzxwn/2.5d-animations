"""align_words.py - local OpenAI Whisper word-level timestamps (Tagalog default).

Usage:
    py PIPELINE\\scripts\\align_words.py --language tl --model medium
    py PIPELINE\\scripts\\align_words.py --audio ep01.wav --out words.json --language tl --model small
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP


def default_io() -> tuple[Path | None, Path | None]:
    v = SP.active_video()
    if not v:
        return None, None
    audio_dir = v / "2_audio"
    for ext in (".wav", ".mp3", ".m4a", ".aac", ".flac", ".ogg"):
        cand = audio_dir / f"narration{ext}"
        if cand.exists():
            return cand, audio_dir / "narration_words.json"
    return audio_dir / "narration.mp3", audio_dir / "narration_words.json"


def main() -> int:
    def_audio, def_out = default_io()
    ap = argparse.ArgumentParser(description="Generate word-level timestamps with local Whisper.")
    ap.add_argument("--audio", type=Path, default=def_audio, help="Input VO audio path")
    ap.add_argument("--out", type=Path, default=def_out, help="Output narration_words.json path")
    ap.add_argument("--model", default="medium", help="tiny, base, small, medium, large-v3")
    ap.add_argument("--language", default="tl", help="Language code ('tl' for Tagalog, 'en', or 'auto')")
    args = ap.parse_args()

    if args.audio is None or args.out is None:
        sys.exit("Pass --audio and --out, or activate a video via new_video.py.")
    if not args.audio.exists():
        sys.exit(f"Audio not found: {args.audio}")

    import torch
    import whisper

    print(f"Loading Whisper model '{args.model}'...")
    model = whisper.load_model(args.model)

    lang = None if args.language.lower() == "auto" else args.language
    print(f"Transcribing {args.audio.name} (language={lang or 'auto'})...")
    result = model.transcribe(
        str(args.audio),
        language=lang,
        word_timestamps=True,
        fp16=torch.cuda.is_available(),
        verbose=False,
    )

    words = []
    for seg in result.get("segments", []):
        for w in seg.get("words", []):
            text = w.get("word", "").strip()
            if not text:
                continue
            words.append({
                "word": text,
                "start": round(float(w["start"]), 3),
                "end": round(float(w["end"]), 3),
            })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(words, ensure_ascii=False, indent=2), encoding="utf-8")
    dur = words[-1]["end"] if words else 0.0
    print(f"Saved {len(words)} words ({dur:.2f} s) -> {args.out}")
    print("Next: py PIPELINE\\scripts\\vo_onsets.py <audio> <words.json> --fix")
    return 0


if __name__ == "__main__":
    sys.exit(main())
