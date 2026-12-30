# Pinoy 2.5D Story Studio (`2DANIM`)

Production workspace para sa **Tagalog / Taglish 2.5D animated storytelling + edutainment videos** — inspired by the hybrid narrative-explainer format ng **Filipinoy Story** (halimbawa: *"Paano Kumikita ang Jeepney Driver sa ₱14 na Pamasahe?"*), gamit ang production architecture at discipline ng `boon-shorts` (central `paths.py`, gated approvals, word-timed cuts, reusable assets, local QA tools, `-16 LUFS` audio mastering, at burned-in kinetic captions).

> **Note:** Ang `boon-shorts/` folder sa workspace ay reference clone lamang na sinuri para makuha ang workflow architecture. Walang dependency ang bagong workflow dito; puwede mo itong i-delete kapag hindi mo na kailangan (~2.68 GB).

## Start here
| Gusto mong gawin | Buksan / patakbuhin |
|---|---|
| Tingnan ang buong production flow | [WORKFLOW_MAP.md](WORKFLOW_MAP.md) · [DOCS/02_PIPELINE_WORKFLOW.md](DOCS/02_PIPELINE_WORKFLOW.md) |
| AI / Director brief | [AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) |
| Mag-route ng task (tipid sa context) | [DOCS/TASK_ROUTER.md](DOCS/TASK_ROUTER.md) |
| Storytelling + real-world math formula | [DOCS/03_STORY_BLUEPRINT.md](DOCS/03_STORY_BLUEPRINT.md) |
| Hybrid 2.5D look, infographics, captions, thumbnail | [DOCS/04_STYLE_STANDARD.md](DOCS/04_STYLE_STANDARD.md) |
| Paano i-build ang scenes (3 options: AI/2D plates, Three.js, Blender) | [DOCS/05_CRAFT_GUIDE.md](DOCS/05_CRAFT_GUIDE.md) |
| Rules + acceptance checklist | [DOCS/01_RULES.md](DOCS/01_RULES.md) · [FINAL_CHECKLIST.md](MAIN/PRODUCTION/Final%20CheckList/FINAL_CHECKLIST.md) |
| Gumawa ng bagong video folder | `py PIPELINE\scripts\new_video.py "Jeepney_Test"` |
| Obsidian vault hub | [HOME.md](HOME.md) (buksan ang `d:\2DANIM` bilang vault) |

## Default formats
| Mode | Aspect & Resolution | FPS | Target Length | Gamit |
|---|---|---|---|---|
| `story` (default) | **16:9 · 1920×1080** | 30 fps | **10:00–12:30** (~1,500–2,000 words) | Full Tagalog story + math + twist + sources |
| `explainer` | **16:9 · 1920×1080** | 30 fps | **3:00–5:30** (~450–850 words) | Short origin / trivia / "Bakit nga ba?" episode |
| `short` | **9:16 · 1080×1920** | 30 fps | **1:00–2:00** (~150–320 words) | YouTube Shorts / Reels / TikTok cut or teaser |

## Folder layout
| Folder | Laman |
|---|---|
| `PIPELINE/` | Shared engine: `paths.py` (lahat ng paths), `ACTIVE_VIDEO.txt`, `local_config.example.json`, at Python tools sa `PIPELINE/scripts/` |
| `VIDEOS/NNN_Name/` | Isang folder bawat episode (`PROJECT_SPEC.md`, `TASK_HUB.md`, `SOURCES.md`, `CREDITS.md`, `1_script/`, `2_audio/`, `3_assets/`, `4_anim/`, `5_renders/`) |
| `MAIN/` | Reusable library: `PRODUCTION/` (inbox/outbox ng `SCRIPT`, `VO`, `.FINAL OUTPUT`, checklist) + `ASSETS/` (`CHARACTERS`, `SETS`, `PROPS`, `OVERLAYS`, `SFX`, `BGM`, `FONTS`) |
| `DOCS/` | Core manuals: rules, pipeline, story blueprint, style standard, craft guide, roles/checkpoints, state, mistake log, asset library |
| `NOTES/` | Personal notes (`Ideas.md`, `Preview notes.md`) |

## Quick tool commands (run from `d:\2DANIM`)
```powershell
py PIPELINE\scripts\new_video.py "My_Episode"
py PIPELINE\scripts\script_check.py --mode story
py PIPELINE\scripts\vo_check.py --mode story
py PIPELINE\scripts\align_words.py --language tl --model medium
py PIPELINE\scripts\vo_onsets.py VIDEOS\001_My_Episode\2_audio\narration.mp3 VIDEOS\001_My_Episode\2_audio\narration_words.json --fix
py PIPELINE\scripts\overlay_gen.py demo --out VIDEOS\001_My_Episode\3_assets\overlays
py PIPELINE\scripts\captions.py in.mp4 out.mp4 --words VIDEOS\001_My_Episode\2_audio\narration_words.json --accent-numbers
py PIPELINE\scripts\sfx_mix.py --help
py PIPELINE\scripts\contact_sheet.py video.mp4 --out qa_sheet.png
py PIPELINE\scripts\motion_check.py video.mp4
py PIPELINE\scripts\render_preflight.py
```

## Installed dependencies check
Na-verify sa PC na ito: **Python 3.13**, **Node v24**, **FFmpeg 9.1**, **Pillow**, **NumPy**, **SciPy**, **OpenCV (`cv2`)**, at **OpenAI Whisper** (`whisper`), plus **Poppins ExtraBold** (`MAIN/ASSETS/FONTS/`, SIL OFL). Walang bayad o external API na kailangan para tumakbo ang core pipeline scripts.
