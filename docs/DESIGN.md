# Slide design: TUP Manila engineering lecture decks

Status: proposed for the Phase 1 sample. All sizes are for a 13.333 × 7.5 in (16:9) slide. All geometry is
(left, top, width, height) in inches, measured from the top-left corner. A programmer should implement this literally.

## 1. Rationale

- These decks are for Statics and Engineering Physics. Like a good textbook page or an engineering drawing, they rely
  on type, rules and white space, not on decoration.
- Slides are white with near-black text because that survives bright rooms and weak projectors best (17.4:1).
- Cardinal red is the only strong colour on content slides. It marks structure (the title rule, bullets, the stage
  label) and the answer to a problem. It is never used as a background tint behind body text.
- The one visual signature is the title rule: a grey hairline under every title, with a short cardinal lead
  segment, like a datum line on a drawing. The section and title slides use the same red at full strength.
- Headings use Bahnschrift, a DIN-style face that ships with Windows (DIN is the German engineering-drawing standard
  lettering). Body text uses Segoe UI and mathematics uses Cambria Math.
- Diagrams follow free-body-diagram convention. Colour separates known, unknown and reaction forces, and labels and
  location back it up, so the diagrams still read on a grey-scale printout.

### Do not

- Use gradients, glows, shadows, transparency effects, glassmorphism, blobs, waves, emoji, clip-art or stock icons.
- Use rounded rectangles, card grids, callout boxes, "Key Takeaways" panels or icon-plus-text rows.
- Centre body text, titles or bullet lists. Everything is left-aligned. Only the slide number is right-aligned.
- Put text in all caps, use letter-spaced labels, underline (except hyperlinks), or combine bold and italic.
- Set italic in Segoe UI or Bahnschrift. Only mathematical variables are italic (Cambria Math).
- Add loose text boxes or shapes to slides. Use placeholders only; fixed shapes live on the master and layouts.
- Use the TUP logo or seal, or any image that is not a lesson diagram.
- Shrink text to fit (autofit). Split the content onto a continuation slide instead.
- Colour words in body text for emphasis. Use Segoe UI Semibold, and use it rarely.
- Animate anything, or use transitions other than None.

## 2. Palette (proposed)

The hex values are **proposed**. TUP's colours are given as "Cardinal Red and Grey" (Wikipedia infobox), and no
official brand guide with hex codes was found. The user should check them against official TUP material and change
only this table and §3 if they differ.

| Name          | Hex       | Role |
|---------------|-----------|------|
| Cardinal      | `#A6192E` | TUP red. Title-rule lead segment, L1 bullets, stage label, section and title backgrounds, boxed answers, unknown forces in diagrams |
| Cardinal Deep | `#7A1222` | Darker shade of the same red. Used only for charts that need a second red. Not a new accent |
| Ink           | `#1A1A1A` | All titles and body text, known forces, body outlines |
| Graphite      | `#4A4B4D` | TUP grey (dark). L2 text, section subtitles, slide number, angle arcs, dimensions, supports, axis glyph |
| Slate         | `#6B6D70` | TUP grey (mid). Footer text only |
| Steel         | `#8C8E90` | TUP grey (light). Hairline rules, extension lines, reference lines, ground hatching. Never used for text |
| Mist          | `#E4E5E6` | TUP grey (pale). Rigid-body fill in diagrams, instructor line on the title slide |
| White         | `#FFFFFF` | Slide background, text on Cardinal |
| Drafting Blue | `#1F4E8C` | **The one secondary accent.** Reaction forces in diagrams, and hyperlinks (DOIs/URLs) |

Why a secondary accent: a free-body diagram has three force categories that must be told apart at a glance. Red
against blue is distinguishable under the common colour-vision deficiencies, and blue is also the expected hyperlink
colour. Blue is never used for decoration or for body text emphasis.

## 3. PowerPoint theme colours

Theme name: `TUP Engineering`. Set these in `ppt/theme/theme1.xml` (`a:clrScheme`).

| Slot     | Hex       | Name |
|----------|-----------|------|
| dk1      | `#1A1A1A` | Ink |
| lt1      | `#FFFFFF` | White |
| dk2      | `#4A4B4D` | Graphite |
| lt2      | `#E4E5E6` | Mist |
| accent1  | `#A6192E` | Cardinal |
| accent2  | `#1F4E8C` | Drafting Blue |
| accent3  | `#4A4B4D` | Graphite |
| accent4  | `#8C8E90` | Steel |
| accent5  | `#6B6D70` | Slate |
| accent6  | `#7A1222` | Cardinal Deep |
| hlink    | `#1F4E8C` | Drafting Blue |
| folHlink | `#4A4B4D` | Graphite |

Theme fonts (`a:fontScheme`): major Latin = `Bahnschrift SemiBold`, minor Latin = `Segoe UI`.

## 4. Typography

**Fonts.** Bahnschrift has shipped with Windows since Windows 10 1709. On Windows its named instances (`Bahnschrift
SemiBold` and others) appear as separate family names, and the deck relies on that. **Fallback:** if the PowerPoint
render check shows a substitute font, set every heading to `Segoe UI Semibold` at the same sizes. Bahnschrift has no
italic, so headings are never italic. Office Math always uses `Cambria Math`.

**Text frames.** Every text placeholder uses `bodyPr` with `wrap="square"`, `<a:noAutofit/>` (python-pptx:
`MSO_AUTO_SIZE.NONE`), internal margins left 0, right 0, top 0.05 in and bottom 0.05 in, and left alignment.

| Role | Font | Size | Weight | Colour | Line spacing | Before / after | Bullet |
|------|------|------|--------|--------|--------------|----------------|--------|
| Title-slide lesson title | Bahnschrift SemiBold | 48 | SemiBold | White | 0.95 multiple | 0 / 0 | none |
| Title-slide course line | Segoe UI Semibold | 22 | Semibold | White | 1.0 | 0 / 0 | none |
| Title-slide week | Segoe UI | 24 | Regular | White | 1.0 | 0 / 0 | none |
| Title-slide instructor | Segoe UI | 20 | Regular | Mist | 1.0 | 0 / 0 | none |
| Section title | Bahnschrift SemiBold | 44 | SemiBold | Cardinal | 0.95 multiple | 0 / 0 | none |
| Section subtitle | Segoe UI | 24 | Regular | Graphite | exactly 30 pt | 0 / 0 | none |
| Slide title | Bahnschrift SemiBold | 32 | SemiBold | Ink | 0.95 multiple | 0 / 0 | none |
| Stage label | Segoe UI Semibold | 20 | Semibold | Cardinal | 1.0 | 0 / 0 | none |
| Body level 1 | Segoe UI | 24 | Regular | Ink | exactly 30 pt | 10 pt / 0 | `•` U+2022, Segoe UI, Cardinal, 100%; marL 0.32 in, indent −0.32 in |
| Body level 2 | Segoe UI | 20 | Regular | Graphite | exactly 26 pt | 4 pt / 0 | `–` U+2013, Segoe UI, Graphite, 100%; marL 0.80 in, indent −0.32 in |
| Emphasis in body | Segoe UI Semibold | as parent | Semibold | as parent | as parent | — | — |
| Display equation | Cambria Math | 24 | Regular (math italic for variables) | Ink | **1.0 multiple, never exact** | 8 pt / 8 pt | none (`buNone`); marL 0.32 in, indent 0 |
| Answer equation | Cambria Math | 24 | Regular | Cardinal | 1.0 multiple | 8 pt / 8 pt | none; wrapped in OMML `m:borderBox` |
| References entry | Segoe UI | 20 | Regular | Ink | exactly 24 pt | 8 pt / 0 | none; hanging indent: marL 0.50 in, indent −0.50 in |
| Footer text | Segoe UI | 12 | Regular | Slate | 1.0 | 0 / 0 | none |
| Slide number | Segoe UI Semibold | 14 | Semibold | Graphite | 1.0 | 0 / 0 | none |
| Speaker notes | Segoe UI | 14 | Regular | Ink | 1.15 multiple | 0 / 6 pt | none |

**Display equations.** Each equation is its own paragraph inside the body placeholder, as a native OMML `m:oMathPara`
with `m:jc m:val="left"`. The paragraph is left-aligned, so the equation starts where L1 bullet text starts
(0.32 in), which lines up with the text it explains. Size and colour are set on the math runs (`a:rPr sz="2400"`,
solid fill Ink). Exact line spacing would clip fractions, so equation paragraphs always use the 1.0 multiple. Write
vectors in bold upright and scalars in italic, and use `×` and `−` (U+2212). The final result of a worked problem is
the only boxed and red equation on its slide. Use a unit with a no-break space before it (`F = 520 N`).

**Text conventions.** Use sentence case for every title and label, curly quotes, an en dash for ranges (`3–5`), and
one space after a full stop. Write numbers and units with a no-break space (U+00A0) between them.

## 5. Master (applies to every layout unless the layout says otherwise)

- Background: solid White.
- **Title rule** (fixed, on the master): a Steel line, 0.75 pt, from (0.75, 1.45) to (12.583, 1.45). On top of it is a
  Cardinal rectangle with no outline at (0.75, 1.42, 1.20, 0.06).
- **Footer rule** (fixed): a Steel line, 0.75 pt, from (0.75, 6.95) to (12.583, 6.95).
- **Footer** (`ftr`, idx 11): (0.75, 7.00, 10.20, 0.35), anchored middle. The text is `{course_code}: {lesson_title}`,
  for example `ES 211: Equilibrium of a Particle in Two Dimensions`.
- **Slide number** (`sldNum`, idx 12): (11.583, 7.00, 1.00, 0.35), right-aligned, anchored middle. It holds a
  slide-number field only.
- Date placeholder: none. Delete it from the master and every layout.
- Show the footer and slide number on every slide except the title slide. python-pptx does not copy footer or
  slide-number placeholders to new slides, so the generator must clone the layout's `ftr` and `sldNum` elements into
  each slide and fill the footer text.
- Why the footer text is smaller than 20 pt: it is navigation metadata that students do not need to read during the
  lecture. The slide number, which students do use ("go back to slide 14"), is 14 pt Semibold Graphite (8.73:1).
- Margins: 0.75 in left and right, 0.40 in top. The content area runs from y = 1.70 to y = 6.80.
- Unused placeholders: the generator deletes any empty placeholder (for example, an unused picture placeholder) from
  the slide, so no "Click to add" prompt is left behind.

## 6. Layouts

Layout names are shown in quotes. Placeholder types follow PowerPoint (`title`, `ctrTitle`, `body`, `pic`). Custom
indices start at 13. Line counts assume the body styles in §4. **Lines** means rendered lines after wrapping. A
display equation counts as 2 lines, or 3 if it has stacked fractions over two levels.

### 6.1 "Title" (layout 1)
- Background: solid Cardinal. Hide the master title rule and footer rule (`showMasterSp="0"`). No footer or number.
- Course line (`body`, idx 13): (0.75, 0.70, 11.833, 0.50), anchored top. Example: `ES 211 Statics of Rigid Bodies`.
- Lesson title (`ctrTitle`, idx 0): (0.75, 1.90, 10.80, 2.80), **anchored bottom**. At most 3 lines (about 32
  characters per line).
- Fixed White line, 1.0 pt, from (0.75, 4.95) to (12.583, 4.95).
- Week (`body`, idx 14): (0.75, 5.15, 6.00, 0.45). Example: `Week 4`.
- Instructor (`body`, idx 15): (0.75, 5.65, 11.833, 0.80). At most 2 lines. Example: `Engr. A. Reyes, Department of
  Mechanical Engineering, TUP Manila`.

### 6.2 "Section header" (layout 2)
- Background: White. Hide the master title rule; keep the footer rule, footer and number.
- Fixed Cardinal rectangle, no outline: (0, 0, 0.40, 7.50). This is the full-height section band.
- Title (`title`, idx 0): (1.10, 2.20, 11.00, 1.80), **anchored bottom**. At most 2 lines. Examples: `Worked problem`,
  `Quiz`.
- Subtitle (`body`, idx 1): (1.10, 4.20, 11.00, 1.40), anchored top. At most 3 lines. Optional; delete it if empty.
  Example: `Crate held by two cables`.
- Fixed Cardinal rectangle: (1.10, 4.02, 1.20, 0.06). This lead segment repeats the title-rule motif.

### 6.3 "Content" (layout 3)
- Title (`title`, idx 0): (0.75, 0.40, 11.833, 0.95), **anchored bottom** so the gap to the rule never changes. Aim for
  1 line; at most 2 (about 50 characters per line).
- Body (`body`, idx 1): (0.75, 1.70, 11.833, 5.10), anchored top. About 70 characters per L1 line.
- **At most 9 lines** at 24 pt, counting each L2 line as one line and each equation as described above. If there are
  more, split onto a slide titled `{title} (continued)`.

### 6.4 "Content and diagram" (layout 4)
- Title: the same as 6.3.
- Body (`body`, idx 1): (0.75, 1.70, 5.70, 5.10), anchored top. About 33 characters per L1 line. **At most 9 lines.**
- Diagram (`pic`, idx 16): (6.75, 1.70, 5.833, 5.10). The picture is fitted inside the placeholder with its aspect
  ratio kept and is not cropped. Alt text (`descr`) comes from the lesson spec.

### 6.5 "Worked stage and diagram" (layout 5) and 6.6 "Worked stage" (layout 6)
- Title: the same as 6.3. It holds the problem name, for example `Worked problem 2: crate on two cables`. It stays the
  same on every stage slide of that problem.
- **Stage label** (`body`, idx 13): (0.75, 1.55, 8.00, 0.40), anchored top, Stage label style, 1 line. The text is
  `Stage {n} of {N}: {stage name}`, for example `Stage 1 of 3: Free-body diagram`.
- Layout 5 body (`body`, idx 1): (0.75, 2.05, 5.70, 4.75). **At most 8 lines.** Diagram (`pic`, idx 16):
  (6.75, 2.05, 5.833, 4.75).
- Layout 6 body (`body`, idx 1): (0.75, 2.05, 11.833, 4.75). **At most 8 lines.** Use this layout when the stage has no
  diagram.
- When a stage overflows, continue it on another slide with the same label plus ` (continued)`.

### 6.7 "Summary" (layout 7)
- Hide the master title rule (`showMasterSp="0"`); keep the footer rule, footer and number by placing the same
  footer rule and placeholders on this layout.
- Title (`title`, idx 0): (0.75, 0.40, 3.10, 1.60), **anchored top**. The text is usually `Summary`.
- Fixed Cardinal rectangle: (0.75, 2.10, 1.20, 0.06).
- Fixed Steel line, 0.75 pt, from (4.10, 0.40) to (4.10, 6.80). This vertical hairline separates the title column.
- Body (`body`, idx 1): (4.40, 0.40, 8.183, 6.40), anchored top. L1 only, with no equations unless one is the lesson's
  central result. About 48 characters per line. **At most 12 lines**, and no more than 6 points.

### 6.8 "References" (layout 8)
- Title: the same as 6.3, with the text `References` (and `References (continued)` on extra slides).
- Body (`body`, idx 1): (0.75, 1.70, 11.833, 5.10), References entry style, APA 7, hanging indent 0.50 in, no
  bullets, about 78 characters per line. **At most 14 lines.** That is usually 4 references of 3 lines each, or 5 of
  2 lines. Never split one reference across two slides.
- **Size: 20 pt, not smaller.** Students copy these references down. A smaller size would fit about one more entry
  per slide, which is not worth breaking the 20 pt rule. DOIs are live hyperlinks in Drafting Blue.

## 7. Diagram style (matplotlib, SVG plus 300 dpi PNG)

**Canvas.** Make the figure the exact size of the target placeholder: 5.833 × 5.10 in for layout 4, or
5.833 × 4.75 in for layout 5. Do **not** save with `bbox_inches="tight"`, so 1 pt in matplotlib is 1 pt on the slide.
Use `ax.set_aspect("equal")` and `ax.axis("off")`. Do not add a figure title, grid or frame. Use a White background
(`facecolor="#FFFFFF"`, not transparent) so the PNG reads the same anywhere. Set `svg.fonttype = "none"` so labels
stay text. Insert the PNG; keep the SVG next to it for editing.

**Fonts.** Use `font.family = "Segoe UI"` for numbers and units, and `mathtext.fontset = "custom"` with
`mathtext.rm = "Cambria"`, `mathtext.it = "Cambria:italic"` and `mathtext.bf = "Cambria:bold"` for symbols.
Force and support labels are **20 pt**. Angle and dimension values are **18 pt** (the smallest size allowed in a
diagram). Keep at least 0.08 in between any label and any line.

| Element | Colour | Weight / style |
|---------|--------|----------------|
| Particle | Ink | filled dot, 0.14 in diameter |
| Rigid body | Mist fill, Ink outline | 1.5 pt outline, square corners |
| Cable, rod or member (free-body boundary) | Ink | 1.5 pt solid; hidden edges 1.0 pt dashed (4, 3) |
| **Known force** (applied loads, weight) | Ink `#1A1A1A` | 2.5 pt shaft; label is the magnitude and unit, upright: `400 N` |
| **Unknown force** | Cardinal `#A6192E` | 2.5 pt shaft; label is the symbol only, italic: $F_{AB}$; the assumed sense is drawn |
| **Reaction force** (at a removed support) | Drafting Blue `#1F4E8C` | 2.5 pt shaft; label is the symbol: $A_x$, $A_y$, $M_A$ |
| Force components | same colour as the parent force | 1.5 pt, dashed (4, 3), parent arrow kept solid |
| Moment | the force category's colour | 2.0 pt circular arc of 300°, radius 0.35 in, one arrowhead |
| Arrowheads (forces) | same as shaft | filled triangle, length 0.16 in, full width 0.10 in (`"-\|>"` style; tune `head_length`, `head_width` and `mutation_scale` until the rendered head measures this size at 100%) |
| Angle arc | Graphite | 1.0 pt arc, radius 0.45 in, no arrowheads; the value is placed at 0.62 in radius on the bisector |
| Angle reference line | Steel | 1.0 pt dashed (4, 3), 0.7 in long |
| Dimension line | Graphite | 1.0 pt, open arrowheads at both ends (`"<->"`), value centred above the line, upright text |
| Extension line | Steel | 0.75 pt; 0.05 in gap from the object; extends 0.08 in past the dimension line |
| Supports (in the space diagram only) | Graphite | 1.25 pt; ground hatching is Steel 0.75 pt at 45° with 0.06 in spacing |
| Coordinate glyph | Graphite | two 1.25 pt arrows, 0.60 in long, from a common origin at the lower left; labels are italic $x$, $y$ at 20 pt; rotated axes are labelled $x'$, $y'$ |

**Conventions.**
- Tension forces are drawn pulling away from the particle, with the tail at the point of application. Pushes and
  compression are drawn with the head at the point.
- A free-body diagram shows the isolated body only. Every removed support is replaced by blue reactions.
- Slopes may be given as a small slope triangle (Graphite, 1.0 pt, 18 pt numbers) instead of an angle.
- Colour is never the only cue. Known forces show a magnitude, unknown forces show a bare symbol, and reactions sit at
  supports.
- On the first free-body diagram of a deck, add a one-line key along the bottom edge (18 pt): Ink `known`,
  Cardinal `unknown`, Blue `reaction`, each with a short arrow sample. Also explain the convention in that slide's
  speaker notes.

## 8. Contrast (WCAG 2.x relative luminance)

| Foreground | Background | Ratio | Use | Requirement |
|------------|------------|-------|-----|-------------|
| Ink `#1A1A1A` | White | 17.40:1 | titles, body, equations, known forces | 4.5 ✔ |
| Graphite `#4A4B4D` | White | 8.73:1 | L2 text, subtitle, slide number, arcs, dimensions | 4.5 ✔ |
| Slate `#6B6D70` | White | 5.19:1 | footer text (12 pt) | 4.5 ✔ |
| Cardinal `#A6192E` | White | 7.50:1 | stage label, section title, bullets, answers, unknown forces | 4.5 ✔ |
| Drafting Blue `#1F4E8C` | White | 8.31:1 | hyperlinks, reaction forces | 4.5 ✔ |
| Cardinal Deep `#7A1222` | White | 10.84:1 | chart series only | 4.5 ✔ |
| White | Cardinal `#A6192E` | 7.50:1 | title-slide text, course line, week | 4.5 ✔ |
| Mist `#E4E5E6` | Cardinal `#A6192E` | 5.95:1 | title-slide instructor line (20 pt) | 4.5 ✔ |
| Ink `#1A1A1A` | Mist `#E4E5E6` | 13.80:1 | a label inside a rigid body | 4.5 ✔ |
| Graphite `#4A4B4D` | Mist `#E4E5E6` | 6.92:1 | a dimension inside a body | 4.5 ✔ |
| Steel `#8C8E90` | White | 3.29:1 | hairlines, extension and reference lines (non-text only) | 3.0 ✔ |
| Mist `#E4E5E6` | White | 1.26:1 | rigid-body fill; decorative, always outlined in Ink | n/a (the shape is defined by the 17.40:1 outline) |
| Cardinal | Ink | 2.32:1 | unknown vs known force (luminance difference only) | n/a; separated by hue and label type |
| Cardinal | Drafting Blue | 1.11:1 | unknown vs reaction | n/a; separated by hue (red vs blue holds under protan/deutan) and location |
