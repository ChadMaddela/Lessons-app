# Progress

## Phase 0: Prepare (approved 2026-12-16)
- Settings, git, `CLAUDE.md`, docs, four agents, install checklist, `scripts/check_setup.py`.

## Phase 1: Prove the slides (in progress)
Done:
- `docs/DESIGN.md` (TUP cardinal red + grey, from the design agent)
- `templates/tup-engineering.pptx` built by `engine/template.py`: theme, master, 8 layouts
- Lesson spec schema (`engine/spec.py`) and hand-written spec `specs/statics-week04-equilibrium-particle-2d.json`
- 12-slide sample approved by Chad (2026-12-17), footer kept as is
- Full 180-minute deck, `dev-data/phase1/Slides v2.pptx`, 59 slides: intro 3, concepts 25 with the 7 problems (4 slides
  each) spread among them, quiz section, summary, references. Minutes total 180. No break (Chad's choice).
- Generic particle solver (`engine/particle.py`), 7 problem templates (`engine/templates.py`), space diagrams and
  FBDs (`engine/figures.py`)
- PowerPoint opens the file, all 60 slides rendered and looked at, overflow check passes

Waiting for: Chad's verdict ("would teach from it after only small edits").

Open:
- Claims are all `suggested`; no textbook pages are checked yet (Chad's textbooks are not read by Claude).
- The quiz section has no questions yet (quizzes are a later phase).
