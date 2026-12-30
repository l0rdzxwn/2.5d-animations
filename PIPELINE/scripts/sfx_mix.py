"""sfx_mix.py - voice-first audio mastering engine (adapted from boon-shorts sfx_kit.py).

- Levels the VO first (prevents 4-7 dB Tagalog sentence-start spikes, lesson M02).
- Places SFX cues from a JSON list (relative to MAIN/ASSETS/SFX/ or absolute paths).
- Mixes optional ducked BGM (~19 dB under voice, ducked another 6 dB during speech).
- Normalizes final master to -16.0 LUFS integrated, true peak <= -1.0 dBTP.
- Writes cue_table.md alongside the output wav.

Cues JSON format:
[
  {"time": 0.00, "file": "01_impacts_hits/boom.wav", "gain": 0.35, "why": "opening hook"},
  {"time": 4.20, "file": "03_ui_coins_math/coin.wav", "gain": 0.25, "shot": 2, "why": "peso callout"},
  {"time": 0.00, "file": "04_ambience_pinoy/street.mp3", "gain": 0.08, "until": 42.0, "bed": true, "why": "morning street"}
]

Usage:
    py PIPELINE\\scripts\\sfx_mix.py --vo narration.wav --out master_mix.wav
    py PIPELINE\\scripts\\sfx_mix.py --vo narration.wav --cues cues.json --bgm bgm.mp3 --out master_mix.wav
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import wave

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sp import SP

SR = 48000
TARGET_LUFS = -16.0
PEAK_CEIL_DB = -1.3


def moving_avg(x: np.ndarray, win: int) -> np.ndarray:
    win = max(1, int(win))
    if win == 1 or len(x) == 0:
        return x.copy()
    pad_l = win // 2
    pad_r = win - 1 - pad_l
    padded = np.pad(x, (pad_l, pad_r), mode="edge")
    cs = np.cumsum(np.concatenate(([0.0], padded)))
    return (cs[win:] - cs[:-win]) / float(win)


def sliding_min(x: np.ndarray, win: int) -> np.ndarray:
    """Fast 1D minimum filter using pure NumPy block + edge reduction (van Herk-style)."""
    win = max(1, int(win)) | 1
    n = len(x)
    if n == 0 or win == 1:
        return x.copy()
    half = win // 2
    padded = np.pad(x, (half, half), mode="edge")
    # Block size = win
    m = len(padded)
    pad_end = (win - (m % win)) % win
    if pad_end:
        padded = np.pad(padded, (0, pad_end), mode="edge")
    blocks = padded.reshape(-1, win)
    prefix = np.minimum.accumulate(blocks, axis=1).ravel()
    suffix = np.minimum.accumulate(blocks[:, ::-1], axis=1)[:, ::-1].ravel()
    return np.minimum(suffix[:n], prefix[win - 1:win - 1 + n])


def write_stereo_wav16(path: Path, mono: np.ndarray) -> None:
    pcm = (np.clip(mono, -1.0, 1.0) * 32767.0).astype(np.int16)
    stereo = np.column_stack([pcm, pcm])
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(stereo.tobytes())


def decode_mono(path: Path) -> np.ndarray:
    r = subprocess.run(
        [SP.FFMPEG, "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
        capture_output=True,
    )
    if r.returncode != 0:
        raise RuntimeError(f"FFmpeg decode failed for {path}: {r.stderr.decode(errors='replace')[-300:]}")
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)


def measure_lufs(wav_path: Path) -> tuple[float, float]:
    r = subprocess.run(
        [SP.FFMPEG, "-hide_banner", "-i", str(wav_path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True, errors="replace",
    )
    tail = r.stderr[r.stderr.rindex("Summary:"):]
    i_lufs = float(tail.split("I:")[1].split()[0])
    tp = float(tail.split("Peak:")[1].split()[0])
    return i_lufs, tp


def limit_peak(y: np.ndarray, ceil: float) -> np.ndarray:
    win = int(0.005 * SR) | 1
    g = np.minimum(1.0, ceil / (np.abs(y) + 1e-9))
    return y * moving_avg(sliding_min(g, win), win)


def level_voice(v: np.ndarray) -> np.ndarray:
    """Gentle 2-pass 0.2 s RMS levelling (from boon-shorts sfx_kit.py, zero pumping)."""
    for _ in range(2):
        lvl = 10 * np.log10(moving_avg(v ** 2, int(0.20 * SR)) + 1e-12)
        active = lvl > np.percentile(lvl, 95) - 22.0
        if not active.any():
            break
        med = np.median(lvl[active])
        diff = lvl - med
        gain_db = np.where(
            diff > 0,
            -0.62 * np.maximum(0.0, diff - 0.8),
            np.where(active, 0.30 * np.minimum(6.0, np.maximum(0.0, -diff - 2.0)), 0.0),
        )
        v = v * (10.0 ** (moving_avg(gain_db, int(0.10 * SR)) / 20.0))
    return v


def main() -> int:
    ap = argparse.ArgumentParser(description="Level VO, mix SFX/BGM, and master to -16 LUFS.")
    ap.add_argument("--vo", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--cues", type=Path, default=None, help="Optional SFX cues JSON")
    ap.add_argument("--bgm", type=Path, default=None, help="Optional music bed mp3/wav")
    ap.add_argument("--bgm-under-db", type=float, default=19.0, help="BGM dB below voice (default: 19)")
    ap.add_argument("--duration", type=float, default=None, help="Override output duration in seconds")
    ap.add_argument("--target-lufs", type=float, default=TARGET_LUFS)
    args = ap.parse_args()

    vo_raw = decode_mono(args.vo)
    total_n = int(round(args.duration * SR)) if args.duration else len(vo_raw)
    vo = np.pad(vo_raw[:total_n], (0, max(0, total_n - len(vo_raw))))
    vo = level_voice(vo)
    v_peak = float(np.percentile(np.abs(vo), 99.5)) or 1.0

    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp_wav = args.out.with_name("_tmp_measure.wav")

    def write_tmp(arr: np.ndarray) -> None:
        write_stereo_wav16(tmp_wav, arr)

    write_tmp(vo)
    vo_lufs, _ = measure_lufs(tmp_wav)

    # SFX layer
    fx = np.zeros(total_n, dtype=np.float64)
    cues = json.loads(args.cues.read_text(encoding="utf-8")) if (args.cues and args.cues.exists()) else []
    cache: dict[str, np.ndarray] = {}
    table_rows = []
    for cue in sorted(cues, key=lambda c: float(c["time"])):
        t = float(cue["time"])
        rel = cue["file"]
        p = Path(rel) if Path(rel).is_absolute() else (SP.SFX_LIB / rel)
        if not p.exists():
            print(f"WARN missing SFX skipped: {p}")
            continue
        if str(p) not in cache:
            arr = decode_mono(p)
            mx = np.abs(arr).max()
            cache[str(p)] = arr / (mx + 1e-9)
        x = cache[str(p)]
        gain = float(cue.get("gain", 0.20))
        until = cue.get("until")
        is_bed = bool(cue.get("bed", False))
        if is_bed:
            end_t = float(until) if until is not None else min(total_n / SR, t + 3.0)
            rep = int(np.ceil(max(0.1, end_t - t) * SR / max(1, len(x))))
            x = np.tile(x, max(1, rep))
            x = x / (np.percentile(np.abs(x), 99.8) + 1e-9)
            t0 = t
        else:
            t0 = t - (int(np.argmax(np.abs(x))) / SR)
        max_len = len(x) if until is None else max(0, int((float(until) - t0) * SR))
        x = x[:max_len].copy()
        fade_n = min(len(x), int(0.12 * SR))
        if until is not None and fade_n > 0:
            x[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
        if is_bed and fade_n > 0:
            in_n = min(len(x), int(0.08 * SR))
            x[:in_n] *= np.linspace(0.0, 1.0, in_n)
        o = int(t0 * SR)
        if o < 0:
            x = x[-o:]
            o = 0
        fit = min(len(x), total_n - o)
        if fit > 0:
            fx[o:o + fit] += x[:fit] * v_peak * gain
        table_rows.append(f"| {t:.2f} | {p.name} | {gain:.2f} | {cue.get('shot', '')} | {cue.get('why', '')} |")

    # BGM layer with speech ducking
    bgm = np.zeros(total_n, dtype=np.float64)
    if args.bgm and args.bgm.exists():
        b_raw = decode_mono(args.bgm)
        b = np.tile(b_raw, int(np.ceil(total_n / max(1, len(b_raw)))))[:total_n]
        write_tmp(b)
        b_lufs, _ = measure_lufs(tmp_wav)
        env = np.sqrt(moving_avg(vo ** 2, int(0.05 * SR)))
        act = moving_avg(np.clip(env / (np.percentile(env, 95) + 1e-9), 0.0, 1.0), int(0.25 * SR))
        fade_sec = np.arange(total_n) / SR
        dur_s = total_n / SR
        mu = np.interp(fade_sec, [0.0, 1.0, max(1.0, dur_s - 2.0), max(1.1, dur_s)], [0.0, 1.0, 1.0, 0.0])
        bgm = b * (10.0 ** ((vo_lufs - args.bgm_under_db - b_lufs) / 20.0)) * (10.0 ** (-6.0 * act / 20.0)) * mu

    mixed = vo + fx + bgm
    gain_db, ceil_db = 0.0, PEAK_CEIL_DB
    best = None
    for _ in range(9):
        y = limit_peak(mixed * (10.0 ** (gain_db / 20.0)), 10.0 ** (ceil_db / 20.0))
        write_tmp(y)
        cur_i, cur_tp = measure_lufs(tmp_wav)
        if cur_tp <= -1.0 and (best is None or abs(cur_i - args.target_lufs) < best[0]):
            best = (abs(cur_i - args.target_lufs), y, cur_i, cur_tp)
        if abs(cur_i - args.target_lufs) < 0.15 and cur_tp <= -1.0:
            break
        ceil_db -= max(0.0, cur_tp + 1.0) + (0.1 if cur_tp > -1.0 else 0.0)
        gain_db += args.target_lufs - cur_i

    if best is None:
        best = (0.0, limit_peak(mixed, 10.0 ** (-1.5 / 20.0)), cur_i, cur_tp)

    _, final_y, out_i, out_tp = best
    write_stereo_wav16(args.out, final_y)
    tmp_wav.unlink(missing_ok=True)

    if table_rows:
        cue_md = args.out.parent / "cue_table.md"
        header = "| Time (s) | SFX | Gain | Shot | Why |\n|---|---|---|---|---|\n"
        cue_md.write_text(header + "\n".join(table_rows) + "\n", encoding="utf-8")

    print(f"MASTER {args.out}: voice={vo_lufs:.1f} LUFS | result={out_i:.2f} LUFS, peak={out_tp:.2f} dBTP | cues={len(table_rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
