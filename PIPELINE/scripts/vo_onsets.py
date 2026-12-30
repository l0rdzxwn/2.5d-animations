"""vo_onsets.py - snap Whisper phrase-start timings that lag behind the real audio onset.

Lesson M01 (from boon-shorts B474): Whisper often starts words after pauses or sound cues late.
Usage:
    py PIPELINE\\scripts\\vo_onsets.py <voice.mp3> <narration_words.json>
    py PIPELINE\\scripts\\vo_onsets.py <voice.mp3> <narration_words.json> --fix
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP


def main() -> int:
    ap = argparse.ArgumentParser(description="Check/fix Whisper word starts against audio energy onsets.")
    ap.add_argument("audio", type=Path)
    ap.add_argument("words_json", type=Path)
    ap.add_argument("--fix", action="store_true", help="Write corrected starts (backs up *_whisper.json)")
    ap.add_argument("--min-off", type=float, default=0.12, help="Flag threshold in seconds (default: 0.12)")
    args = ap.parse_args()

    raw = json.loads(args.words_json.read_text(encoding="utf-8"))
    words = raw if isinstance(raw, list) else raw["words"]
    if not words:
        print("0 words in JSON.")
        return 0

    pcm = subprocess.run(
        [SP.FFMPEG, "-v", "error", "-i", str(args.audio), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
        capture_output=True,
        check=True,
    ).stdout
    sig = np.frombuffer(pcm, np.int16).astype(float)
    rms = np.sqrt(np.convolve(sig ** 2, np.ones(240) / 240, "same"))[::160]
    db = 20 * np.log10(rms + 1.0)
    active = db > (np.percentile(db, 95) - 27.0)

    segs = []
    for i, flag in enumerate(active):
        if flag and (not segs or i - segs[-1][1] > 9):
            segs.append([i, i])
        elif flag:
            segs[-1][1] = i
    phrases = [(s / 100.0, e / 100.0) for s, e in segs if (e - s) >= 5]

    fixed = 0
    for s, _ in phrases:
        k = min(range(len(words)), key=lambda idx: abs(float(words[idx]["start"]) - s))
        w = words[k]
        ws = float(w["start"])
        off = ws - s
        prev_end = float(words[k - 1]["end"]) if k else 0.0
        early_ok = (off < 0) and (active[int(ws * 100):int(ws * 100) + 12].mean() > 0.5)
        if args.min_off <= abs(off) <= 0.80 and s >= prev_end - 0.05 and not early_ok:
            fixed += 1
            print(f"{w['word']:<16} whisper {ws:7.2f}  heard {s:7.2f}  off {off:+.2f} s")
            if args.fix:
                w["start"] = round(s, 3)

    print(f"{len(phrases)} phrases checked, {fixed} off by >= {args.min_off:.2f} s")
    if args.fix and fixed:
        bak = args.words_json.with_name(args.words_json.stem + "_whisper.json")
        if not bak.exists():
            shutil.copy2(args.words_json, bak)
        args.words_json.write_text(json.dumps(raw, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Updated {args.words_json.name} (backup: {bak.name})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
