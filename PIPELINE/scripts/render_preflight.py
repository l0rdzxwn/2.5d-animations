"""render_preflight.py - safety check before launching heavy renders/encodes (lesson M07).

Checks free RAM (>= 3 GB), free disk space (>= 5 GB), FFmpeg/FFprobe availability,
default font, and active video status.
"""
from __future__ import annotations

import ctypes
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP


def free_ram_gb() -> float | None:
    if sys.platform != "win32":
        return None
    class _MS(ctypes.Structure):
        _fields_ = [("n", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
            (k, ctypes.c_ulonglong) for k in ("total", "free", "ct", "cfree", "vt", "vf", "ve")
        ]
    m = _MS()
    m.n = ctypes.sizeof(_MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.free / (1024 ** 3)


def check_bin(exe: str) -> bool:
    try:
        r = subprocess.run([exe, "-version"], capture_output=True, text=True, timeout=10)
        return r.returncode == 0
    except Exception:
        return False


def main() -> int:
    issues = []
    ram = free_ram_gb()
    if ram is not None:
        status = "OK" if ram >= 3.0 else "LOW"
        print(f"RAM free   : {ram:.2f} GB [{status}] (recommended >= 3.0 GB)")
        if ram < 3.0:
            issues.append(f"Low free RAM ({ram:.2f} GB)")

    free_disk = shutil.disk_usage(SP.ROOT).free / (1024 ** 3)
    d_status = "OK" if free_disk >= 5.0 else "LOW"
    print(f"Disk free  : {free_disk:.1f} GB [{d_status}] on {SP.ROOT.drive or SP.ROOT}")
    if free_disk < 5.0:
        issues.append(f"Low disk space ({free_disk:.1f} GB)")

    for label, exe in (("ffmpeg", SP.FFMPEG), ("ffprobe", SP.FFPROBE)):
        ok = check_bin(exe)
        print(f"{label:<10} : {'OK' if ok else 'MISSING'} ({exe})")
        if not ok:
            issues.append(f"Missing {label}")

    print(f"Font       : {'OK' if SP.DEFAULT_FONT.exists() else 'FALLBACK'} ({SP.DEFAULT_FONT.name})")
    v = SP.active_video()
    print(f"Active vid : {v.name if v else '(none yet)'}")

    if issues:
        print("PREFLIGHT: HOLD — " + "; ".join(issues))
        return 1
    print("PREFLIGHT: GO")
    return 0


if __name__ == "__main__":
    sys.exit(main())
