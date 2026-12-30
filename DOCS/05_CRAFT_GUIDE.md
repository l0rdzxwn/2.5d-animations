# 05 CRAFT GUIDE — Practical Build Routes, Motion & Audio

Paano aktwal na buuin ang hybrid 2.5D videos sa `d:\2DANIM` (nang hindi nakatali sa isang app lang).

## 1. Choose Your Visual Assembly Route
Puwede kang pumili ng **isang** route o mag-mix per episode:

### Route A — Fastest / Zero-3D-Rigging (Recommended para sa Pilot & Daily Upload)
- **Backgrounds & diorama plates:** Stylized matte/low-poly 2.5D environment images (hand-painted, Stock/CC0, o AI-generated still plates per camera angle).
- **Characters:** Transparent RGBA PNG rigs (head + body + arms + **10+ expression swap layers** na gawa sa Illustrator / Inkscape / Krita / Canva / AI-assisted clean-up).
- **Animation & compositing:** Layered compositing + Ken Burns push/pan + expression swaps + `overlay_gen.py` callouts + whip-pan blur transitions sa **CapCut / DaVinci Resolve / After Effects / Remotion / Python+FFmpeg**!
- *Bakit maganda:* Sobrang bilis matapos ang 10–12 min episode; mababa ang RAM/GPU demand; madaling i-update ang isang shot.

### Route B — Code-Driven 2.5D Web Diorama (Node v24 installed!)
- **Sets & vehicles:** Low-poly stylized **Three.js / WebGL** scenes (jeepney, sari-sari street, dining room, clinic).
- **Characters:** Flat 2D sprite planes na may thick outline, naka-lock sa camera facing angle, expression textures nagpapalit per word timestamp.
- **Render:** Headless capture ng exact frame timestamps + FFmpeg encode + `overlay_gen.py` + `captions.py`.
- *Bakit maganda:* Tunay na 3D camera parallax, consistent lighting shifts (golden → blue night), reusable sets across dozens of episodes! (Pareho sa ginamit ng `boon-shorts` sa `005_Nike_Story/3_assets/nike_threejs`!)

### Route C — Blender 2.5D (Optional, kapag may Blender installed)
- **Sets:** Low-poly diorama + AO + matte shaders (EEVEE).
- **Characters:** Image-as-Planes 2D rigs o Grease Pencil characters.
- *Note:* Sa kasalukuyan, walang Blender sa default `C:\Program Files\Blender Foundation\` sa PC na ito — gamitin lang kung gusto mo i-install at mag-switch dito.

## 2. Camera Rhythm, Cuts & Transitions
- **Visual beat frequency:** Magkaroon ng bagong visual beat (**hard cut, camera zoom shift, expression swap, overlay pop, o prop insert**) bawat **2–5 seconds**. Walang dead static frame nang > 5 s (`motion_check.py` checks this!).
- **Shot variety cycle:**
  1. Wide establishing (Pinoy neighborhood / interior)
  2. Medium character shot (with dialogue or reaction)
  3. Extreme close-up (ECU) prop insert (barya, notebook, gulong, sign, gasgas)
  4. High-angle / top-down (mesa, bills/coins, kalye fork)
- **Ken Burns / gentle drift:** Slow push-in (`100% → 108%` over 3–4 s) sa emotional lines; slow pull-out sa scale/isolation lines.
- **Whip-pan transition:** Strong horizontal directional motion blur (`0.18–0.28 s` + `whoosh` SFX) kapag lumilipat ng lokasyon o time-skip!
- **No accidental jitter/shake:** Keep camera steady unless intentional impact/engine rumble.

## 3. Character Acting Without Heavy Lip-Sync
- Hindi mo kailangan ng frame-by-frame phoneme lip-sync para maging expressive:
  - **Reaction-first swaps:** Palitan ang `face` PNG eksakto sa **story emotion word** (e.g., `neutral` → `shocked` sa *"lugi!"*, `worried` → `determined` sa *"tara"*).
  - **Blinks:** Maikling closed-eye swap (`0.12 s`) bawat 2.5–4 s para mukhang buhay.
  - **Subtle bob / squash:** 1–3% vertical squash-stretch o micro-tilt kapag nagsasalita/tumatawa/nagugulat.
  - **Hand-parented props:** Laging ilagay ang hawak na object sa *child layer / local coordinate* ng character group (`hand/body space`), para kapag gumalaw o humarap ang character, sumasabay ang prop nang hindi tumatagos sa katawan (lesson from `boon-shorts` M60!).

## 4. Explainer Overlays Timing Rules
- **Lead-in pop:** Mag-pop o slide-in ang `callout` / `header` / `defbar` nang `0.10 s` **bago** o **eksakto** sa key spoken number/term, at hawakan nang sapat (minimum `1.8 s` para mabasa).
- **Leader pin placement:** Siguraduhing hindi nakalutang sa hangin ang circular pin — ituro eksakto sa pisngi/upuan/barya/gulong na tinutukoy!
- **Notebook insert:** Pumapasok na may `paper` / `page` SFX; bawat bagong row ay lumalabas nang sunod-sunod habang binibigkas ng narrator (`pencil` / `pen_click` SFX), hindi biglang wall of text.

## 5. Audio Production & Mastering (`PIPELINE/scripts/sfx_mix.py`)
Adopted directly from `boon-shorts` approved `005_Nike_Story` mix recipe (B457, B497):
1. **Voice First (`level()`):** I-level muna ang VO (0.20 s window compression) dahil madalas tumatalon nang 4–7 dB ang simula ng bawat Tagalog sentence!
2. **Music Bed:** Warm acoustic / gentle storytelling piano-guitar bed na naka-duck **~6 dB** habang may narration, at ~18–20 dB sa ilalim ng voice average.
3. **SFX Placement (`cues.json`):**
   - `0:00`: Subtle **deep impact/boom** hook sa unang frame (under voice) para ma-lock in agad ang viewer.
   - Major scene transitions / whip-pans: soft `whoosh` / `swish`.
   - Math / notebook / overlays: `coin`, `paper`, `pencil`, `pop`, `click`, `ding`.
   - Ambience beds (with `until` end timestamp + `0.12 s` fade-out sa cut!): jeepney idle, street breeze, crickets sa gabi, rain.
4. **Master Loudness:** **`-16.0 LUFS` integrated**, true peak **`≤ -1.0 dBTP`**.
5. **Cue Table:** Awtomatikong sinisave ng `sfx_mix.py` ang `cue_table.md` para madaling i-debug ang timing.

## 6. Recommended Free / Legal Local Tools to Add Later (Optional)
- **Illustration / 2D character rigs:** Krita (free), Inkscape (free), Photopea, o Figma.
- **SFX / BGM (CC0 / royalty-free):** Pixabay Audio, Freesound (CC0 filter only — i-credit kung CC-BY sa `CREDITS.md`!), YouTube Audio Library.
- **Editing / final polish (kung hindi pure Python/FFmpeg):** DaVinci Resolve (free) o CapCut.
- *(Note: Hindi requirement ang mga ito — lahat ng core automation scripts sa `PIPELINE/scripts/` ay gumagana na gamit ang installed Python + FFmpeg!)*
