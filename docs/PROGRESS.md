# Progress

## Phase 0: Prepare (approved 2026-12-16)
- Settings, git, `CLAUDE.md`, docs, four agents, install checklist, `scripts/check_setup.py`.

## Phase 1: Prove the slides (in progress)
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

Waiting for: Chad's verdict ("would teach from it after only small edits").

Open:
- Claims are all `suggested`; no textbook pages are checked yet (Chad's textbooks are not read by Claude).
- The quiz section has no questions yet (quizzes are a later phase).
