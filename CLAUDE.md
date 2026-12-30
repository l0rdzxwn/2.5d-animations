# CLAUDE.md — Production Director Brief (`2DANIM`)

Short operational brief para sa AI assistant at collaborators. Details live in `DOCS/`. Keep this file lean.

## First, every session
1. Check `DOCS/07_PROJECT_STATE.md` (Current Status block) and the active video's `PROJECT_SPEC.md` Stage/board rows (named in `PIPELINE/ACTIVE_VIDEO.txt`).
2. Follow `DOCS/TASK_ROUTER.md` — **read only the notes listed for the current task**. Never load whole logs, archives, rendered media, or unrelated videos by default.

## What this workspace builds
Tagalog / Taglish **2.5D animated storytelling + edutainment videos** inspired by *Filipinoy Story* (`Paano Kumikita ang Jeepney Driver sa ₱14 na Pamasahe?`):
- **Hybrid 2.5D look:** flat, thick-outlined 2D cartoon characters (round head, dot eyes, expression swaps, Pinoy outfits) layered over stylized 3D/matte diorama backgrounds & props, paired with crisp explainer graphics (formula header bar, bottom definition bar, spiral notebook ledger card, yellow pill callouts with pin anchors & leader lines).
- **Default format:** 16:9 · 1920×1080 · 30 fps · `story` mode (10:00–12:30) or `explainer` mode (3:00–5:30). Optional `short` mode (9:16 · 1080×1920 · 1:00–2:00).
- **Story DNA:** relatable fictional Pinoy protagonist + stakes/bet + real-world math/economics + planted visual clues + mid-roll CTA + emotional twist/reveal + real cited sources (`SOURCES.md`).

## Core operating mode (solo director by default)
- Inspired by `boon-shorts` lesson B396: **do not spawn subagents unless the user explicitly asks**. Execute each role yourself using `DOCS/06_ROLES_AND_CHECKPOINTS.md` as the checklist.
- **4 Checkpoints:** CP1 Pre-production (script + fact sheet + shot/infographic list) · CP2 Assets (characters, 2.5D sets, props, overlays) · CP3 Animation + Audio + Preview (`motion_check` + `contact_sheet` + user review) · CP4 Final + Delivery (1080p, captions, thumbnail, credits/sources, moved to USED).

## Hard gates (never skip)
1. **Concept approved by user** before writing the script.
2. **Real facts checked & cited in `SOURCES.md`** before locking numbers/math/laws in the script. Clearly separate fiction vs fact in the description.
3. **Script approved by user** (`script_check.py` → `PASS`) before production starts.
4. **User's VO gate:** the user supplies/records the VO in `MAIN/PRODUCTION/VO/` (unless the user explicitly asks for TTS in that session). `vo_check.py` must PASS → `align_words.py` → `vo_onsets.py --fix`. **The VO wins over the script** whenever they differ.
5. **Storyboard sheet before full animation**, and **preview before final render**. No final render without the user's OK.

## Tools first (always run before guessing)
| Need | Run |
|---|---|
| Create new video folder | `py PIPELINE\scripts\new_video.py "<Name>"` |
| Validate script length/beats/tags | `py PIPELINE\scripts\script_check.py --mode story` |
| Verify incoming VO | `py PIPELINE\scripts\vo_check.py --mode story` |
| Word timings (Whisper TL) | `py PIPELINE\scripts\align_words.py --language tl --model medium` |
| Fix late phrase-start timings | `py PIPELINE\scripts\vo_onsets.py <vo> <words.json> --fix` |
| Generate explainer PNG overlays | `py PIPELINE\scripts\overlay_gen.py ...` |
| Master VO + SFX + BGM (`-16 LUFS`) | `py PIPELINE\scripts\sfx_mix.py ...` |
| Burn ALL-CAPS kinetic captions | `py PIPELINE\scripts\captions.py <in.mp4> <out.mp4> --accent-numbers` |
| Convert review timestamps to shots | `py PIPELINE\scripts\t2shot.py 1:23 4:05-4:10` |
| QA contact sheet / motion check / preflight | `contact_sheet.py` · `motion_check.py` · `render_preflight.py` |

## Standing rules (full list: `DOCS/01_RULES.md`)
- Use `PIPELINE/paths.py` everywhere; never hard-code user paths, secrets, or tokens.
- File flow: `MAIN/PRODUCTION/VO` → `VO/USED VO`, `MAIN/PRODUCTION/SCRIPT` → `SCRIPT/USED SCRIPT`, final MP4 → `MAIN/PRODUCTION/.FINAL OUTPUT`.
- Cuts, expression swaps, callout pops, and SFX land on spoken words (`narration_words.json`).
- Never copy reference channels' exact stories, character designs, dialogue, or trademarks. Copy the **form, pacing, and craft** only.
- Log verified mistakes in `DOCS/08_MISTAKE_LOG.md` and material decisions in `MAIN/PRODUCTION/Final CheckList/CHANGELOG.md`.
- Keep `AGENTS.md` synced with `CLAUDE.md`.
