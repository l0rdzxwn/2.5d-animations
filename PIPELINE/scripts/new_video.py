"""new_video.py - scaffold VIDEOS/NNN_Name/ from VIDEOS/_TEMPLATE/ and set ACTIVE_VIDEO.txt.

Usage:
    py PIPELINE\\scripts\\new_video.py "Sari Sari Store"
    py PIPELINE\\scripts\\new_video.py "Jeepney Math" --mode story --no-activate
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP


def slugify(name: str) -> str:
    clean = re.sub(r"[^A-Za-z0-9]+", "_", name.strip()).strip("_")
    return clean or "New_Video"


def next_number() -> int:
    nums = []
    for p in SP.VIDEOS.glob("[0-9][0-9][0-9]_*"):
        if p.is_dir():
            nums.append(int(p.name[:3]))
    return (max(nums) + 1) if nums else 1


def main() -> None:
    ap = argparse.ArgumentParser(description="Create a new episode folder from _TEMPLATE.")
    ap.add_argument("name", help="Episode name (e.g. 'Jeepney Driver')")
    ap.add_argument("--mode", choices=list(SP.PRESETS.keys()), default="story")
    ap.add_argument("--no-activate", action="store_true", help="Do not update ACTIVE_VIDEO.txt")
    args = ap.parse_args()

    if not SP.TEMPLATE.exists():
        sys.exit(f"Template folder missing: {SP.TEMPLATE}")

    num = next_number()
    folder_name = f"{num:03d}_{slugify(args.name)}"
    dest = SP.VIDEOS / folder_name
    if dest.exists():
        sys.exit(f"Already exists: {dest}")

    shutil.copytree(SP.TEMPLATE, dest)

    preset = SP.PRESETS[args.mode]
    mode_label = f"`{args.mode}` ({preset['width']}×{preset['height']} @ {preset['fps']} fps, {preset['min_s']//60}:{preset['min_s']%60:02d}–{preset['max_s']//60}:{preset['max_s']%60:02d})"
    for md in dest.rglob("*.md"):
        txt = md.read_text(encoding="utf-8")
        txt = txt.replace("<NNN_Name>", folder_name).replace("<Name>", slugify(args.name))
        if md.name == "PROJECT_SPEC.md":
            txt = re.sub(r"\*\*Mode:\*\* .*", f"**Mode:** {mode_label}", txt)
        md.write_text(txt, encoding="utf-8")

    if not args.no_activate:
        SP.ACTIVE_FILE.write_text(folder_name + "\n", encoding="utf-8")
        print(f"Created {dest} and set ACTIVE_VIDEO.txt = {folder_name}")
    else:
        print(f"Created {dest} (ACTIVE_VIDEO.txt unchanged)")


if __name__ == "__main__":
    main()
