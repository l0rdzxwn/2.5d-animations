"""motion_check.py - detect frozen/static holds, black frames, and harsh flashes.

Matches the 2-5 s beat rhythm of Filipinoy Story (flags static spans > --max-static).
Usage:
    py PIPELINE\\scripts\\motion_check.py preview.mp4
    py PIPELINE\\scripts\\motion_check.py preview.mp4 --max-static 4.5
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np


def main() -> int:
    ap = argparse.ArgumentParser(description="Scan a rendered video for static holds, black frames, and flashes.")
    ap.add_argument("video", type=Path)
    ap.add_argument("--max-static", type=float, default=5.0, help="Warn if visually unchanged > N seconds")
    ap.add_argument("--sample-hz", type=float, default=2.0, help="Frames per second to inspect (default: 2)")
    ap.add_argument("--static-diff", type=float, default=0.8, help="Mean abs pixel diff threshold (0-255)")
    args = ap.parse_args()

    cap = cv2.VideoCapture(str(args.video))
    if not cap.isOpened():
        sys.exit(f"Cannot open video: {args.video}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    step = max(1, round(fps / args.sample_hz))
    prev = None
    prev_mean = None
    static_start = None
    flags = []

    idx = 0
    sampled = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if idx % step == 0:
            small = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (160, 90))
            mean_val = float(small.mean())
            t = idx / fps
            if mean_val < 5.0:
                flags.append(f"BLACK   {t:6.1f} s (mean luma {mean_val:.1f})")
            if prev is not None:
                diff = float(np.mean(np.abs(small.astype(np.float32) - prev.astype(np.float32))))
                if diff < args.static_diff:
                    if static_start is None:
                        static_start = t
                else:
                    if static_start is not None and (t - static_start) >= args.max_static:
                        flags.append(f"STATIC  {static_start:6.1f}–{t:6.1f} s ({t-static_start:.1f} s unchanged)")
                    static_start = None
                if prev_mean is not None and abs(mean_val - prev_mean) > 100.0:
                    flags.append(f"FLASH   {t:6.1f} s (luma jump {prev_mean:.0f}->{mean_val:.0f})")
            prev = small
            prev_mean = mean_val
            sampled += 1
        idx += 1
    cap.release()

    dur = idx / fps
    if static_start is not None and (dur - static_start) >= args.max_static:
        flags.append(f"STATIC  {static_start:6.1f}–{dur:6.1f} s ({dur-static_start:.1f} s unchanged)")

    print(f"motion_check: {args.video.name} | {dur:.1f} s @ {fps:.2f} fps | {sampled} samples | {len(flags)} flags")
    for fl in flags:
        print(" ", fl)
    print("MOTION: PASS" if not flags else "MOTION: CHECK FLAGS")
    return 0 if not flags else 1


if __name__ == "__main__":
    sys.exit(main())
