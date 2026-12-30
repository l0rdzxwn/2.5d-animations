# 06 ROLES & CHECKPOINTS

Adopted from `boon-shorts` (B91 + B396): may **4 clear roles** para malinaw ang checklists, pero **solo-director mode by default** (isang AI/session ang gumagawa nang sunod-sunod nang hindi nagpapakalat ng redundant subagents, maliban kung explicitly hiningi ng user).

## The 4 Roles (Checklists)
| Role | Saklaw | Primary Outputs |
|---|---|---|
| **Pre-production** | Topic, reuse check, fact-checking, script, shot breakdown, infographic plan | `SOURCES.md`, `script.md`, `titles.txt`, `shot_breakdown.md`, `scene_specs.md`, `shots_timing.json` |
| **Assets & Overlays** | 2D character sheets + expressions, 2.5D sets/plates, hero props, explainer PNG overlays, credits | `3_assets/*`, `CREDITS.md`, look sheets |
| **Animation & Audio** | Storyboard sheet, shot animation/compositing, whip-pans, SFX cue sheet, `-16 LUFS` master mix | `5_renders/board/`, `4_anim/*`, `2_audio/master_mix.wav`, `cue_table.md` |
| **Post-production & QC** | Preflight, `motion_check`, `contact_sheet`, preview/final render, captions, thumbnail, delivery & cleanup | `5_renders/preview/`, `5_renders/final/`, `.FINAL OUTPUT/` |

## The 4 Formal Checkpoints
| CP | Stage | Checklist (`FINAL_CHECKLIST.md`) | Required Evidence |
|---|---|---|---|
| **CP1** | Pre-production | A1 (script), A2 (VO aligned + onsets), A4 (story + facts + tags) | `SOURCES.md`, `script_check` PASS, `vo_check` PASS, `shot_breakdown.md`, **User OK** |
| **CP2** | Assets & Overlays | A1 (paths + credits), A5 (hybrid 2.5D + consistency + Pinoy details), A6 (overlays) | Character/set sheets + generated overlay PNG samples, **User OK on looks** |
| **CP3** | Animation + Audio + Preview | A2, A3, A7 (pacing, contacts, no anomalies), A8 (audio `-16 LUFS`) | Storyboard sheet + `motion_check` output + `contact_sheet` PNG + preview MP4 + **User review** |
| **CP4** | Final + Delivery | All Part A items | `ffprobe` summary, final contact sheet, thumbnail @ 168×94 test, description disclaimer + sources, files moved to `USED` & `.FINAL OUTPUT` |

## Revision Loop Rule
- Kapag may review notes ang user (`NOTES/Preview notes.md` o chat timestamps):
  1. I-run ang `py PIPELINE\scripts\t2shot.py <timestamps>`
  2. Ayusin **lang** ang affected shots (huwag sirain ang approved shots!)
  3. Gumawa ng bagong `contact_sheet` + `motion_check` para sa binagong shots (Mini CP3)
  4. **Max 2 revision rounds** per batch bago mag-check-in sa user para sa design decision.
