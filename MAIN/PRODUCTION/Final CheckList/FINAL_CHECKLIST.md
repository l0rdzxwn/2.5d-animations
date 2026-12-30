# FINAL CHECKLIST — Authoritative Acceptance List (Part A)

Ang **Part A** ang huling batayan bago ma-deliver ang anumang episode. I-check lang ang sections para sa kasalukuyang checkpoint; sa CP4 (final delivery), **lahat** ay kailangang ✓.

## Stage Index
| Checkpoint | Sections to check |
|---|---|
| CP1 · Pre-production & VO | A1 (script/VO), A2, A4 |
| CP2 · Assets & Overlays | A1 (paths/credits), A5, A6 |
| CP3 · Animation, Audio & Preview | A2, A3, A5, A6, A7, A8 |
| CP4 · Final & Delivery | All sections (A1–A9) |

### A1. Files, Paths & Hygiene
- [ ] Walang hard-coded user paths sa bagong scripts (`PIPELINE/paths.py` lang).
- [ ] Script `.txt` nasa `MAIN/PRODUCTION/SCRIPT/` bago mag-record; ilipat sa `USED SCRIPT/` kapag tapos.
- [ ] VO nasa `MAIN/PRODUCTION/VO/`; ilipat sa `USED VO/` kapag tapos.
- [ ] Final MP4 nasa `MAIN/PRODUCTION/.FINAL OUTPUT/`.
- [ ] Lahat ng CC-BY / external assets naka-credit sa `VIDEOS/NNN_Name/CREDITS.md`.

### A2. Timing & Word Sync
- [ ] `vo_check.py` → `PASS`.
- [ ] `align_words.py --language tl` na-run sa totoong VO → `2_audio/narration_words.json`.
- [ ] `vo_onsets.py <vo> <words.json> --fix` na-run bago mag-time ng cuts/overlays (M01).
- [ ] Tugma ang transcript sa script; kung magkaiba, **VO ang nasusunod**.
- [ ] Lahat ng cuts, expression swaps, callout pops, at SFX hits tumatama sa key words.
- [ ] Eksaktong natatapos ang video sa huling linya/tease (walang mahabang dead tail).

### A3. Format & Export
- [ ] `story`/`explainer`: `1920×1080` (16:9), `30 fps`, H.264 `yuv420p` BT.709. (`short`: `1080×1920`, 9:16.)
- [ ] Audio AAC 48 kHz stereo.
- [ ] Walang dropped frames, corrupted headers, o unintended black frames (`motion_check.py`).

### A4. Story, Facts & Citations
- [ ] Sumusunod sa `DOCS/03_STORY_BLUEPRINT.md` (mode target length & beats).
- [ ] `script_check.py --mode <mode>` → `PASS`.
- [ ] Walang filler opener; mabilis ang hook sa unang 10 s.
- [ ] Lahat ng real-world prices, fares, wages, at laws (RA) verified at nakalista sa `SOURCES.md` (may link + date).
- [ ] Malinaw ang **fact vs. fiction disclaimer** kung fictional ang characters.
- [ ] May natural mid-roll/ending CTA at comment prompt.

### A5. Visual Look & Hybrid 2.5D Consistency
- [ ] Consistent thick black outline weight at proportions ng 2D characters.
- [ ] Authentic Pinoy environment details at may texture/shading (walang plain dead flat CG, M05).
- [ ] Color progression sumusunod sa story mood (Day/Warm → Night/Cool → Payoff/Gold).
- [ ] Walang clipping, floating props, cut-off heads, o typo sa signage (`BAKERY`, Tagalog labels).
- [ ] Held props naka-parent sa hand/body space (M03).

### A6. Infographics & Captions
- [ ] Lahat ng peso numbers sa overlays tugma sa VO at `SOURCES.md`.
- [ ] Yellow pin callouts may anchor dot na nakaturo eksakto sa tamang prop/character.
- [ ] Walang overlay o mukha na natatakpan ng captions (lower 18% safe zone) o top headers (upper 15%).
- [ ] Captions: ALL CAPS, `Poppins ExtraBold`, white fill, black stroke, hard shadow, yellow number accents (`--accent-numbers`), readable sa phone size.

### A7. Animation, Pacing & QA
- [ ] Storyboard sheet na-approve bago ang full animation.
- [ ] Bagong visual beat bawat **2–5 seconds** (walang accidental frozen frame > 5 s).
- [ ] Multi-frame strip inspection via `contact_sheet.py` sa moving/transition/prop-handoff shots (M04).
- [ ] `motion_check.py` ni-review at walang unexplained flags.

### A8. Audio & Loudness
- [ ] Voice levelled muna bago i-mix ang music/SFX (M02).
- [ ] Integrated loudness **`-16.0 LUFS` (±0.5)**, true peak **`≤ -1.0 dBTP`**.
- [ ] BGM naka-duck kapag may narration; malinaw ang Tagalog words sa phone speaker.
- [ ] Scene-bound ambience/SFX may fade-out sa cut.

### A9. Packaging & Delivery
- [ ] Thumbnail `1280×720` (white-outlined 2D shock close-up + hero prop + 2–4 word yellow/white hook), verified readable sa `168×94 px`.
- [ ] Description includes: hook summary + fiction/fact disclaimer + `SOURCES.md` + `CREDITS.md`.
- [ ] User gave explicit final approval before delivery.
- [ ] Cleanup done (`DOCS/07_PROJECT_STATE.md` + `DOCS/09_ASSET_LIBRARY.md` updated).
