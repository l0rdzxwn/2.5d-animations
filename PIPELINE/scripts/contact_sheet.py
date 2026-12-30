"""contact_sheet.py - create a labeled single-image QA contact sheet from a video or image folder.

Usage:
    py PIPELINE\\scripts\\contact_sheet.py video.mp4 --out qa_sheet.png --cols 4 --count 16
    py PIPELINE\\scripts\\contact_sheet.py VIDEOS\\001_Demo\\5_renders\\board --out board_sheet.png --cols 4
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import cv2
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP

IMG_EXT = {".png", ".jpg", ".jpeg", ".webp"}


def load_label_font(size: int) -> ImageFont.FreeTypeFont:
    for p in (SP.DEFAULT_FONT, Path(r"C:\Windows\Fonts\arialbd.ttf")):
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def sample_video(path: Path, count: int) -> list[tuple[str, Image.Image]]:
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        sys.exit(f"Cannot open video: {path}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if total <= 0:
        sys.exit(f"Video has 0 frames: {path}")
    idxs = [round(i * (total - 1) / max(1, count - 1)) for i in range(min(count, total))]
    tiles = []
    for idx in idxs:
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, frame = cap.read()
        if not ok:
            continue
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        t = idx / fps
        tiles.append((f"{int(t//60)}:{t%60:04.1f} (f{idx+1})", Image.fromarray(rgb)))
    cap.release()
    return tiles


def sample_dir(folder: Path) -> list[tuple[str, Image.Image]]:
    files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMG_EXT)
    return [(p.name, Image.open(p).convert("RGB")) for p in files]


def main() -> int:
    ap = argparse.ArgumentParser(description="Build a labeled contact sheet PNG for visual QA.")
    ap.add_argument("source", type=Path, help="Video file or directory of PNG/JPG stills")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--count", type=int, default=16, help="Frames to sample if source is a video")
    ap.add_argument("--tile-width", type=int, default=480)
    args = ap.parse_args()

    tiles = sample_dir(args.source) if args.source.is_dir() else sample_video(args.source, args.count)
    if not tiles:
        sys.exit("No frames/images found.")

    tw = args.tile_width
    ref_w, ref_h = tiles[0][1].size
    th = max(120, round(tw * ref_h / max(1, ref_w)))
    cols = max(1, args.cols)
    rows = math.ceil(len(tiles) / cols)
    pad = 10
    label_h = max(28, round(tw * 0.056))
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * (th + label_h) + (rows + 1) * pad), (18, 20, 24))
    draw = ImageDraw.Draw(sheet)
    font = load_label_font(max(14, round(tw * 0.032)))

    for i, (label, im) in enumerate(tiles):
        r, c = divmod(i, cols)
        x = pad + c * (tw + pad)
        y = pad + r * (th + label_h + pad)
        draw.rectangle((x, y, x + tw, y + label_h), fill=(28, 32, 38))
        draw.text((x + 10, y + label_h // 2), label, font=font, fill=(255, 210, 43), anchor="lm")
        resized = im.resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(resized, (x, y + label_h))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.out)
    print(f"Wrote contact sheet ({len(tiles)} tiles, {sheet.size[0]}x{sheet.size[1]}) -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
