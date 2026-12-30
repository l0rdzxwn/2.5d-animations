# 02 PIPELINE WORKFLOW — Step-by-Step Production

Step-by-step flow mula idea hanggang upload. Lahat ng paths ay galing sa `PIPELINE/paths.py`.

Short names: `R` = project root (`d:\2DANIM`), `P` = `R\PIPELINE`, `V` = `R\VIDEOS\NNN_Name`, `M` = `R\MAIN`.

## End-to-End Steps
| # | Step | Input → Output | Tool / Command | Gate / Owner |
|---|---|---|---|---|
| 0 | **Concept & Mode** | Topic ideas + asset reuse check → approved concept (`story` / `explainer` / `short`) | Discuss + check `DOCS/09_ASSET_LIBRARY.md` | **User approves concept** |
| 0b | **Create Episode Folder** | Template → `V\` + updates `P\ACTIVE_VIDEO.txt` | `py P\scripts\new_video.py "<Name>"` | Director |
| 1 | **Research & Fact Sheet** | News, laws (RA), real prices/fares → `V\SOURCES.md` | Web research + verify numbers | Numbers locked bago script |
| 2 | **Script Writing** | Concept + `SOURCES.md` → `M\PRODUCTION\SCRIPT\<Name>_script.txt` + `V\1_script\script.md` + `titles.txt` | `DOCS/03_STORY_BLUEPRINT.md` · `py P\scripts\script_check.py --mode <mode>` → `PASS` | **User approves script** |
| 3 | **VO Gate** | User records VO → `M\PRODUCTION\VO\*.mp3/.wav` → checked | `py P\scripts\vo_check.py --mode <mode>` → `PASS` | **User VO** (never fake) |
| 4 | **Word Alignment + Onsets** | Copy VO to `V\2_audio\narration.<ext>` → `narration_words.json` | `py P\scripts\align_words.py --language tl --model medium` → `vo_onsets.py <vo> <words.json> --fix` | **VO wins over script** |
| 5 | **Shot & Infographic Plan** | Script + word times → `V\1_script\shot_breakdown.md`, `scene_specs.md`, `V\4_anim\shots_timing.json` | Map every sentence → shot, framing, expression, overlay, SFX cue | **CP1** (User OK) |
| 6 | **Characters, Sets & Props** | `scene_specs.md` → `V\3_assets\characters\`, `sets\`, `props\`, `CREDITS.md` | Reuse muna sa `MAIN\ASSETS\`; build/generate lang ang bago | **User approves looks** |
| 7 | **Explainer Overlays** | Numbers/terms/ledgers in shot list → crisp RGBA PNGs in `V\3_assets\overlays\` | `py P\scripts\overlay_gen.py ...` (batch JSON or single CLI) | **CP2** |
| 8 | **Storyboard Contact Sheet** | Real backgrounds + character placements + overlays (start/key frames) → `V\5_renders\board\` | `py P\scripts\contact_sheet.py <dir> --out board_sheet.png` | Show user before heavy anim |
| 9 | **Animate & Composite** | `shots_timing.json` + assets + overlays → shot clips (`V\4_anim\shots\`) → draft picture MP4 | Route A (2D plates + FFmpeg/CapCut/AE), Route B (Three.js), or Route C (Blender) — see `05_CRAFT_GUIDE.md` | Motion & cuts locked to words |
| 10 | **Audio, SFX & Mastering** | `V\2_audio\narration.*` + `cues.json` + `BGM` + `SFX` → `V\2_audio\master_mix.wav` + `cue_table.md` | `py P\scripts\sfx_mix.py --vo ... --cues ... --bgm ... --out ...` | `-16 LUFS`, `≤ -1.0 dBTP` |
| 11 | **Preview + Automated QA** | Draft picture + `master_mix.wav` → `V\5_renders\preview\preview_v1.mp4` | `render_preflight.py` → `motion_check.py` → `contact_sheet.py` | **CP3** · **User reviews preview** |
| 12 | **Fix Loop** | User timestamps (`1:23`, `4:05-4:10`) → exact shots | `py P\scripts\t2shot.py 1:23 4:05-4:10` → fix only affected shots → re-QA | Mini CP3 (max 2 rounds) |
| 13 | **Final Render + Captions** | Approved preview → full 1080p clean master → burned-in captions → `V\5_renders\final\<Name>_FINAL.mp4` | `py P\scripts\captions.py clean.mp4 final.mp4 --words ... --accent-numbers` | **User OK for final** |
| 14 | **Thumbnail + Delivery** | Thumbnail (`04_STYLE_STANDARD.md` §6) + Description (disclaimer + `SOURCES.md` + `CREDITS.md`) + move files | Copy final → `M\PRODUCTION\.FINAL OUTPUT\`; VO → `USED VO`; script → `USED SCRIPT`; `ffprobe` + contact sheet | **CP4** |
| 15 | **Post-mortem & Cleanup** | Update `07_PROJECT_STATE.md`, `08_MISTAKE_LOG.md`, `09_ASSET_LIBRARY.md`, promote reusable assets | Delete clearly junk temp files (ask user if unsure) | Director |

## Word-to-Frame formula (30 fps default)
```python
frame = round(word_start_seconds * 30) + 1
```
*(Para sa 60 fps vertical/smooth cut, palitan lang ng `60` — `paths.py` handles `FPS` per preset.)*

## Reusing across episodes
- **Shared (improve once):** `PIPELINE/scripts/*`, `MAIN/ASSETS/CHARACTERS` (recurring hosts/archetypes like Nanay, Lola, Driver, Tinderang Aling...), `MAIN/ASSETS/SETS` (sari-sari store, jeepney interior, Pinoy street, wooden dining table, clinic), `MAIN/ASSETS/OVERLAYS`, `MAIN/ASSETS/SFX`, `MAIN/ASSETS/BGM`.
- **New per episode:** `VIDEOS/NNN_Name/` (topic research, script, VO, hero props, episode-specific characters/overlays, renders).
