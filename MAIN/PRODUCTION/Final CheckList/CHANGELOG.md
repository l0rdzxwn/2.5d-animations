# CHANGELOG (append-only)

Log only material workflow/production decisions and their provenance. Routine Q&A does not need an entry.

## 2026-12-30 — W001: Initial Custom 2.5D Tagalog Storytelling Workflow
- **Source:** Built after analyzing `l0rdzxwn/boon-shorts` (repository architecture, B82/B91/B229/B348/B396/B457/B474/B497 lessons) and reference video *Filipinoy Story* (`https://www.youtube.com/watch?v=c166aBg4pSo` — *"Paano Kumikita ang Jeepney Driver sa ₱14 na Pamasahe?"*).
- **Adopted from `boon-shorts`:** central `paths.py` + `ACTIVE_VIDEO.txt`, task router, gated Concept → Script → VO → Align/Onsets → Checkpoints 1–4, solo-director default, mistake log, preflight/motion/contact-sheet QA, voice levelling + `-16 LUFS` mastering, Pillow+FFmpeg kinetic caption burner.
- **Tailored for *Filipinoy Story* style:** 16:9 1920×1080@30fps default (`story` 10–12 min, `explainer` 3–5 min, optional `short` 9:16), Tagalog Whisper (`--language tl`), `SOURCES.md` fact/fiction separation, `overlay_gen.py` for formula headers/definition bars/yellow pin callouts/spiral notebook ledgers, ALL-CAPS captions with yellow peso/number accents, 3 flexible render routes (2D plates, Three.js 2.5D, optional Blender).
