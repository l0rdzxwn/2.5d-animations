# 01 RULES — Standing Production Rules

Authority: ang pinakabagong explicit instruction ng user ang nangunguna. Kung may conflict sa quality standard, `MAIN/PRODUCTION/Final CheckList/FINAL_CHECKLIST.md` Part A ang authoritative acceptance list.

## 1. Working Style & Communication
1. Maging direct at practical. Huwag mag-schedule ng check-ins habang naghihintay ng VO o render.
2. Magtanong lang kapag may totoong creative o technical decision; otherwise piliin ang sensible default at sabihin ito.
3. I-log ang material decisions sa `CHANGELOG.md` (append-only) at ang verified mistakes sa `DOCS/08_MISTAKE_LOG.md`.
4. **Update the owning source only** (status → `PROJECT_SPEC.md` + `07_PROJECT_STATE.md`, visual rules → `04_STYLE_STANDARD.md`, reusable assets → `09_ASSET_LIBRARY.md`).

## 2. Files, Folders & Portability
1. **Never hard-code paths.** Lahat ng Python/Node scripts ay kumukuha ng paths mula sa `PIPELINE/paths.py` (o `local_config.json` para sa machine-specific tool paths).
2. **One folder per episode:** `VIDEOS/NNN_Name/`. Shared tools nasa `PIPELINE/`; reusable assets at inbox/outbox nasa `MAIN/`.
3. **Standard file flow:**
   - Script `.txt`: `MAIN/PRODUCTION/SCRIPT/` → pagkatapos gamitin: `SCRIPT/USED SCRIPT/`
   - Voice-over: `MAIN/PRODUCTION/VO/` → pagkatapos gamitin: `VO/USED VO/`
   - Final MP4: `MAIN/PRODUCTION/.FINAL OUTPUT/`
4. **Every scene/overlay/mix edit is reproducible** (saved script o project preset JSON, hindi lang manual one-off click na hindi mabalikan).
5. Walang API keys, tokens, passwords, o personal data sa git-tracked files.

## 3. Originality, Ethics & Licensing
1. **Copy the form, never the content.** Puwedeng gayahin ang format, rhythm, hybrid 2.5D style, at infographic pattern ng *Filipinoy Story* — pero **hindi** ang kanilang eksaktong kwento, character designs, dialogue, o branding.
2. **Fact vs. Fiction disclaimer:** Kapag gumamit ng kathang-isip na pamilya/driver/tindera para ipaliwanag ang totoong economics, malinaw itong nakalagay sa `SOURCES.md` at sa YouTube description (*"Kathang-isip ang mga tauhan; totoo ang mga datos at batas na nakalista."*).
3. **Cite real sources:** Lahat ng presyo, pamasahe, batas (RA), kita, at statistics ay dapat may link at date sa `SOURCES.md` bago i-lock ang script.
4. **Asset/Audio licensing:** Gumamit lang ng sariling gawa, CC0, CC-BY (credited sa `CREDITS.md`), o royalty-free / commercially licensed assets (walang NC/ND, walang ripped BGM/SFX).
5. Iwasan ang real brand logos sa clothes at props maliban kung news/historical commentary na malinaw ang context (at kahit doon, mas safe ang genericized Pinoy signage).

## 4. Story & Script
1. Natural na **conversational Tagalog / Taglish** — hindi stiff textbook Filipino, hindi rin sobrang slang na mahirap intindihin ng buong pamilya.
2. **No filler openers:** Magsimula agad sa aksyon o concrete number/stakes (hal. *"Iniwan niya ang tricycle para sa..."*), huwag *"Alam niyo ba mga kaibigan..."* o *"Sa video na ito pag-uusapan natin..."*.
3. **Modes & length** (tingnan `DOCS/03_STORY_BLUEPRINT.md`):
   - `story`: **10:00–12:30** (aim ~11:15, ~1,500–2,000 words @ ~2.45 w/s Tagalog narration)
   - `explainer`: **3:00–5:30** (aim ~4:15, ~480–850 words)
   - `short`: **1:00–2:00** (aim ~1:30, ~140–300 words)
4. Bawat `story` script ay dapat may `[HOOK]`, `[CLUE: ...]`, `[SIGNATURE: ...]`, `[MATH: ...]`, `[SOURCE: ...]`, at `[CTA]` planning tags (hindi binabasa sa VO).

## 5. Format, Timing & Captions
1. **Landscape default (`story` / `explainer`):** `1920×1080` (16:9), **30 fps**, H.264 `yuv420p` BT.709. (`short`: `1080×1920` 9:16, 30 fps.)
2. **Word-locked timing:** Patakbuhin ang `align_words.py --language tl` + `vo_onsets.py --fix` sa bawat bagong VO o edit.
3. **The VO wins:** Kapag may pinagkaiba ang binasang VO sa script, i-adjust ang script/captions/cuts para tugma sa totoong VO.
4. **Cuts & pops on words:** Lahat ng cuts, expression swaps, callout pops, notebook reveals, at SFX hits ay tumatama sa word timestamp (lead animations slightly para mag-peak/arrive **sa mismong keyword**).
5. **Captions:** ALL CAPS, bold sans-serif (`Poppins ExtraBold`), white fill, thick black outline, hard black drop shadow, lower-third (~84% height sa 16:9; ~71% sa 9:16). Optional yellow highlight sa peso amounts (`₱`) at key numbers. Walang animated bounce/fade bloat — crisp hard swap.

## 6. Visuals, Characters & Overlays
1. **Hybrid 2.5D consistency:** Thick-outlined flat 2D characters + matte/low-poly diorama backgrounds; iisang outline weight ratio at lighting logic sa buong episode.
2. **Safe framing:** Walang mukhang natatakpan ng captions (lower 18% malinaw) o ng top formula headers (upper 16% malinaw kapag may header).
3. **Prop/layer parenting:** Ang hawak na bagay (barya, notebook, basahan, tasa) ay naka-parent sa character's hand/body space — hindi floating world coordinates.
4. **No plain flat dead CG:** Lagyan ng texture/subtle shading/paper grain/vignette o authentic Pinoy details (kalawang, signage, halaman, ilaw) para mukhang handcrafted diorama.
5. **No visual anomalies:** I-check ang contact sheet para sa clipping, floating props, cut-off heads, empty texture slots, maling signage spelling (e.g. `BAKERY`, `BAWAL SUMABIT`, Tagalog labels), at number mismatches (`₱14` sa VO vs overlay!).

## 7. Audio & Loudness
1. **VO gate:** Human-recorded VO ang default sa `MAIN/PRODUCTION/VO/` (hindi automatic AI voice unless explicitly requested ng user).
2. **Level the voice first**, bago i-mix ang music at SFX.
3. **Target master loudness:** **`-16.0 LUFS` integrated**, true peak **`≤ -1.0 dBTP`** (YouTube/mobile friendly; learned from `boon-shorts` B497).
4. **SFX & BGM balance:** SFX + BGM ay ~14–19 dB sa ilalim ng voice (duck BGM ~6 dB kapag may narration). May light transition/whoosh sa major cuts, coin/paper/click foley sa math/notebook beats, at subtle ambience sa Pinoy scenes.
5. **Stop scene-bound audio at the cut** (with ~0.12 s fade-out) para hindi tumawid sa maling eksena.

## 8. QA, Rendering & Safety
1. **Storyboard sheet muna** bago i-animate ang buong episode.
2. **Preview bago final:** Huwag mag-final render nang walang explicit OK ng user.
3. **Preflight first:** Patakbuhin ang `render_preflight.py` (RAM, disk space, FFmpeg) bago anumang mahabang render.
4. **Never rely on 1 still per shot:** Para sa moving shots, props changing hands, at transitions, suriin ang multi-frame strip via `contact_sheet.py` + `motion_check.py`.
