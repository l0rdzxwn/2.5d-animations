# PROJECT SPEC — 001_Tricycle_15_Peso_Fare

Single source of truth para sa stage, approvals, facts, at task board ng episode na ito.

## Stage
`1 concept` → `2 sources + script` → `3 waiting for VO` → `4 VO aligned` → `5 shot + infographic plan (CP1)` → `6 assets + overlays (CP2)` → `7 storyboard` → `8 animate + audio` → `9 preview + QA (CP3)` → `10 final + delivery (CP4)`
**Now:** 2 sources + script (awaiting user review & VO)
**Mode:** `explainer` (1920×1080 @ 30 fps, 3:00–5:30)
**Render Route:** Route A (2D/AI plates + layered PNG character rigs + `overlay_gen.py`)

## Approvals (User)
| Gate | Status | Date | File / Notes |
|---|---|---|---|
| Concept & mode | auto-picked for test output (`explainer`, Route A) | 2026-12-30 | User asked agent to decide so they can preview output first |
| Sources & math (`SOURCES.md`) | drafted | 2026-12-30 | Verified RA 7160, RA 11314, RA 9994, RA 7277, boundary/net ranges |
| Script (`script_check.py` PASS) | PASS (pending user review) | 2026-12-30 | `MAIN/PRODUCTION/SCRIPT/Tricycle_15_Peso_Fare_script.txt` |
| VO received (`vo_check.py` PASS) | pending | | `MAIN/PRODUCTION/VO/<file>` |
| Looks (characters, sets, overlays) | pending | | CP2 sheets |
| Storyboard | pending | | `5_renders/board/` |
| Preview | pending | | `5_renders/preview/` |
| Final render OK | pending | | |

## Approved Concept
- **Working Title:** Paano Nabubuhay ang Tricycle Driver sa ₱15 na Pamasahe?
- **Logline:** Sa isang tingin, parang simple lang ang ₱15 na sakay — pero bago pa kumita ng ₱1 si Mang Berting, ₱440 na agad ang utang niya sa araw na iyon.
- **Central Question / Math:** Magkano talaga ang naiuuwi ng isang tricycle driver sa 12 oras na biyahe kapag ibinawas na ang boundary, gasolina, at 20% discount?
- **Protagonist + Dominant Color/Accessory:** Mang Berting — mustard yellow baseball cap, faded teal vest, towel sa balikat.
- **Signature Sound / Line:** *put-put-put* ng makina + kalansing ng barya sa maliit na lata ("Bawal sumabit, isa-isa lang!").
- **Real-world Fact vs. Fiction Plan:** Illustrative day ni Mang Berting (fiction) paired with real Philippine laws (RA 7160, RA 11314, RA 9994, RA 7277) and published LGU/boundary/net ranges.

## Voice-over (fill after `vo_check.py`)
- File: · Codec: · Duration: · Sample rate / channels:
- Matches script word-for-word: yes / no *(if no, VO wins)*

## Task Board
| # | Task | Role | Status | Output | Notes |
|---|---|---|---|---|---|
| 1 | Research & `SOURCES.md` | Pre-production | Done | `SOURCES.md` | Laws + ranges verified |
| 2 | Script + `script_check.py` | Pre-production | Done | `1_script/script.md` | Waiting user approval |
| 3 | VO align + `vo_onsets.py` | Post-production | Pending | `2_audio/narration_words.json` | |
| 4 | Shot & infographic breakdown | Pre-production | Pending | `1_script/shot_breakdown.md` | |
| 5 | Characters + 2.5D sets + props | Assets | Pending | `3_assets/` | |
| 6 | Explainer PNG overlays | Assets | Pending | `3_assets/overlays/` | |
| 7 | Storyboard contact sheet | Animation | Pending | `5_renders/board/` | |
| 8 | Animation + whip-pans + overlays | Animation | Pending | `4_anim/` | |
| 9 | SFX + BGM `-16 LUFS` mix | Post-production | Pending | `2_audio/master_mix.wav` | |
| 10 | Preview + QA (`motion_check` + sheet) | Post-production | Pending | `5_renders/preview/` | |
| 11 | Final + Captions + Thumbnail + Deliver | Post-production | Pending | `MAIN/PRODUCTION/.FINAL OUTPUT/` | |
