# PROJECT SPEC — <NNN_Name>

Single source of truth para sa stage, approvals, facts, at task board ng episode na ito.

## Stage
`1 concept` → `2 sources + script` → `3 waiting for VO` → `4 VO aligned` → `5 shot + infographic plan (CP1)` → `6 assets + overlays (CP2)` → `7 storyboard` → `8 animate + audio` → `9 preview + QA (CP3)` → `10 final + delivery (CP4)`
**Now:** 1 concept
**Mode:** `story` (16:9 1920×1080 @ 30 fps, 10:00–12:30) *(or `explainer` / `short`)*
**Render Route:** Route A (2D/AI plates + layered rigs) *(or Route B Three.js / Route C Blender)*

## Approvals (User)
| Gate | Status | Date | File / Notes |
|---|---|---|---|
| Concept & mode | pending | | |
| Sources & math (`SOURCES.md`) | pending | | |
| Script (`script_check.py` PASS) | pending | | `MAIN/PRODUCTION/SCRIPT/<Name>_script.txt` |
| VO received (`vo_check.py` PASS) | pending | | `MAIN/PRODUCTION/VO/<file>` |
| Looks (characters, sets, overlays) | pending | | CP2 sheets |
| Storyboard | pending | | `5_renders/board/` |
| Preview | pending | | `5_renders/preview/` |
| Final render OK | pending | | |

## Approved Concept
- **Working Title:**
- **Logline:**
- **Central Question / Math:**
- **Protagonist + Dominant Color/Accessory:**
- **Skeptic + Concrete Bet/Stakes:**
- **3 Mystery Clues (planted early → revealed late):**
- **Signature Sound / Line:**
- **Real-world Fact vs. Fiction Plan:**

## Voice-over (fill after `vo_check.py`)
- File: · Codec: · Duration: · Sample rate / channels:
- Matches script word-for-word: yes / no *(if no, VO wins)*

## Task Board
| # | Task | Role | Status | Output | Notes |
|---|---|---|---|---|---|
| 1 | Research & `SOURCES.md` | Pre-production | Pending | `SOURCES.md` | |
| 2 | Script + `script_check.py` | Pre-production | Pending | `1_script/script.md` | |
| 3 | VO align + `vo_onsets.py` | Post-production | Pending | `2_audio/narration_words.json` | |
| 4 | Shot & infographic breakdown | Pre-production | Pending | `1_script/shot_breakdown.md` | |
| 5 | Characters + 2.5D sets + props | Assets | Pending | `3_assets/` | |
| 6 | Explainer PNG overlays | Assets | Pending | `3_assets/overlays/` | |
| 7 | Storyboard contact sheet | Animation | Pending | `5_renders/board/` | |
| 8 | Animation + whip-pans + overlays | Animation | Pending | `4_anim/` | |
| 9 | SFX + BGM `-16 LUFS` mix | Post-production | Pending | `2_audio/master_mix.wav` | |
| 10 | Preview + QA (`motion_check` + sheet) | Post-production | Pending | `5_renders/preview/` | |
| 11 | Final + Captions + Thumbnail + Deliver | Post-production | Pending | `MAIN/PRODUCTION/.FINAL OUTPUT/` | |
