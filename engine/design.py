"""Design tokens from docs/DESIGN.md. Change the look here, not in the builders."""

from __future__ import annotations

from dataclasses import dataclass

# Palette (proposed TUP cardinal red and greys; see DESIGN.md section 2)
CARDINAL = "A6192E"
CARDINAL_DEEP = "7A1222"
INK = "1A1A1A"
GRAPHITE = "4A4B4D"
SLATE = "6B6D70"
STEEL = "8C8E90"
MIST = "E4E5E6"
WHITE = "FFFFFF"
BLUE = "1F4E8C"
WATER = "DCE6F2"  # pale tint of BLUE: liquid fill in diagrams only

HEADING_FONT = "Bahnschrift SemiBold"
BODY_FONT = "Segoe UI"
BODY_SEMIBOLD = "Segoe UI Semibold"
MATH_FONT = "Cambria Math"

SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.5

BODY_L1_PT = 24
BODY_L2_PT = 20
EQ_PT = 24
REF_PT = 20
NOTES_PT = 14


@dataclass(frozen=True)
class Box:
    left: float
    top: float
    width: float
    height: float


TITLE_BOX = Box(0.75, 0.40, 11.833, 0.95)
BODY_FULL = Box(0.75, 1.70, 11.833, 5.10)
BODY_LEFT = Box(0.75, 1.70, 5.70, 5.10)
PIC_RIGHT = Box(6.75, 1.70, 5.833, 5.10)
STAGE_LABEL = Box(0.75, 1.55, 8.00, 0.46)  # DESIGN.md said 0.40; PowerPoint needs 31 pt for 20 pt Semibold
STAGE_BODY_LEFT = Box(0.75, 2.05, 5.70, 4.75)
STAGE_BODY_FULL = Box(0.75, 2.05, 11.833, 4.75)
STAGE_PIC = Box(6.75, 2.05, 5.833, 4.75)
FOOTER_BOX = Box(0.75, 7.00, 10.20, 0.35)
SLDNUM_BOX = Box(11.583, 7.00, 1.00, 0.35)

# Layout names in the template, and the most rendered body lines each one holds (DESIGN.md section 6)
LAYOUT_TITLE = "Title"
LAYOUT_SECTION = "Section header"
LAYOUT_CONTENT = "Content"
LAYOUT_CONTENT_DIAGRAM = "Content and diagram"
LAYOUT_STAGE_DIAGRAM = "Worked stage and diagram"
LAYOUT_STAGE = "Worked stage"
LAYOUT_SUMMARY = "Summary"
LAYOUT_REFERENCES = "References"

MAX_LINES = {
    LAYOUT_CONTENT: 9,
    LAYOUT_CONTENT_DIAGRAM: 9,
    LAYOUT_STAGE_DIAGRAM: 8,
    LAYOUT_STAGE: 8,
    LAYOUT_SUMMARY: 12,
    LAYOUT_REFERENCES: 14,
}

# Placeholder indices
IDX_TITLE = 0
IDX_BODY = 1
IDX_COURSE = 13
IDX_STAGE = 13
IDX_WEEK = 14
IDX_INSTRUCTOR = 15
IDX_PIC = 16
IDX_FOOTER = 11
IDX_SLDNUM = 12
