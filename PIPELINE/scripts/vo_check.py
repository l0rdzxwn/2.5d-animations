"""vo_check.py - voice-over gate before production begins.

Usage:
    py PIPELINE\\scripts\\vo_check.py --mode story
    py PIPELINE\\scripts\\vo_check.py "ep01_vo.wav" --mode explainer
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP

AUDIO_EXT = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg", ".opus", ".wma"}


def probe(path: Path) -> tuple[dict | None, str]:
    try:
        r = subprocess.run(
            [SP.FFPROBE, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if r.returncode != 0:
            return None, (r.stderr.strip().splitlines() or ["ffprobe error"])[-1]
        return json.loads(r.stdout), ""
    except Exception as exc:
        return None, str(exc)


def in_use_by(filename: str) -> list[str]:
    used = []
    for v in sorted(SP.VIDEOS.glob("[0-9][0-9][0-9]_*")):
        spec = v / "PROJECT_SPEC.md"
        if spec.exists() and filename.lower() in spec.read_text(encoding="utf-8", errors="ignore").lower():
            used.append(v.name)
    return used


def inspect_file(path: Path, min_s: int, max_s: int) -> tuple[str, bool]:
    size = path.stat().st_size
    if size == 0:
        return f"{path.name}: EMPTY (0 bytes)", False
    data, err = probe(path)
    if data is None:
        return f"{path.name}: UNREADABLE ({err[:120]})", False
    streams = [s for s in data.get("streams", []) if s.get("codec_type") == "audio"]
    if not streams:
        return f"{path.name}: NO AUDIO stream", False

    s = streams[0]
    dur = float(data.get("format", {}).get("duration") or s.get("duration") or 0.0)
    flags = []
    if not (min_s <= dur <= max_s):
        flags.append(f"OFF-LENGTH (mode wants {min_s}–{max_s} s)")
    users = in_use_by(path.name)
    if users:
        flags.append("IN USE BY " + ", ".join(users))

    info = (
        f"{path.name}: {s.get('codec_name')} {data['format'].get('format_name')}, "
        f"{int(dur//60)}:{dur%60:05.2f} ({dur:.1f} s), {s.get('sample_rate')} Hz, "
        f"{s.get('channels')} ch, {size/1e6:.2f} MB"
    )
    if flags:
        info += "  [" + "; ".join(flags) + "]"
    return info, not users


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate waiting VO files in MAIN/PRODUCTION/VO.")
    ap.add_argument("files", nargs="*", help="Specific file name(s) inside MAIN/PRODUCTION/VO")
    ap.add_argument("--mode", choices=list(SP.PRESETS.keys()), default="story")
    args = ap.parse_args()

    preset = SP.PRESETS[args.mode]
    if not SP.VO_IN.exists():
        print(f"GATE: WAIT (missing VO folder: {SP.VO_IN})")
        return 1

    if args.files:
        targets = [SP.VO_IN / f for f in args.files]
        missing = [p.name for p in targets if not p.exists()]
        if missing:
            print(f"GATE: WAIT (not found in {SP.VO_IN}: {', '.join(missing)})")
            return 1
    else:
        targets = sorted(
            [p for p in SP.VO_IN.iterdir() if p.is_file() and p.suffix.lower() in AUDIO_EXT],
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )

    if not targets:
        print(f"GATE: WAIT (no audio file in {SP.VO_IN}; USED VO is ignored)")
        return 1

    usable = []
    for p in targets:
        line, ok = inspect_file(p, preset["min_s"], preset["max_s"])
        print(line)
        if ok:
            usable.append(p.name)

    if len(usable) == 1:
        print(f"GATE: PASS {usable[0]}")
        return 0
    if len(usable) > 1:
        print(f"GATE: CHOOSE ({', '.join(usable)})")
        return 2
    print("GATE: WAIT (no usable new VO file)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
