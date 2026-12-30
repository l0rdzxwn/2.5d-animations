"""overlay_gen.py - generate crisp 1920x1080 transparent RGBA PNG explainer overlays
matching the Filipinoy Story visual language:

1. header   : Top formula bar (e.g. "₱200 = HUGAS JEEP")
2. defbar   : Definition bar (e.g. term="HULOG", desc="bayad nang paunti-unti para maging iyo")
3. callout  : Yellow rounded pill + thin leader line + circular pin anchor (e.g. "₱28", "1 UPUAN")
4. notebook : Spiral notebook ledger card (e.g. title="KIKITAIN MUNA", rows=[...], total="₱2,250")
5. batch    : Render a JSON list of overlays in one command.
6. demo     : Generate one sample of each overlay type to inspect the visual style.

Usage:
    py PIPELINE\\scripts\\overlay_gen.py demo --out tmp_overlays
    py PIPELINE\\scripts\\overlay_gen.py header --text "₱200 = HUGAS JEEP" --out header.png
    py PIPELINE\\scripts\\overlay_gen.py defbar --term "HULOG" --desc "bayad nang paunti-unti" --out def.png
    py PIPELINE\\scripts\\overlay_gen.py callout --text "₱28" --pill 1280,320 --pin 1060,520 --out c1.png
    py PIPELINE\\scripts\\overlay_gen.py batch --spec overlays.json --out out_dir
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP

YELLOW = (255, 210, 43, 255)
INK = (20, 22, 26, 255)
DARK_BAR = (20, 24, 31, 232)
WHITE = (255, 255, 255, 255)
PAPER = (249, 244, 229, 255)
RULE = (182, 206, 232, 255)
MARGIN_RED = (218, 92, 92, 210)
RED_TEXT = (192, 42, 42, 255)
SPIRAL_DARK = (52, 56, 62, 255)


def load_font(size: int, text: str = "") -> ImageFont.FreeTypeFont:
    # Poppins-ExtraBold lacks the Philippine Peso glyph (₱, U+20B1); swap to Segoe UI Black when needed.
    if "₱" in text:
        for cand in (Path(r"C:\Windows\Fonts\seguibl.ttf"), Path(r"C:\Windows\Fonts\arialbd.ttf"), Path(r"C:\Windows\Fonts\segoeuib.ttf")):
            if cand.exists():
                return ImageFont.truetype(str(cand), size)
    for cand in (SP.DEFAULT_FONT, Path(r"C:\Windows\Fonts\seguibl.ttf"), Path(r"C:\Windows\Fonts\arialbd.ttf")):
        if cand.exists():
            return ImageFont.truetype(str(cand), size)
    return ImageFont.load_default()


def parse_xy(s: str) -> tuple[int, int]:
    a, b = s.split(",")
    return int(a.strip()), int(b.strip())


def make_header(text: str, out: Path, w: int = 1920, h: int = 1080, y_frac: float = 0.085) -> Path:
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    font = load_font(round(h * 0.056), text)
    bb = d.textbbox((0, 0), text, font=font, stroke_width=4)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    px, py = round(w * 0.025), round(h * 0.018)
    cx, cy = w // 2, round(h * y_frac)
    rect = (cx - tw // 2 - px, cy - th // 2 - py, cx + tw // 2 + px, cy + th // 2 + py)
    # hard shadow
    d.rounded_rectangle((rect[0] + 6, rect[1] + 8, rect[2] + 6, rect[3] + 8), radius=24, fill=(0, 0, 0, 150))
    d.rounded_rectangle(rect, radius=24, fill=DARK_BAR, outline=INK, width=5)
    d.text((cx, cy), text, font=font, fill=YELLOW, anchor="mm", stroke_width=3, stroke_fill=INK)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return out


def make_defbar(term: str, desc: str, out: Path, w: int = 1920, h: int = 1080, y_frac: float = 0.69) -> Path:
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f_term = load_font(round(h * 0.036), term)
    f_desc = load_font(round(h * 0.032), desc)
    prefix = f"{term} = "
    b1 = d.textbbox((0, 0), prefix, font=f_term)
    b2 = d.textbbox((0, 0), desc, font=f_desc)
    tw1, tw2 = b1[2] - b1[0], b2[2] - b2[0]
    total_w = tw1 + tw2
    box_h = round(h * 0.088)
    pad_x = round(w * 0.028)
    cx, cy = w // 2, round(h * y_frac)
    rect = (cx - total_w // 2 - pad_x, cy - box_h // 2, cx + total_w // 2 + pad_x, cy + box_h // 2)
    d.rounded_rectangle((rect[0] + 6, rect[1] + 8, rect[2] + 6, rect[3] + 8), radius=22, fill=(0, 0, 0, 140))
    d.rounded_rectangle(rect, radius=22, fill=DARK_BAR, outline=YELLOW, width=4)
    start_x = cx - total_w // 2
    d.text((start_x, cy), prefix, font=f_term, fill=YELLOW, anchor="lm")
    d.text((start_x + tw1, cy), desc, font=f_desc, fill=WHITE, anchor="lm")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return out


def make_callout(
    text: str,
    pill_xy: tuple[int, int],
    pin_xy: tuple[int, int],
    out: Path,
    w: int = 1920,
    h: int = 1080,
    bg_rgba=YELLOW,
) -> Path:
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Leader line (shadow + dark ink + crisp white inner highlight)
    d.line((pill_xy[0] + 3, pill_xy[1] + 4, pin_xy[0] + 3, pin_xy[1] + 4), fill=(0, 0, 0, 120), width=7)
    d.line((pill_xy, pin_xy), fill=WHITE, width=9)
    d.line((pill_xy, pin_xy), fill=INK, width=5)

    # Pin anchor dot
    r = max(10, round(h * 0.013))
    d.ellipse((pin_xy[0] - r - 3, pin_xy[1] - r - 3, pin_xy[0] + r + 3, pin_xy[1] + r + 3), fill=WHITE)
    d.ellipse((pin_xy[0] - r, pin_xy[1] - r, pin_xy[0] + r, pin_xy[1] + r), fill=bg_rgba, outline=INK, width=5)

    # Pill badge
    font = load_font(round(h * 0.044), text)
    bb = d.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    px, py = round(h * 0.028), round(h * 0.018)
    rect = (pill_xy[0] - tw // 2 - px, pill_xy[1] - th // 2 - py, pill_xy[0] + tw // 2 + px, pill_xy[1] + th // 2 + py)
    rad = (rect[3] - rect[1]) // 2
    d.rounded_rectangle((rect[0] + 5, rect[1] + 7, rect[2] + 5, rect[3] + 7), radius=rad, fill=(0, 0, 0, 140))
    d.rounded_rectangle(rect, radius=rad, fill=bg_rgba, outline=INK, width=6)
    d.text(pill_xy, text, font=font, fill=INK, anchor="mm")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return out


def make_notebook(
    title: str,
    rows: list[tuple[str, str]],
    total_label: str,
    total_val: str,
    out: Path,
    w: int = 1920,
    h: int = 1080,
) -> Path:
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    card_w = round(w * 0.44)
    row_h = round(h * 0.072)
    header_h = round(h * 0.14)
    card_h = header_h + (len(rows) + 1) * row_h + round(h * 0.09)
    x0 = (w - card_w) // 2
    y0 = max(round(h * 0.09), (h - card_h) // 2 - round(h * 0.03))
    x1, y1 = x0 + card_w, y0 + card_h

    # Drop shadow + paper body
    d.rounded_rectangle((x0 + 12, y0 + 14, x1 + 12, y1 + 14), radius=24, fill=(0, 0, 0, 130))
    d.rounded_rectangle((x0, y0, x1, y1), radius=24, fill=PAPER, outline=INK, width=6)

    # Ruled lines + left red margin
    line_y = y0 + header_h
    while line_y < y1 - 24:
        d.line((x0 + 12, line_y, x1 - 12, line_y), fill=RULE, width=3)
        line_y += row_h
    d.line((x0 + 68, y0 + 28, x0 + 68, y1 - 18), fill=MARGIN_RED, width=3)

    # Spiral rings at top
    n_rings = 9
    step = (card_w - 110) // (n_rings - 1)
    for i in range(n_rings):
        rx = x0 + 55 + i * step
        d.ellipse((rx - 14, y0 + 16, rx + 14, y0 + 44), fill=INK)
        d.arc((rx - 12, y0 - 24, rx + 12, y0 + 34), start=170, end=10, fill=SPIRAL_DARK, width=8)

    f_title = load_font(round(h * 0.048), title)
    f_total = load_font(round(h * 0.044), total_label + total_val)

    d.text(((x0 + x1) // 2, y0 + round(h * 0.092)), title.upper(), font=f_title, fill=INK, anchor="mm")

    cur_y = y0 + header_h + row_h // 2
    for label, val in rows:
        f_lbl = load_font(round(h * 0.036), label)
        f_val = load_font(round(h * 0.036), val)
        d.text((x0 + 90, cur_y), label, font=f_lbl, fill=INK, anchor="lm")
        d.text((x1 - 54, cur_y), val, font=f_val, fill=RED_TEXT if val.strip().startswith("-") else INK, anchor="rm")
        cur_y += row_h

    # Total underline + bold sum
    d.line((x0 + 82, cur_y - row_h // 2 + 4, x1 - 44, cur_y - row_h // 2 + 4), fill=INK, width=5)
    d.text((x0 + 90, cur_y + 8), total_label.upper(), font=f_total, fill=INK, anchor="lm")
    # Highlight yellow swipe behind total value
    vb = d.textbbox((x1 - 54, cur_y + 8), total_val, font=f_total, anchor="rm")
    d.rounded_rectangle((vb[0] - 12, vb[1] - 6, vb[2] + 12, vb[3] + 6), radius=10, fill=YELLOW)
    d.text((x1 - 54, cur_y + 8), total_val, font=f_total, fill=INK, anchor="rm")

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return out


def run_batch(spec_path: Path, out_dir: Path) -> None:
    items = json.loads(spec_path.read_text(encoding="utf-8"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for item in items:
        kind = item["type"]
        out = out_dir / item["file"]
        if kind == "header":
            make_header(item["text"], out)
        elif kind == "defbar":
            make_defbar(item["term"], item["desc"], out)
        elif kind == "callout":
            make_callout(item["text"], tuple(item["pill"]), tuple(item["pin"]), out)
        elif kind == "notebook":
            rows = [(r[0], r[1]) for r in item["rows"]]
            make_notebook(item["title"], rows, item["total_label"], item["total_val"], out)
        else:
            raise ValueError(f"Unknown overlay type: {kind}")
        print(f"Wrote {out}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate Filipinoy Story-style explainer overlay PNGs.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_hdr = sub.add_parser("header")
    p_hdr.add_argument("--text", required=True)
    p_hdr.add_argument("--out", type=Path, required=True)

    p_def = sub.add_parser("defbar")
    p_def.add_argument("--term", required=True)
    p_def.add_argument("--desc", required=True)
    p_def.add_argument("--out", type=Path, required=True)

    p_cal = sub.add_parser("callout")
    p_cal.add_argument("--text", required=True)
    p_cal.add_argument("--pill", required=True, help="x,y center of yellow pill")
    p_cal.add_argument("--pin", required=True, help="x,y target dot anchor")
    p_cal.add_argument("--out", type=Path, required=True)

    p_nb = sub.add_parser("notebook")
    p_nb.add_argument("--title", required=True)
    p_nb.add_argument("--rows", required=True, help="JSON list of [label, value] pairs")
    p_nb.add_argument("--total-label", required=True)
    p_nb.add_argument("--total-val", required=True)
    p_nb.add_argument("--out", type=Path, required=True)

    p_bat = sub.add_parser("batch")
    p_bat.add_argument("--spec", type=Path, required=True)
    p_bat.add_argument("--out", type=Path, required=True)

    p_dem = sub.add_parser("demo")
    p_dem.add_argument("--out", type=Path, default=Path("overlay_demo"))

    args = ap.parse_args()
    if args.cmd == "header":
        print("Wrote", make_header(args.text, args.out))
    elif args.cmd == "defbar":
        print("Wrote", make_defbar(args.term, args.desc, args.out))
    elif args.cmd == "callout":
        print("Wrote", make_callout(args.text, parse_xy(args.pill), parse_xy(args.pin), args.out))
    elif args.cmd == "notebook":
        rows = [(a, b) for a, b in json.loads(args.rows)]
        print("Wrote", make_notebook(args.title, rows, args.total_label, args.total_val, args.out))
    elif args.cmd == "batch":
        run_batch(args.spec, args.out)
    elif args.cmd == "demo":
        d = args.out
        print("Wrote", make_header("₱200 = HUGAS JEEP", d / "demo_header.png"))
        print("Wrote", make_defbar("HULOG", "bayad nang paunti-unti para maging iyo", d / "demo_defbar.png"))
        print("Wrote", make_callout("₱28 / 1 UPUAN", (1340, 310), (1050, 520), d / "demo_callout.png"))
        print("Wrote", make_notebook(
            "KIKITAIN MUNA",
            [("Boundary", "₱900"), ("Diesel", "₱1,350"), ("Barker tips", "₱40")],
            "Total", "₱2,290", d / "demo_notebook.png",
        ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
