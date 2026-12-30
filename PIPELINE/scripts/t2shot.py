"""t2shot.py - map user review timestamps (e.g. '1:23 4:05-4:12') to shot numbers, frames, and words.

Reads the active video's 4_anim/shots_timing.json and 2_audio/narration_words.json.
Expected shots_timing.json format: [{"shot": 1, "start": 0.0, "end": 3.5}, ...]

Usage:
    py PIPELINE\\scripts\\t2shot.py 1:23 4:05-4:12
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP


def parse_sec(token: str) -> float:
    parts = token.strip().split(":")
    if len(parts) == 2:
        return int(parts[0]) * 60 + float(parts[1])
    if len(parts) == 3:
        return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
    return float(parts[0])


def main() -> int:
    ap = argparse.ArgumentParser(description="Convert review timestamps to shot numbers and words.")
    ap.add_argument("times", nargs="+", help="Timestamps or ranges, e.g. 0:45 1:20-1:28")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--shots", type=Path, default=None)
    ap.add_argument("--words", type=Path, default=None)
    args = ap.parse_args()

    vp = SP.video_paths() if not (args.shots and args.words) else {}
    shots_p = args.shots or vp["shots_timing"]
    words_p = args.words or vp["words"]

    shots = json.loads(shots_p.read_text(encoding="utf-8")) if shots_p.exists() else []
    words = json.loads(words_p.read_text(encoding="utf-8")) if words_p.exists() else []

    for tok in args.times:
        if "-" in tok:
            a, b = tok.split("-", 1)
            t0, t1 = parse_sec(a), parse_sec(b)
        else:
            t0 = t1 = parse_sec(tok)
        hits = [s for s in shots if float(s["end"]) >= t0 and float(s["start"]) <= t1]
        spoken = " ".join(w["word"] for w in words if float(w["end"]) >= t0 - 0.1 and float(w["start"]) <= t1 + 0.1)
        f0, f1 = round(t0 * args.fps) + 1, round(t1 * args.fps) + 1
        shot_ids = ", ".join(str(s["shot"]) for s in hits) if hits else "(no shots_timing.json match)"
        print(f"{tok:<12} -> frames {f0}-{f1} | shots: {shot_ids} | words: {spoken[:110]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
