# TASK ROUTER — Read Only What This Task Needs

Pattern borrowed from `boon-shorts` (B229): bago magsimula, hanapin ang task heading at basahin **lang** ang nakalista sa **Read**. Huwag buksan ang buong logs, archives, media, o ibang video folders kung hindi kailangan.

**Never read by default:** `CHANGELOG.md` (search only), `08_MISTAKE_LOG.md` (search keyword only), `narration_words.json`, large PNG/MP4 renders, or `boon-shorts/` reference clone.

### 1. Project status / next action
- Read: `DOCS/07_PROJECT_STATE.md` (Current Status) · active video `PROJECT_SPEC.md` (Stage + relevant board rows)
- Gate: kapag malinaw ang request ng user, ituloy agad nang hindi na paulit-ulit nagtatanong.

### 2. New episode / concept pitch
- Read: `DOCS/03_STORY_BLUEPRINT.md` · `DOCS/09_ASSET_LIBRARY.md` · `NOTES/Ideas.md` (kung nabanggit)
- Run: `py PIPELINE\scripts\new_video.py "<Name>"` (creates `VIDEOS/NNN_Name/` and sets `ACTIVE_VIDEO.txt`)
- Gate: **User approves concept** (at mode: `story` / `explainer` / `short`) bago ang research/script.

### 3. Fact-checking & script writing
- Read: `DOCS/03_STORY_BLUEPRINT.md` · `MAIN/PRODUCTION/Final CheckList/FINAL_CHECKLIST.md` (A4) · active `PROJECT_SPEC.md` Approved concept
- Output: `VIDEOS/NNN_Name/SOURCES.md` + `MAIN/PRODUCTION/SCRIPT/<Name>_script.txt` + `VIDEOS/NNN_Name/1_script/script.md`
- Run: `py PIPELINE\scripts\script_check.py --mode <mode>` → `PASS`
- Gate: **User approves script** bago mag-record ng VO / assets.

### 4. Voice-over gate & word timing
- Read: `DOCS/02_PIPELINE_WORKFLOW.md` (steps 3–5) · `FINAL_CHECKLIST.md` (A2)
- Run: `py PIPELINE\scripts\vo_check.py --mode <mode>` → `align_words.py --language tl --model medium` → `vo_onsets.py <vo> <words.json> --fix`
- Gate: **VO wins over script** kapag may kaibahan. I-update ang script/captions mula sa actual transcript.

### 5. Shot breakdown & infographic plan (CP1)
- Read: `DOCS/04_STYLE_STANDARD.md` (§4 infographics) · `DOCS/05_CRAFT_GUIDE.md` (§2 pacing) · `1_script/script.md`
- Output: `1_script/shot_breakdown.md` + `1_script/scene_specs.md` + `4_anim/shots_timing.json`
- Gate: **CP1 passed** — bawat sentence may visual beat, expression cue, at infographic cue kung may numero/konsepto.

### 6. Characters, 2.5D sets, props & overlays (CP2)
- Read: `DOCS/04_STYLE_STANDARD.md` · `DOCS/09_ASSET_LIBRARY.md` · active `1_script/scene_specs.md`
- Run: `py PIPELINE\scripts\overlay_gen.py ...` para sa formula/definition/callout/notebook PNGs
- Gate: **CP2 passed** — reuse first, consistent character proportions & outfits, verified licenses in `CREDITS.md`, approved look sheets.

### 7. Storyboard, animation & compositing (CP3)
- Read: `DOCS/05_CRAFT_GUIDE.md` · `1_script/shot_breakdown.md` (target shots only) · keyword grep sa `DOCS/08_MISTAKE_LOG.md`
- Build: storyboard sheet muna → animate/composite gamit ang napiling Route (A/B/C) → whip-pans, camera moves, expression swaps, overlay pops
- Gate: Lahat ng props/overlays naka-lock sa tamang layer/space; cuts at reactions sa eksaktong word timestamps.

### 8. Audio, SFX & `-16 LUFS` mix
- Read: `DOCS/05_CRAFT_GUIDE.md` (§5 Audio) · `DOCS/01_RULES.md` (§7)
- Run: `py PIPELINE\scripts\sfx_mix.py` → check `cue_table.md` + measured LUFS/dBTP
- Gate: Voice malinaw sa ibabaw ng music/SFX, walang biglang volume spike, `-16 LUFS` / `≤ -1.0 dBTP`.

### 9. Preview, QA, final render & delivery (CP4)
- Read: `DOCS/02_PIPELINE_WORKFLOW.md` (steps 10–14) · `FINAL_CHECKLIST.md` (all Part A)
- Run: `render_preflight.py` → render preview → `motion_check.py` → `contact_sheet.py` → user OK → final render → `captions.py` → move to `.FINAL OUTPUT` / `USED VO` / `USED SCRIPT`
- Gate: **No final render without user's OK**. Verify `ffprobe` + contact sheet + description disclaimer + `SOURCES.md` citations.

### 10. Fixing notes from preview review
- Read: `NOTES/Preview notes.md` (kung mayroon) · matching `shot_breakdown.md` rows
- Run: `py PIPELINE\scripts\t2shot.py <times>` → fix only affected shots → re-run `motion_check.py` + `contact_sheet.py` on changed shots → mini CP3
