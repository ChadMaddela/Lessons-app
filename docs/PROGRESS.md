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

## Phase 2: App foundation (approved 2026-12-19)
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

Approved by Chad 2026-12-19.

Not tested automatically: the "Open" and "Open lesson folder" buttons (they open PowerPoint / Explorer on this PC).

## Phase 3: Problems and Word exams (approved 2026-12-19)
Done:
- Problem engine (`engine/problems/`): three templates from PROMPT section 6 (two cables, simply supported beam with
  point load + UDL, ladder on smooth wall / rough floor). SymPy solves, a separate Pint-unit check per problem, the
  hand example and limiting cases, wrong choices from coded student mistakes. Diagrams drawn in code.
- Sign-off (`core/problem_templates.py`): templates start unapproved; sign-off is tied to a fingerprint of the code,
  so any code change withdraws it; unapproved templates block exam builds.
- Word exams (`engine/exams/`, `core/exam_build.py`): Set A and Set B with different numbers and a different template
  order, each with a separate key (table of specifications, answers, worked solutions). Every key is read back from
  the saved .docx and re-checked against a fresh solve; nothing is saved if any key is wrong. Files
  `<name> Set A vN.docx` / `<name> Set A Key vN.docx` under `02 Exams/<Midterm|Final>`. Problems used by another
  exam of the course in the last 365 days are skipped.
- Screens: Problem templates (hand example, limits, ranges, samples with choices and the mistake behind each,
  sign off / withdraw), New exam form on the Course screen (live points total), Exam screen (TOS, build, build with
  new numbers, sets, files). Course has an instructor field for exam headers.
- 31 backend tests pass; `scripts/ui_check_exam.mjs` PASS (all screens, sign-off, build: 4 files, no wrong key; it
  withdraws its own sign-offs at the end); Phase 2 acceptance still PASS.
- `statics-checker` re-solved 20 generated problems (66 parts, `scripts/phase3_problems.py`) by other methods:
  20 of 20 agree, 0 wrong keys.

Approved by Chad 2026-12-19 (templates to be signed off by him in the app).

Open (from the checker, not changed; Chad's call):
- Wording hints for zero-background students (say what k is; the ladder weight acts at its midpoint; friction at A
  points toward the wall; the UDL resultant acts at L/2).
- Near 75° a ladder wrong choice can sit 3.4% from the answer (rule is 2%).
- Numbers with leading digit 1 show 4 significant figures (e.g. 175.0 N beside 450 N), by design.
## Phase 4: Syllabus reader (approved 2026-12-19)
Done:
- Reader (`engine/syllabus/read.py`), rules only, no AI: Word and PDF learning-plan tables (header roles: week /
  time frame, outcomes, topic, hours), merged cells, rows split by PDF page breaks, soft-wrapped PDF lines, repeated
  headers, exam rows; falls back to "Week N: topic" lines. Scanned PDFs get a plain message (OCR is Phase 6);
  old .doc files are refused with "save as .docx".
- Fit (`engine/syllabus/fit.py`): one class a week; a multi-week topic is split into parts by its subtopics,
  topics sharing a week are joined, exam and "other" weeks make no lesson; flags for empty weeks, rows with no
  week, weeks outside the term and hours that do not match the class length.
- Upload: .docx/.pdf only, 20 MB, magic bytes, zip-bomb guard; stored as `00 Syllabus/Syllabus vN.ext`
  (never overwritten), label `private`; errors never quote the file.
- Syllabus review screen: editable topic table, corrections counted against what was read, fit preview with
  flags, class plan (weeks, minutes, split per section 7) and Approve topics. Approval makes lessons, folders and
  draft outlines; lessons made by hand keep their titles, lessons with a spec or an edited outline are left alone.
- Outline review screen: per lesson title, outcomes, subtopics, worked problems, minutes per part (must add up to
  the class), Save and Approve; edits after approval show "changed since approval".
- Fake syllabi in four layouts (`scripts/make_fake_syllabi.py`): `scripts/score_syllabi.py` reads all 8 files
  (Word + PDF) with 100% of fields right. 49 backend tests pass. `scripts/ui_check_syllabus.mjs` PASS on
  obe_table.pdf, two_tables.docx and tup_style.pdf.
- After Chad's real syllabus (shared by him in chat, 2026-12-19) read only 5 rows: PDF cells are now placed by
  position under the header columns (extra thin columns and text boxes ignored), letterhead/footer text dropped,
  strict week cells, "N." topics in one cell split, LO codes replaced by their wording, overlapping week ranges
  placed in order (flagged), and a flag for a topic part with no subtopics. New fake layout `tup_style` copies that
  layout with made-up text. His file now reads 13 rows, all matching the document; fit gives 18 weeks, 2 flags.

Chad's real syllabus read right with no corrections; approved.

## Phase 5: Online drafting (in progress)
Done:
- `privacy_gate` app, the only code allowed online: typed requests (Tavily search, Gemini draft), exact fields and
  types, deny by default, Gemini and Tavily hosts only. A Python audit hook blocks every other socket and DNS lookup
  (loopback only to Ollama's port or this process's own sockets; proxy variables cleared); a static test bans
  network imports outside the allowlist.
- Release step: an approved outline's title, outcomes and subtopics go out only after "OK to send" on a screen that
  shows the exact text. An outline edit voids the release. Private, no_ai and other lessons' text is refused.
- Outgoing log (service, field names, byte counts, status; never the text) and its screen; every attempt is logged
  before it is sent. Valid replies are cached. Budget: 20 Gemini requests a day, 5 per lesson a day, 1000 Tavily a
  month; at the limit or on a 429 the job waits and resumes after midnight Pacific.
- Open sources from a list on the PC (University Physics Vol. 1, LibreTexts copy, CC BY 4.0, 111 sections,
  links checked), matched to each lesson without sending anything; licence records; references with authors.
  Tavily removed (not free).
- Drafting job: one search, then one Gemini request per part (at most 4 parts + 1 retry = 5); claims carry source
  ids; code flags numbers, untypeset equations, unsourced claims and missing subtopics. Review screen: decide each
  claim, edit slides and notes, approve, which writes the lesson spec and unlocks Build slides.
- Tests: 29 privacy tests (canaries in other lessons, specs, syllabus rows, private and no_ai sources never reach
  the wire, logs, errors or jobs). privacy-tester attacked the gate; its 9 findings were fixed with tests.
  A second attack found 4 more (Windows asyncio, no_ai lessons, labels not inherited from the syllabus, child
  processes); all fixed with tests. 82 backend tests pass. `ui_check_draft.mjs` PASS (19 checks, fake network). A drafted deck built, rendered
  (10 slides, no overflow) and was looked at.

- Live test 2026-12-20 (fake dev lesson 88, draft 16, through the running app's worker): ready in 2 parts,
  4 Gemini requests (gemini-3.8-flash returned 503 twice; the backup gemini-3.5-flash-lite answered both).
  24 slides, 72 claims pending review, 6 open CC BY 4.0 sources from the local list. Outgoing log: 4 rows,
  all to Gemini, fields only from the released outline. App log: no blocked calls or errors.
  Commands: `phase5_seed.py lesson`, `phase5_seed.py live <lesson>`, `phase5_seed.py report <draft>`.

Approved by Chad on 2026-12-20.

## Side task: University Physics Vol. 1 section decks
One deck per section (111), folder per chapter, written in my own words from the LibreTexts copy (CC BY 4.0).
Started with the 12.02 sample for approval before the other 110.
- 2026-12-20: 12.02 sample built (`scripts/build_up1.py 12.02`): 21 slides, PowerPoint opened it, static and
  overflow checks pass, every slide looked at. lesson-reviewer: physics right; its must-fix items done (to-scale
  car diagrams drawn in code, full algebra, 3 s.f., sign rule on the slides) and most should-fix items (own torque,
  lever-arm and sign drawings; cropped tipping figure; CG/CM; pivot defined; figure-numbered credits; a "your turn"
  seesaw). Not done: a fixed class length per section deck (no target set yet).
- 2026-12-20: 12.02 style approved. Built 12.03 (17 slides), 12.04 (16), 12.05 (16), 12.06 (15); all checks
  pass (now with the width check), every slide looked at; fixed literal "m^2" units, s.f., an unlabelled stick
  weight, a clipped axis label, and gave each stress-strain slide its own ringed point. 82 tests OK;
  `build_sample.py` still passes. Not yet: the app lists these decks for approval (needs an import step).
- 2026-12-20: Chapter 12 approved. Built chapter 13 (13.02-13.08: 14, 14, 15, 14, 14, 13, 13 slides); all checks
  pass, every slide looked at. Fixed Office's converter turning a minus into an arrow and dropping digits (new
  guard in `omml.py`). lesson-reviewer must-fix items done (stated problems for 13.03/13.05 Example 3, test mass
  and units in 13.07, matching rounding, AU defined, proper nouns in reference titles). Chapter 12 and
  `build_sample.py` rebuilt and pass with the guard; 82 tests OK.
- 2026-12-20: Chapter 13 approved. Built chapter 14 (14.02-14.09: 17, 14, 16, 13, 17, 14, 15, 15 slides); all
  checks pass, every slide looked at. 17 fluid drawings in `engine/fluids.py`; own examples where the book has
  none (14.02, 14.04); psi/torr misprints in the book's table not used. lesson-reviewer must-fix items done (givens
  on every problem slide, one meaning for h in 14.08, notes corrected, level pistons, ρ-free title). Chapters 12-13
  and `build_sample.py` rebuilt and pass after the unit-power change in `omml.py`; 82 tests OK.
Waiting for: Chad's go-ahead for chapter 15.- 2026-12-24: Chapters 5-8 built, reviewed (lesson-reviewer must-fix items done), pushed per chapter. Chapter 9
  (9.02-9.11) built with new momentum drawers; review next. Chapters 10-11 to follow; 12-14 to be rebuilt for the
  plain-text notes. Waiting for: Chad's bulk approval of chapters 5-11 at the end.
- 2026-12-24: Chapter 9 review fixes done and pushed. Chapter 10 (10.02-10.09) built with `engine/rotation.py`
  drawers; lesson-reviewer found every boxed answer right; must-fix items done (missing steps, part labels, named
  and angled forces in 10.07, pendulum drop, stray escapes in 10.05); all checks pass; pushed. Chapter 11
  (11.02-11.05) built with `engine/angular.py` drawers (rolling wheel, slope, bullet and disk, gyroscope); all
  checks pass; review must-fix items done; pushed. Chapters 12-14 rebuilt with the short notes (all pass).
  85 tests OK (privacy import test now allows the deck registry's own `importlib` loader); `build_sample.py`
  passes.
- 2026-12-24: Chapters 5-11 approved by Chad. Building chapter 15 (15.02-15.07).
- 2026-12-24: Chapter 15 (15.02-15.07) built with `engine/oscillation.py` drawers; all checks pass; renders viewed;
  lesson-reviewer: all answers right; its must-fix items (shown arithmetic, rotation sense, tension/period symbol,
  ln spacing, label overlap, A(omega_0) vs the true peak) and most nice-to-haves done; pushed.
- 2026-12-24: Chapter 15 approved by Chad. Building chapters 16 and 17.
- 2026-12-24: Chapter 16 (16.02-16.07) built with `engine/waves.py` drawers; all checks pass; renders viewed;
  lesson-reviewer: all answers right; must-fix items (shown 1055 N working, I = P/S, A_R defined, the two waves
  of a standing wave named, partial-derivative line, misprint notes, label overlaps, pulley post) done; pushed.
- 2026-12-25: Chapter 17 (17.02-17.09) built; all checks pass; renders viewed; lesson-reviewer: all answers right;
  must-fix items (Doppler sign rule per term, 1152 Hz shown exactly, I = P/S and Delta P_max, shock-cone triangle
  and flight axis, label backing on the Doppler figures, spy-plane note) and most nice-to-haves done; pushed.
  Chapters 16 and 17 await Chad's approval.
- 2026-12-25: Chapters 16 and 17 approved by Chad. University Physics Vol. 1 is complete (chapters 1-17).
- 2026-12-25: University Physics Vol. 2 set up (assets/up2/catalog.json, engine/up2.py, engine/up2_decks/,
  `build_up1.py --book up2`). Chapter 1 (1.02-1.07) built; all checks pass; renders viewed; lesson-reviewer run.
  Review fixes done: worked substitutions shown, one unit per example, 1.5 example 3 follows the book's setup, sweating exercise marked ours.
- 2026-12-25: Vol. 2 chapter 2 (2.02-2.05) built; all checks pass; renders viewed; lesson-reviewer run. Fixes:
  <v^2> notation for the mean square, wall drawing relabelled, CO2 reason (vibration, linear molecule), unit and
  sign steps in the gallium and air-density examples, RH as an equation, speed-graph key. Pushed; awaits approval.
- 2026-12-25: Vol. 2 chapter 3 (3.02-3.07) built; all checks pass; renders viewed; lesson-reviewer run (all numbers
  confirmed). Fixes: book misprints shown on the slides, zeroth law stated with equilibrium, Q = 0 stated, SI units
  for L_v, van der Waals example split, states lettered A-D in the cycle, direction arrows on pV paths. Pushed;
  awaits approval.
- 2026-12-25: Vol. 2 chapter 4 (4.02-4.08) built; all checks pass; renders viewed; lesson-reviewer run. Fixes:
  book misprints shown on the slides, Q = W/e step in 4.3, sign rule for Q in entropy, enough figures to reproduce
  answers, Carnot graph relabelled with direction arrows. Privacy test failure from ch 3 (`system` parameter name)
  fixed. Pushed; awaits approval.
- 2026-12-25: Vol. 2 chapter 5 (5.02-5.08) built; all checks pass; renders viewed; lesson-reviewer run (all numbers
  confirmed). Fixes: field-line pictures now split lines exactly in proportion to charge, force subscript rule
  stated (F_12 = force on 1 due to 2), induction exercise picture no longer shows the answer, r-hat and theta
  defined, directions on answers, dipole far field conditions. Pushed; awaits approval.
- 2026-12-25: Vol. 2 chapter 6 (6.02-6.05) built; all checks pass; renders viewed; lesson-reviewer run (all numbers
  confirmed). Fixes: eps0, k and A-vector defined, cube and pillbox pictures added, parallel-plate picture and the
  sigma/eps0 reason given, plate exercise says "face", five-surface solution shows the method. Pushed; awaits approval.
- 2026-12-25: Vol. 2 chapter 7 (7.02-7.07) built; all checks pass; renders viewed; lesson-reviewer run (all numbers
  confirmed). Fixes: equipotential radii drawn in proportion, joined-sphere picture matches the charges, example
  pictures no longer show answers, eV vs e*Delta V, |E| = |Delta V|/Delta s, signs on the dust-grain charge, square
  example shows each step. Pushed; awaits approval.
- 2026-12-25: Vol. 2 chapter 8 (8.02-8.06) built; all checks pass; renders viewed; lesson-reviewer run (all numbers
  confirmed). Fixes: 2 s.f. where the inputs have 2, battery-connected concept slide, E_i sign convention, polarized
  molecule drawing, substitution steps shown, V_max upright, breakdown split into problem and answer. Pushed; awaits
  approval.
- 2026-12-25: Vol. 2 chapter 9 (9.02-9.07) built; all checks pass; renders viewed; lesson-reviewer run (all numbers
  confirmed). Fixes: I-V graphs start at the origin, teacher notes corrected, motor efficiency shown, incandescent
  lamp and vector J added (9.3 outcomes), battery + and - marks, BCS and type I/II wording, significant figures.
  Pushed; awaits approval.
- 2026-12-27: Vol. 2 chapter 10 (10.02-10.07) built; all checks pass; renders viewed; lesson-reviewer run (all
  numbers confirmed). Fixes: internal-resistance, one-loop, RC charge/discharge and voltmeter-divider drawings,
  two-loop solving step and loop labels, substitution steps, significant figures, mA conversions, a clearer
  breaker overload. Pushed; awaits approval.
- 2026-12-27: Vol. 2 chapter 11 (11.02-11.08) built; all checks pass; renders viewed; lesson-reviewer run (all
  numbers and directions confirmed). Fixes: dot/cross symbol key, field lines N to S outside the magnet, unit-vector
  rule, axes for the south-pointing force, N/A/n-hat and theta defined, substitution steps, Hall field defined,
  B0 notation and m2 > m1 in the spectrometer, eV conversion. Pushed; awaits approval.
- 2026-12-28: Vol. 2 chapter 12 (12.02-12.08) built; all checks pass; renders viewed; lesson-reviewer run (all
  numbers confirmed). Fixes: three-wire net field direction (down-right, not along the diagonal), sci() float-noise
  rounding (1.00 -> 1.0; only 12.3 changed among all 182 decks), mu0/2pi shown, ampere wording, P placed in 12.2,
  arc angle renamed phi, loop answer direction, mu and k_B defined, Ampere examples tied to into/out of page,
  near/far halves on ring and solenoid turns, toroid winding currents, 12.5 your-turn added. Pushed; awaits approval.
- 2026-12-28: Vol. 2 chapter 13 (13.02-13.08) built; all checks pass; renders viewed; lesson-reviewer run (all 25
  answers confirmed). Fixes: inline vec B removed where PowerPoint misplaced the arrow, Lenz pictures (magnet field,
  question version without the answer, moving-away panel, arrows on both halves), damping only in non-uniform
  fields, rails crosses kept round the rod, motor sig figs and substitutions, spinning rod split and explained,
  E-against-r graph in 13.5, symbols defined, rail gun line, older hard drives. Reference titles now keep names and
  acronyms (Lenz's law, RC circuits). Pushed; awaits approval.
- 2026-12-28: Vol. 2 chapter 14 (14.02-14.07) built; all checks pass; renders viewed; lesson-reviewer run (all
  answers confirmed). Fixes: rounded values now reproduce printed answers (14.4 L to 3 s.f., 14.5 tau 2.17 s),
  question/answer splits (14.4 e1, 14.7 e2), labelled t = 0 / 2 tau / long-time lines, coax formula explained,
  toroid objective dropped, omega_2 vs damped omega', M12 = M21, plain-language notes. Pushed; awaits approval.
- 2026-12-28: Vol. 2 chapter 15 (15.02-15.07) built; all checks pass; renders viewed; lesson-reviewer run (all
  answers confirmed). Fixes: Philippine mains example (220 V rms, 60 Hz) in 15.2, power factor slide in 15.5,
  resonance graph with the half-power width in 15.6, line loss compared with the power sent in 15.7, split EQs,
  substitutions shown, phi defined. Pushed; awaits approval.
- 2026-12-28: Vol. 2 chapter 16 (16.02-16.06) built; all checks pass; renders viewed; lesson-reviewer run (all
  answers confirmed). Fixes: plane-wave sketch with labelled axes and a peak guide, symbols defined (Maxwell's
  equations, omega, f, m, nm), V/m throughout, average energy density and the Poynting vector form, momentum U/c,
  gravity-to-light force ratio, 0.0612 m = 6.12 cm with the book slip noted, band overlap. Pushed; awaits approval.
- 2026-12-28: Chad approved Vol. 2 chapters 13-16. Vol. 2 chapters 1-12 still await approval.
- 2026-12-28: Chad approved Vol. 2 chapters 1-12. University Physics Vol. 2 is complete and approved (chapters 1-16).

## Phase 6: my PDFs and old decks (approved 2026-12-28)
- 2026-12-28: library import (textbooks, decks, modules, past exams), page-by-page index with printed page numbers,
  Tesseract OCR adapter (not installed yet: scanned pages wait for it), claim-to-page matching, Book pages screen
  (claim beside page image, accept/reject), See also on the references slide, Citation check screen (20 samples).
  Tests: core suite passes (Tesseract test skipped). UI check `scripts/ui_check_library.mjs`: PASS on fake data.
  Acceptance (20 sampled citations point to the correct printed page) is Chad's check on his own books.
- 2026-12-28: Tesseract 5.4.0 installed (winget, UB-Mannheim.TesseractOCR, English). Real-OCR test passes; the fake
  book's scanned page is read and printed p. 21 is found for the couple claim.
- 2026-12-28: Chad approved Phase 6.

## Phase 7: offline AI and quizzes (started 2026-12-28)
- 2026-12-28: Ollama 0.40.26 + qwen3.5:4b/9b installed (cloud off, 127.0.0.1 only). Offline AI adapter, reword
  checker, 4B vs 9B comparison (docs/PHASE7_MODELS.md: 4B rewords, 9B writes questions). Conceptual questions:
  drafting job, rating screen (keep with confirmed key / reject with reason, undo, totals). Tests: 126 pass. UI check
  with the real 9B model: PASS. University Physics decks imported into the app (33 chapter courses, 206 lessons).
- 2026-12-28: Quizzes (kept questions + signed-off problems into the lesson spec; quiz and separate key, key re-read
  from the files) and course table of specifications (hours, split, exact totals, Word file). Problem rewording by
  the 4B model at exam and quiz build (option, on by default); code check or any failure keeps the original. Live:
  7 of 9 fake problems reworded. Tests: all pass. UI check (quiz + table): PASS.
- 2026-12-29: Separate exam/PDF worker, network locked to Ollama on 127.0.0.1; web server locked the same way. Tests:
  147 pass. Quiz UI check PASS; question drafting through the locked worker works (4 made in 291 s).
- 2026-12-29: Privacy test of Phase 7 (offline AI, questions, rewording, quizzes, table, workers): 4 local leaks of
  fake text and 5 weaknesses found, all fixed with regression tests. Tests: 156 pass.
- 2026-12-29: Privacy re-test: all 9 findings hold, 0 leaks. Leftovers fixed: a bad cached reply is checked when read
  and asked again; a no_ai question in a lesson stops drafting with a clear message. Tests: 157 pass.
- 2026-12-29: Acceptance evidence: Chad rated 52 conceptual questions (9B, lessons 12.02-12.06): 52 kept, 0
  rejected (share kept 100%); Chad changed the model's proposed key on 13 (25%). Waiting for Phase 7 approval.

## Phase 8: Moodle, Google Forms and videos (started 2026-12-30)
- 2026-12-30: Moodle XML with every quiz build; OK to release + Google Forms Apps Script; YouTube suggestions
  (confirmed words only, accept/reject, spec + Videos.html). Tests: 171 pass. Quiz UI check with release: PASS.
  Not yet live: YouTube (key not set), Moodle import and Google Forms run (Chad's acceptance test).
