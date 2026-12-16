# Decisions

One short entry per technical choice. Newest at the bottom.

## 2026-12-16: Inputs missing, so defaults are used
`inputs/` is empty. Using the defaults in PROMPT.md section 2: made-up 18-week Statics syllabus, new dark
crimson/maroon design, one 180-minute meeting a week, APA 7 (IEEE as a setting), Moodle XML, and a 40-item
exam of multiple choice plus staged problem solving.

## 2026-12-16: Slides are previewed with PowerPoint, not LibreOffice
PowerPoint and Word (Click-to-Run) are installed. Slides will be rendered to images through PowerPoint
(COM automation), so previews match what Chad sees. LibreOffice is not needed.

## 2026-12-16: The check script uses only the standard library
`scripts/check_setup.py` runs before any virtual environment exists. It checks whether each key in `.env`
is set and never prints the value. It never touches `C:\Teaching`.

## 2026-12-16: Agents use `model: inherit`
None of the agents names a model that needs paid credits.
