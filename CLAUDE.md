# Lessons app: rules for Claude

Local web app: syllabus in, then editable lessons (PPTX), problems, quizzes and exams, filed in ordered folders.
The full approved design is in `PROMPT.md`. Follow it; if it has a serious problem, stop and ask.

## Working rules
- One phase at a time (PROMPT.md section 9). Show a task list at the start of a phase. At the end, run the acceptance test,
  show the evidence, then STOP for approval. Never start the next phase without approval.
- Never report a test as passed unless it was run. Say plainly what failed or is untested.
- Commit at each working step. Push to `origin` only after each finished chapter (user's instruction); never add remotes.
- Check current official docs before using a library, model name or API.
- Keep current: `CLAUDE.md` (<150 lines), `docs/PROGRESS.md`, `docs/DECISIONS.md` (one short entry per choice).
- Ask only when a wrong guess would be costly; otherwise use PROMPT.md section 2 defaults and say which.

## Privacy (never break)
- Never open, list, search or print `C:\Teaching`, and never run a script that shows its contents. Tests on real
  files print only counts and pass/fail.
- Never read or print `.env`. Never ask for keys in chat. `.env.example` lists the names.
- Build and test with fake files generated into `./dev-data` only.
- Real teaching files never leave the PC. The only exception is a quiz marked "OK to release" (Google Forms).
- Only `privacy_gate` may use the internet. Typed requests, explicit allowed fields, deny by default.
- Labels: `open`, `private`, `no_ai`. New sources start `private`; derived items inherit `private`.
  `no_ai` = no AI at all. University Physics Vol. 1 from its LibreTexts copy only (`assets/up1/catalog.json`) is `open`,
  CC BY 4.0: figures reusable with credit; text rewritten. Never openstax.org (now CC BY-NC-SA, no AI use).
  Vol. 2 from its LibreTexts copy (`assets/up2/catalog.json`) is `open` on the same terms.
- Private text never appears in logs or error messages.

## Free (never break)
- No paid service, trial, subscription or card. Never suggest enabling Gemini billing.
- The finished app must not depend on Claude.
- Agents use `model: inherit`. Do not use `deep-reasoner`.

## Correctness (never break)
- A language model never computes a numeric answer, writes a reference, or judges an answer right. Code does.
- Never overwrite a file the user edited: compare stored hash; if changed, write the next version.
- Nothing is final until approved in the app.
- Problem templates stay `unapproved` and out of exams until signed off.

## Stack
- Backend: Python 3.13, Django + DRF, SQLite (FTS5). Jobs: one worker process + jobs table (no Celery/Redis).
- Frontend: React + Vite + TypeScript (not Next.js), served by Django.
- Docs: python-pptx with a real `.pptx` template; python-docx. Solving: SymPy + Pint.
- Bind to 127.0.0.1 only. Keep CSRF. Check upload types and sizes. Pin versions; check licences.
- Each online service / AI model sits behind a small swappable adapter.

## Slides
- Template layouts and placeholders only, no loose text boxes. Body text >= 20 pt; split on overflow, never shrink.
- Equations as Office math, picture fallback. Speaker notes on every slide. Last slide = references.
- Render every slide to an image and look at it before calling a deck ready (PowerPoint is installed).

## Commands
- Environment check: `python scripts/check_setup.py` (never prints key values)
- Venv: `python -m venv .venv` then `.venv\Scripts\python -m pip install -r requirements.txt`
- Build template: `.venv\Scripts\python -m engine.template`
- Build + render + check sample deck: `.venv\Scripts\python scripts\build_sample.py` (outputs in `dev-data/phase1`)
- Preview: `.venv\Scripts\python scripts\preview_server.py` -> http://127.0.0.1:8765 (auto-reloads)
- Screens: `cd frontend; npm install; npm run build` (Vite 7 + rollup wasm: Smart App Control blocks Vite 8's rolldown)
- App: `.venv\Scripts\python scripts\run_app.py` -> http://127.0.0.1:8000 (web + workers `main` and `local`; migrates first)
- Dev data: `$env:TEACHING_ROOT="$PWD\dev-data\Teaching"` before every app/test command, then `manage.py seed_dev`
- Tests: `.venv\Scripts\python manage.py test core`; acceptance: `scripts\phase2_acceptance.py`, `node scripts\ui_check.mjs`
- Phase 3: `node scripts\ui_check_exam.mjs 1 dev-data\phase3\ui`; `scripts\phase3_problems.py` (20 problems for `statics-checker`)
- Phase 4: `scripts\make_fake_syllabi.py` then `scripts\score_syllabi.py`; `node scripts\ui_check_syllabus.mjs dev-data\syllabi\obe_table.pdf dev-data\phase4\ui`
- Phase 5: `scripts\phase5_seed.py lesson` then `scripts\phase5_seed.py draft <id>` (fake network); `node scripts\ui_check_draft.mjs dev-data\phase5\ui`; privacy tests are in `core/tests/test_privacy.py`
- Phase 6: `scripts\phase6_seed.py book` / `lessons 3`; `node scripts\ui_check_library.mjs dev-data\phase6\ui`
- Phase 8: `node scripts\ui_check_quiz.mjs <lesson-id> dev-data\phase8\ui-quiz` (builds, releases); videos need YOUTUBE_API_KEY
- Phase 7: `scripts\phase7_compare.py` (4B vs 9B); `node scripts\ui_check_questions.mjs <lesson-id> dev-data\phase7\ui` (needs Ollama); `node scripts\ui_check_quiz.mjs <lesson-id> dev-data\phase7\ui-quiz`
- University Physics decks: `scripts\build_up1.py [12.02 ...]` (one module per section in `engine/up1_decks/`); Vol. 2: `--book up2` (`engine/up2_decks/`)
- Put those decks in the app: `scripts\import_up_decks.py` (one course per chapter; safe to re-run)
- Long Python runs: wrap in `Start-Job` + `Wait-Job -Timeout` so a hang is noticed

## Design
- `docs/DESIGN.md` is the visual spec (TUP cardinal red + grey). Tokens live in `engine/design.py` only.
- No gradients, shadows, cards, icons, emoji, centred body text, or autofit. Left-aligned, placeholders only.

## Agents (`.claude/agents/`)
- `pipeline-builder`: Django, jobs, document generation, imports.
- `statics-checker`: re-solves problems independently. Report only.
- `privacy-tester`: attacks the privacy gate. Report only.
- `lesson-reviewer`: reviews finished decks as a Statics instructor. Report only.
- Optional, if installed: `web-developer` (tell it React + Vite), `clean-code-reviewer` at phase end,
  skills `pptx`, `docx`, `a11y-check`. Use agents only where they clearly help.
