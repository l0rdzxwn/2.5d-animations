"""paths.py - single source of truth for all project paths & video presets.

Never hard-code user paths in any script. Import this module via _sp.py or sys.path.
Override root with env var ANIM2D_ROOT, and tool locations with PIPELINE/local_config.json.
"""
from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

ROOT = Path(os.environ.get("ANIM2D_ROOT", Path(__file__).resolve().parents[1])).resolve()
PIPELINE = ROOT / "PIPELINE"
SCRIPTS = PIPELINE / "scripts"
DOCS = ROOT / "DOCS"
MAIN = ROOT / "MAIN"
PRODUCTION = MAIN / "PRODUCTION"
SCRIPT_IN = PRODUCTION / "SCRIPT"
SCRIPT_USED = SCRIPT_IN / "USED SCRIPT"
VO_IN = PRODUCTION / "VO"
VO_USED = VO_IN / "USED VO"
FINAL_OUT = PRODUCTION / ".FINAL OUTPUT"
CHECKLIST = PRODUCTION / "Final CheckList" / "FINAL_CHECKLIST.md"

ASSETS = MAIN / "ASSETS"
CHAR_LIB = ASSETS / "CHARACTERS"
SET_LIB = ASSETS / "SETS"
PROP_LIB = ASSETS / "PROPS"
OVERLAY_LIB = ASSETS / "OVERLAYS"
SFX_LIB = ASSETS / "SFX"
BGM_LIB = ASSETS / "BGM"
FONTS_LIB = ASSETS / "FONTS"
DEFAULT_FONT = FONTS_LIB / "Poppins-ExtraBold.ttf"

VIDEOS = ROOT / "VIDEOS"
TEMPLATE = VIDEOS / "_TEMPLATE"
ACTIVE_FILE = PIPELINE / "ACTIVE_VIDEO.txt"

_LOCAL_CFG = PIPELINE / "local_config.json"
_cfg = json.loads(_LOCAL_CFG.read_text(encoding="utf-8")) if _LOCAL_CFG.exists() else {}


def _find_tool(cfg_key: str, binary: str) -> str:
    val = _cfg.get(cfg_key) or ""
    if val and Path(val).exists():
        return val
    found = shutil.which(val or binary)
    return found or binary


FFMPEG = _find_tool("ffmpeg", "ffmpeg")
FFPROBE = _find_tool("ffprobe", "ffprobe")
BLENDER_EXE = _cfg.get("blender_exe", "")

PRESETS = {
    "story": {"width": 1920, "height": 1080, "fps": 30, "min_s": 600, "max_s": 750, "aim_s": 675, "y_frac": 0.84},
    "explainer": {"width": 1920, "height": 1080, "fps": 30, "min_s": 180, "max_s": 330, "aim_s": 255, "y_frac": 0.84},
    "short": {"width": 1080, "height": 1920, "fps": 30, "min_s": 60, "max_s": 120, "aim_s": 90, "y_frac": 0.71},
}

TAGALOG_WPS = 2.45  # Approximate conversational Tagalog narration pace; calibrate on your own first VO!


def active_name() -> str:
    if not ACTIVE_FILE.exists():
        return ""
    return ACTIVE_FILE.read_text(encoding="utf-8").strip()


def active_video() -> Path | None:
    name = active_name()
    if not name:
        return None
    p = VIDEOS / name
    return p if p.exists() else None


def video_paths(video_dir: Path | None = None) -> dict[str, Path]:
    v = video_dir or active_video()
    if v is None:
        raise RuntimeError("No active video set. Run: py PIPELINE\\scripts\\new_video.py <Name>")
    return {
        "root": v,
        "spec": v / "PROJECT_SPEC.md",
        "sources": v / "SOURCES.md",
        "credits": v / "CREDITS.md",
        "script_dir": v / "1_script",
        "script_md": v / "1_script" / "script.md",
        "shot_breakdown": v / "1_script" / "shot_breakdown.md",
        "audio_dir": v / "2_audio",
        "words": v / "2_audio" / "narration_words.json",
        "master_mix": v / "2_audio" / "master_mix.wav",
        "assets_dir": v / "3_assets",
        "overlays_dir": v / "3_assets" / "overlays",
        "anim_dir": v / "4_anim",
        "shots_timing": v / "4_anim" / "shots_timing.json",
        "renders_dir": v / "5_renders",
        "board_dir": v / "5_renders" / "board",
        "preview_dir": v / "5_renders" / "preview",
        "qa_dir": v / "5_renders" / "qa",
        "final_dir": v / "5_renders" / "final",
    }
