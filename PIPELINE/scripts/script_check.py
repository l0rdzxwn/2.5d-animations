"""script_check.py - Tagalog/Taglish length + blueprint tag check.

Usage:
    py PIPELINE\\scripts\\script_check.py --mode story
    py PIPELINE\\scripts\\script_check.py path\\to\\script.txt --mode explainer

Format: optional header block first, then one blank line, then the narration body.
Planning tags not read aloud go on their own line in square brackets:
    [MODE: story]
    [HOOK: ...]
    [CLUE: ...]
    [SIGNATURE: ...]
    [MATH: ...]
    [SOURCE: ...]
    [CTA: ...]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP

REQUIRED_TAGS = {
    "story": ["HOOK", "CLUE", "SIGNATURE", "MATH", "SOURCE", "CTA"],
    "explainer": ["HOOK", "SOURCE", "CTA"],
    "short": ["HOOK", "SIGNATURE"],
}

FILLER_PATTERNS = [
    (r"^\s*alam niyo ba\b", "Filler opener 'Alam niyo ba...' -> start directly with action/number."),
    (r"^\s*sa video na ito\b", "Filler opener 'Sa video na ito...' -> cut and open on the hook."),
    (r"^\s*hello mga ka", "Greeting opener -> jump straight into the story."),
    (r"\bwelcome back to\b", "Intro filler -> jump straight into the story."),
]


def read_script(path: Path) -> tuple[str, list[str], str]:
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    try:
        start = next(i for i, ln in enumerate(lines) if not ln.strip()) + 1
    except StopIteration:
        start = 0
    body, tags = [], []
    for ln in lines[start:]:
        s = ln.strip()
        if s.startswith("[") and s.endswith("]"):
            tags.append(s)
        elif s:
            body.append(s)
    detected_mode = ""
    for t in tags:
        m = re.match(r"^\[\s*MODE\s*:\s*(story|explainer|short)\s*\]$", t, re.I)
        if m:
            detected_mode = m.group(1).lower()
            break
    return "\n".join(body), tags, detected_mode


def check_file(path: Path, mode_override: str | None, wps: float) -> list[str]:
    text, tags, detected_mode = read_script(path)
    mode = mode_override or detected_mode or "story"
    preset = SP.PRESETS[mode]
    min_w = round(preset["min_s"] * wps)
    max_w = round(preset["max_s"] * wps)
    aim_w = round(preset["aim_s"] * wps)

    # Count words including peso numbers (e.g., ₱14, ₱1,350)
    words = re.findall(r"[A-Za-z0-9₱'’-]+", text)
    n_words = len(words)
    est_s = n_words / wps
    low = text.lower()
    fixes, warns = [], []

    if n_words < min_w:
        fixes.append(f"TOO SHORT ({n_words} < {min_w} words for '{mode}'): add ~{aim_w - n_words} words")
    elif n_words > max_w:
        fixes.append(f"TOO LONG ({n_words} > {max_w} words for '{mode}'): cut ~{n_words - aim_w} words")

    for tag in REQUIRED_TAGS[mode]:
        if not any(re.match(rf"^\[\s*{tag}\b", t, re.I) for t in tags):
            fixes.append(f"Missing [{tag}: ...] planning tag")

    for pat, msg in FILLER_PATTERNS:
        if re.search(pat, low, re.I | re.M):
            warns.append(msg)

    pesos = re.findall(r"₱\s?[\d,.]+", text)
    if mode in ("story", "explainer") and not pesos:
        warns.append("No peso (₱) figure detected — verify whether this episode has concrete math/value callouts.")

    print(
        f"{path.name} [{mode}]: {n_words} words (~{int(est_s//60)}:{int(est_s%60):02d} @ {wps:.2f} w/s | "
        f"target {min_w}-{max_w}, aim ~{aim_w})"
    )
    print(f"  tags found: {len(tags)} | peso figures: {len(pesos)}")
    for w in warns:
        print(f"  WARN {w}")
    for f in fixes:
        print(f"  FIX  {f}")
    return fixes


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate script length, beats, tags, and filler openers.")
    ap.add_argument("files", nargs="*", help="Script .txt/.md files (default: waiting files in MAIN/PRODUCTION/SCRIPT)")
    ap.add_argument("--mode", choices=list(SP.PRESETS.keys()), default=None)
    ap.add_argument("--wps", type=float, default=SP.TAGALOG_WPS, help=f"Words/sec pace (default: {SP.TAGALOG_WPS})")
    args = ap.parse_args()

    if args.files:
        targets = [Path(f) if Path(f).is_absolute() or Path(f).exists() else SP.SCRIPT_IN / f for f in args.files]
    else:
        targets = sorted(p for p in SP.SCRIPT_IN.glob("*.txt") if p.is_file())

    if not targets:
        print(f"SCRIPT: WAIT (no .txt files in {SP.SCRIPT_IN})")
        return 1

    bad = []
    for p in targets:
        if not p.exists():
            print(f"{p.name}: NOT FOUND")
            bad.append(p.name)
            continue
        if check_file(p, args.mode, args.wps):
            bad.append(p.name)

    if bad:
        print(f"SCRIPT: FIX ({', '.join(bad)})")
        return 1
    print("SCRIPT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
