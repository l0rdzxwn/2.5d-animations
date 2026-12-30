# 08 MISTAKE LOG

Never delete lessons — add new evidence when a mistake repeats. Pre-seeded with cross-project lessons verified from `boon-shorts` so you don't repeat them in episode 1.

Format: `ID | Date | Video/CP | Area | What happened | Cause | Prevention rule | Verified`

- **M01 | 2026-12-30 | Seeded (from boon-shorts B474) | Audio/Timing** | Whisper word timestamps land late on sound words and words after pauses. | ASR silence padding before onset. | Always run `vo_onsets.py <vo> <words.json> --fix` right after `align_words.py` before timing cuts or overlays. | Seeded
- **M02 | 2026-12-30 | Seeded (from boon-shorts B497) | Audio/Mix** | Integrated `-10 LUFS` mix felt too loud, and raw VO sentence starts jumped 4–7 dB. | Unlevelled narrator dynamics + aggressive loudness target. | Level VO first (`sfx_mix.py` `level()`), target **`-16.0 LUFS`** / `≤ -1.0 dBTP`, check peak spikes before delivery. | Seeded
- **M03 | 2026-12-30 | Seeded (from boon-shorts M60) | Animation** | Held prop clipped through character's body while turning. | Prop animated in world space instead of holder's local body/hand space. | Parent held props (coins, notebook, mug, brush) inside the character's local group/rig. | Seeded
- **M04 | 2026-12-30 | Seeded (from boon-shorts M59/M60) | QA** | Single still per shot missed mid-motion clipping, pop-ins, and frozen holds. | Insufficient frame sampling during QA. | Always run `motion_check.py` and inspect multi-frame strips via `contact_sheet.py` for motion/transitions/hand-offs. | Seeded
- **M05 | 2026-12-30 | Seeded (from boon-shorts B242) | Assets** | Plain flat CG surfaces looked cheap and unfinished. | Missing texture, bevel, edge wear, or lighting falloff. | Add subtle grain/weathering/ambient occlusion and authentic Pinoy props/signage to every set. | Seeded
- **M06 | 2026-12-30 | Seeded (from boon-shorts B260) | Portability** | Hard-coded user paths broke scripts on other machines/folders. | Absolute paths embedded inside scripts. | Always import paths from `PIPELINE/paths.py`. | Seeded
- **M07 | 2026-12-30 | Seeded (from boon-shorts M64/M65) | Render** | Long renders started with low RAM crashed or stalled the PC. | No preflight check before launching render. | Run `render_preflight.py` before every heavy encode/render; free RAM ≥ 3 GB recommended. | Seeded
