# Progress

## Phase 0: Prepare (approved 2026-12-16)
- Settings, git, `CLAUDE.md`, docs, four agents, install checklist, `scripts/check_setup.py`.

## Phase 1: Prove the slides (approved 2026-12-19)
Done:
- `docs/DESIGN.md` (TUP cardinal red + grey, from the design agent)
- `templates/tup-engineering.pptx` built by `engine/template.py`: theme, master, 8 layouts
- Lesson spec schema (`engine/spec.py`) and hand-written spec `specs/statics-week04-equilibrium-particle-2d.json`
- 12-slide sample approved by Chad (2026-12-17), footer kept as is
- Full 180-minute deck, `dev-data/phase1/Slides v3.pptx`, 62 slides: intro 3, 28 concept slides with the 7 problems (4 slides
  each) spread among them, quiz section, summary, references. Minutes total 180. No break (Chad's choice).
- 16 concept diagrams (`engine/concepts.py`), independent coded check on every problem, plain-language notes
- Generic particle solver (`engine/particle.py`), 7 problem templates (`engine/templates.py`), space diagrams and
  FBDs (`engine/figures.py`)
- 3 OpenStax figures (CC BY 4.0) on slides 4, 7 and 13, from `assets/openstax/` (see SOURCES.md); their credit line
  replaces the footer on those slides only
- PowerPoint opens the file, all 62 slides rendered and looked at, overflow check passes

Approved by Chad 2026-12-19.

Open:
- Claims are all `suggested`; no textbook pages are checked yet (Chad's textbooks are not read by Claude).
- The quiz section has no questions yet (quizzes are a later phase).

## Phase 2: App foundation (in progress)
Done:
- Django 6.1 + DRF project (`lessons_site/`, `core/`), bound to 127.0.0.1, CSRF enforced on every API call
- SQLite (WAL) in `<TEACHING_ROOT>/_app/lessons.sqlite3`: courses, lessons, every spec version, output files, jobs
- Folder tree with Windows-safe names (`core/folders.py`)
- Job worker (`manage.py run_worker`): jobs table, retries interrupted jobs, errors without lesson text
- Versioning (`core/versioning.py`): every build writes the next `Slides vN.pptx`; nothing is overwritten;
  stored SHA-256 shows "Edited by you"; approval records the exact bytes approved
- Screens (React + Vite + TS, served by Django): Courses, Course, Lesson (build, file versions, slide editor,
  spec import and history)
- 17 backend tests pass; `scripts/phase2_acceptance.py` PASS (edit v1 in "PowerPoint", rebuild: v1 kept, v2 made);
  `scripts/ui_check.mjs` PASS (edit slide text in the screen, save, build: v3 made, v1 and v2 kept)

Waiting for: Chad's test ("I edit a deck, regenerate it, and both versions exist").

Not tested automatically: the "Open" and "Open lesson folder" buttons (they open PowerPoint / Explorer on this PC).