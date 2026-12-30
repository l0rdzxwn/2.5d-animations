"""captions.py - burn Filipinoy Story-style ALL-CAPS kinetic captions using Pillow + FFmpeg.

Features:
- Scales proportionally to any resolution (16:9 1920x1080 default, or 9:16 1080x1920).
- Hard swap per word (or short phrase via --group N), no mushy fades.
- ALL CAPS bold Poppins ExtraBold (falls back to Impact / Arial Black), heavy black outline + hard shadow.
- --accent-numbers highlights peso amounts (₱14, ₱900) and digits/percentages in bright yellow (#FFD22B).

Usage:
    py PIPELINE\\scripts\\captions.py input.mp4 output.mp4 --words narration_words.json --accent-numbers
    py PIPELINE\\scripts\\captions.py input.mp4 output.mp4 --words words.json --group 2 --y-frac 0.84
"""
from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP

FONT_CANDIDATES = [
    SP.DEFAULT_FONT,
    Path(r"C:\Windows\Fonts\ariblk.ttf"),
    Path(r"C:\Windows\Fonts\impact.ttf"),
    Path(r"C:\Windows\Fonts\arialbd.ttf"),
]

PESO_FONT_CANDIDATES = [
    Path(r"C:\Windows\Fonts\seguibl.ttf"),
    Path(r"C:\Windows\Fonts\arialbd.ttf"),
    Path(r"C:\Windows\Fonts\segoeuib.ttf"),
]

YELLOW = (255, 210, 43, 255)
WHITE = (255, 255, 255, 255)
BLACK = (0, 0, 0, 255)


def pick_font(custom: str | None) -> Path:
    if custom and Path(custom).exists():
        return Path(custom)
    for cand in FONT_CANDIDATES:
        if cand.exists():
            return cand
    sys.exit("No bold font found. Place Poppins-ExtraBold.ttf in MAIN/ASSETS/FONTS/.")


def clean_text(raw: str, keep_upper: bool = True) -> str:
    # Keep letters, digits, peso sign, comma/dot inside numbers, %, apostrophes
    txt = re.sub(r"[^\w₱%.,'’-]", "", raw.strip())
    txt = txt.strip(".,'’-")
    return txt.upper() if keep_upper else txt


def is_number_token(text: str) -> bool:
    return bool(re.search(r"[₱\d]", text))


def probe_video(path: Path) -> tuple[int, int, float, float]:
    out = subprocess.run(
        [
            SP.FFPROBE, "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=width,height,r_frame_rate",
            "-show_entries", "format=duration", "-of", "json", str(path),
        ],
        capture_output=True, text=True, check=True,
    ).stdout
    info = json.loads(out)
    s = info["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(num) / float(den), float(info["format"]["duration"])


def build_timeline(words: list[dict], fps: float, group: int = 1, upper: bool = True) -> list[tuple[float, str]]:
    min_show = max(2.0 / fps, 0.08)
    cleaned = []
    for w in words:
        t = clean_text(str(w["word"]), keep_upper=upper)
        if t:
            cleaned.append([float(w["start"]), float(w["end"]), t])
    cleaned.sort(key=lambda r: r[0])

    if group > 1:
        grouped = []
        for i in range(0, len(cleaned), group):
            chunk = cleaned[i:i + group]
            grouped.append([chunk[0][0], chunk[-1][1], " ".join(x[2] for x in chunk)])
        rows = grouped
    else:
        rows = cleaned

    for i in range(len(rows) - 1):
        s0, s1 = rows[i][0], rows[i + 1][0]
        if s1 - s0 < min_show - 1e-6:
            nxt_end = rows[i + 1][1]
            rows[i + 1][0] = s0 + min_show if (s0 + min_show <= nxt_end) else s0 + (nxt_end - s0) / 2.0

    return [(r[0], r[2]) for r in rows]


class CaptionRenderer:
    def __init__(self, width: int, height: int, font_path: Path, y_frac: float, accent_numbers: bool, size_frac: float):
        self.w = width
        self.h = height
        self.font_size = max(24, round(height * size_frac))
        self.font = ImageFont.truetype(str(font_path), self.font_size)
        peso_path = next((p for p in PESO_FONT_CANDIDATES if p.exists()), font_path)
        self.peso_font = ImageFont.truetype(str(peso_path), self.font_size)
        self.outline = max(2, round(self.font_size * 0.085))
        self.dx = max(2, round(self.font_size * 0.07))
        self.dy = max(2, round(self.font_size * 0.08))
        self.cx = width // 2
        self.by = round(height * y_frac)
        self.accent_numbers = accent_numbers
        self.cache: dict[str, tuple[Image.Image, int, int]] = {}

    def get(self, text: str) -> tuple[Image.Image, int, int]:
        if text in self.cache:
            return self.cache[text]
        use_font = self.peso_font if "₱" in text else self.font
        dummy = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        bl, bt, br, bb = dummy.textbbox((0, 0), text, font=use_font, anchor="ms", stroke_width=self.outline)
        pad = self.outline + 6
        left = int(min(bl, bl + self.dx)) - pad
        top = int(min(bt, bt + self.dy)) - pad
        right = int(max(br, br + self.dx)) + pad + 1
        bottom = int(max(bb, bb + self.dy)) + pad + 1

        layer = Image.new("RGBA", (right - left, bottom - top), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        ox, oy = -left, -top

        # Hard shadow first
        draw.text(
            (ox + self.dx, oy + self.dy), text, font=use_font,
            fill=BLACK, anchor="ms", stroke_width=self.outline, stroke_fill=BLACK,
        )

        # Fill color (highlight peso/numbers if enabled)
        fill = YELLOW if (self.accent_numbers and is_number_token(text)) else WHITE
        draw.text(
            (ox, oy), text, font=use_font,
            fill=fill, anchor="ms", stroke_width=self.outline, stroke_fill=BLACK,
        )
        self.cache[text] = (layer, self.cx + left, self.by + top)
        return self.cache[text]


def main() -> int:
    ap = argparse.ArgumentParser(description="Burn kinetic ALL-CAPS captions onto video.")
    ap.add_argument("inp", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--words", type=Path, default=None, help="narration_words.json path")
    ap.add_argument("--font", default=None, help="Override TTF font path")
    ap.add_argument("--y-frac", type=float, default=None, help="Baseline Y fraction (default: 0.84 landscape, 0.71 portrait)")
    ap.add_argument("--size-frac", type=float, default=None, help="Font size as fraction of height (default: 0.088 landscape, 0.056 portrait)")
    ap.add_argument("--group", type=int, default=1, help="Words per caption card (default: 1)")
    ap.add_argument("--accent-numbers", action="store_true", help="Highlight ₱/number words in bright yellow")
    ap.add_argument("--no-upper", action="store_true", help="Preserve original casing")
    ap.add_argument("--crf", type=int, default=18)
    args = ap.parse_args()

    words_path = args.words
    if words_path is None:
        v = SP.active_video()
        if not v:
            sys.exit("Pass --words narration_words.json or activate a video.")
        words_path = v / "2_audio" / "narration_words.json"

    W, H, fps, dur = probe_video(args.inp)
    portrait = H > W
    y_frac = args.y_frac if args.y_frac is not None else (0.71 if portrait else 0.84)
    size_frac = args.size_frac if args.size_frac is not None else (0.056 if portrait else 0.088)
    font_path = pick_font(args.font)

    words_data = json.loads(words_path.read_text(encoding="utf-8"))
    words = words_data if isinstance(words_data, list) else words_data["words"]
    items = build_timeline(words, fps, group=max(1, args.group), upper=not args.no_upper)
    starts = [s for s, _ in items]
    renderer = CaptionRenderer(W, H, font_path, y_frac, args.accent_numbers, size_frac)

    print(f"Captions: {W}x{H} @ {fps:.3f} fps ({dur:.2f}s) | {len(items)} cues | font={font_path.name} ({renderer.font_size}px) | y={y_frac:.2f}")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_name(args.out.stem + ".tmp" + args.out.suffix)
    frame_bytes = W * H * 4

    dec = subprocess.Popen(
        [SP.FFMPEG, "-v", "error", "-i", str(args.inp), "-map", "0:v:0", "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
        stdout=subprocess.PIPE,
    )
    enc = subprocess.Popen(
        [
            SP.FFMPEG, "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", f"{fps}",
            "-i", "-", "-i", str(args.inp),
            "-map", "0:v", "-map", "1:a:0?",
            "-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf), "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-movflags", "+faststart", str(tmp),
        ],
        stdin=subprocess.PIPE,
    )
    n = 0
    try:
        while True:
            buf = bytearray()
            while len(buf) < frame_bytes:
                chunk = dec.stdout.read(frame_bytes - len(buf))
                if not chunk:
                    break
                buf += chunk
            if len(buf) < frame_bytes:
                break
            t = n / fps
            j = bisect.bisect_right(starts, t + 1e-9) - 1
            frame = Image.frombytes("RGBA", (W, H), bytes(buf))
            if j >= 0:
                layer, x, y = renderer.get(items[j][1])
                frame.alpha_composite(layer, dest=(x, y))
            enc.stdin.write(frame.tobytes())
            n += 1
    finally:
        if enc.stdin:
            enc.stdin.close()
        if dec.stdout:
            dec.stdout.close()
        dec.wait()
        rc = enc.wait()
    if rc != 0:
        sys.exit(f"FFmpeg encode failed (rc={rc})")
    os.replace(tmp, args.out)
    print(f"Wrote {args.out} ({n} frames)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
