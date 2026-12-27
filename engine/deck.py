"""Render a lesson spec into a .pptx deck, using only the template's layouts and placeholders.

One direction only: spec -> deck. Numbers come from the problem solvers, references from the
citation formatter. Text never shrinks: a slide that would overflow is split into continuations.
"""

from __future__ import annotations

import copy
import re
from dataclasses import dataclass, field
from pathlib import Path

from lxml import etree
from PIL import Image, ImageFont
from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.opc.package import Part
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

from engine import design as d
from engine import (angular, concepts, dynamics, elastic, figures, fluids, gravity, kinematics, measure, momentum,
                    electric, omml, oscillation, rigid, rotation, thermal, vectors, waves)
from engine.citations import apa7, sort_key
from engine.particle import Force, Model, answer_latex, equation_latex, numeric_x_check
from engine.spec import Item, Lesson, Slide
from engine.templates import solve_problem

TOKEN = re.compile(r"\[\[(\w+)\.(\w+)(?:\|([^\]]+))?\]\]")
INLINE_MATH = re.compile(r"\$([^$]+)\$")
NUMBER_UNIT = re.compile(r"(\d)\s+(N|kN|m|mm|N/m|kN/m|N·m|kg|s)\b")
SVG_EXT_URI = "{96DAC541-7B7A-43D3-8B79-37D633B846F1}"
ASVG_NS = "http://schemas.microsoft.com/office/drawing/2016/SVG/main"
FONT_DIR = Path(r"C:\Windows\Fonts")
ASSETS = Path(__file__).resolve().parent.parent / "assets"
MIN_FIGURE_PX = 1600  # reused figures narrower than this are enlarged (Lanczos) before placing
EMU_PER_PT = 12700


@dataclass
class PlannedSlide:
    source: VSlide
    layout: str
    title: str
    body: list[Item] = field(default_factory=list)
    continued: bool = False


@dataclass
class BuildReport:
    path: Path
    slides: int = 0
    splits: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    models: dict = field(default_factory=dict)
    solved: dict = field(default_factory=dict)


# ---------- text helpers ----------

def fill_tokens(text: str, solved: dict[str, dict[str, float]]) -> str:
    def repl(m: re.Match) -> str:
        problem, name, fmt = m.group(1), m.group(2), m.group(3) or "g"
        return format(solved[problem][name], fmt)
    return TOKEN.sub(repl, text)


def typeset(text: str) -> str:
    """No-break space between a number and its unit; true minus sign before digits."""
    text = NUMBER_UNIT.sub(lambda m: f"{m.group(1)}\u00a0{m.group(2)}", text)
    return re.sub(r"(?<![\w-])-(?=\d)", "\u2212", text)


# ---------- line estimate (PowerPoint re-measures after rendering) ----------

_fonts: dict[int, ImageFont.FreeTypeFont] = {}


def _font(size: int) -> ImageFont.FreeTypeFont:
    if size not in _fonts:
        _fonts[size] = ImageFont.truetype(str(FONT_DIR / "segoeui.ttf"), size)
    return _fonts[size]


def wrapped_lines(text: str, size_pt: int, width_pt: float) -> int:
    plain = INLINE_MATH.sub(lambda m: re.sub(r"[{}_\\^]", "", m.group(1)), text)
    font, lines, current = _font(size_pt), 1, ""
    for word in plain.split():
        trial = f"{current} {word}".strip()
        if font.getlength(trial) <= width_pt:
            current = trial
        else:
            lines += 1
            current = word
    return lines


def item_lines(item: Item, body_width_in: float) -> float:
    """Estimated height in body lines. PowerPoint re-measures every slide after rendering."""
    if item.eq is not None:
        return 2.0 if "\\frac" in item.eq or "\\sqrt" in item.eq else 1.2
    size = d.BODY_L1_PT if item.level == 0 else d.BODY_L2_PT
    indent_in = 0.32 if item.level == 0 else 0.80
    return wrapped_lines(item.text or "", size, (body_width_in - indent_in) * 72)


# ---------- planning ----------

@dataclass
class Figure:
    kind: str            # "space", "fbd", "concept:<name>" or "image:<path under assets/>"
    caption: str
    problem: str | None = None
    with_key: bool = False
    credit: str | None = None  # licence credit for a reused figure; replaces the footer on its slide
    params: dict = field(default_factory=dict)  # drawing values for a concept drawer (computed in code)


@dataclass
class VSlide:
    """One slide before overflow splitting. Problem slides expand into four of these."""
    id: str
    layout: str
    title: str
    notes: str
    minutes: float
    subtitle: str | None = None
    stage: str | None = None
    body: list[Item] = field(default_factory=list)
    figure: Figure | None = None


def layout_for(slide: Slide) -> str:
    return {
        "title": d.LAYOUT_TITLE,
        "section": d.LAYOUT_SECTION,
        "content": d.LAYOUT_CONTENT,
        "content_diagram": d.LAYOUT_CONTENT_DIAGRAM,
        "stage": d.LAYOUT_STAGE_DIAGRAM if slide.diagram else d.LAYOUT_STAGE,
        "summary": d.LAYOUT_SUMMARY,
        "references": d.LAYOUT_REFERENCES,
    }[slide.layout]


BODY_WIDTH = {
    d.LAYOUT_CONTENT: d.BODY_FULL.width,
    d.LAYOUT_CONTENT_DIAGRAM: d.BODY_LEFT.width,
    d.LAYOUT_STAGE_DIAGRAM: d.STAGE_BODY_LEFT.width,
    d.LAYOUT_STAGE: d.STAGE_BODY_FULL.width,
    d.LAYOUT_SUMMARY: 8.183,
}


def _join(names: list[str]) -> str:
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def _known_phrase(f: Force) -> str:
    n = f"{f.magnitude:.0f} N"  # no-break space: a value never wraps away from its unit
    if f.kind == "weight":
        return f"the {n} weight"
    if f.kind == "pulley":
        return f"${f.label}$ = {n} (set by the weight over the pulley)"
    return f"${f.label}$ = {n}"


def stage1_items(model: Model) -> list[Item]:
    parts = model.particles
    noun = parts[0].noun
    if len(parts) == 1:
        first = f"Isolate {noun} {parts[0].name}."
    else:
        first = f"Isolate {noun}s {_join([p.name for p in parts])}, each on its own diagram."
    forces = {f.key: f for p in parts for f in p.forces}
    known = [f for f in forces.values() if f.magnitude is not None]
    unknown = [f"${f.label}$" for f in forces.values() if f.magnitude is None]
    unknown += [f"${f.angle_label}$" for f in forces.values() if f.direction is None and f.angle_key]
    unknown += [f"${k}$" for k in model.extra_unknowns]
    n_eq = 2 * len(parts) + len(model.relations)
    items = [Item(text=first)]
    if known:
        items.append(Item(text="Known: " + _join([_known_phrase(f) for f in known]) + "."))
    items.append(Item(text="Unknown: " + _join(unknown) + "."))
    if model.stage3 is None:
        items.append(Item(text=f"{len(unknown)} unknowns and {n_eq} equations: the problem can be solved.", level=1))
    else:
        items.append(Item(text="Keep $W$ as a symbol and find each tension as a multiple of it.", level=1))
    return items


def stage2_items(model: Model) -> list[Item]:
    items: list[Item] = []
    many = len(model.particles) > 1
    if not many:
        items.append(Item(text="Sum the forces in x, then in y:"))
    for p in model.particles:
        if many:
            items.append(Item(text=f"{p.noun.capitalize()} {p.name}:"))
        items.append(Item(eq=equation_latex(p, "x")))
        items.append(Item(eq=equation_latex(p, "y")))
    for latex, _ in model.relations:
        items.append(Item(text="Spring law:"))
        items.append(Item(eq=latex))
    has_angle = any(f.direction is None for p in model.particles for f in p.forces)
    if has_angle:
        items.append(Item(text="Divide one equation by the other to find $\\tan\\theta$ first."))
    else:
        items.append(Item(text="Solve the equations simultaneously."))
    return items


def stage3_items(model: Model, values: dict, checks: list[Item], pid: str, solved: dict) -> list[Item]:
    if model.stage3 is not None:
        items = [Item.model_validate(x) for x in model.stage3(values)]
    else:
        answers = list(model.answers)
        items = []
        for i in range(0, len(answers), 2):
            chunk = Model(particles=[], answers=answers[i:i + 2])
            items.append(Item(eq=answer_latex(chunk, values), answer=True))
        if model.check is not None:
            items += [Item.model_validate(x) for x in model.check(values)]
        else:
            items.append(Item(text=f"Check: the x equation of {model.particles[0].noun} {model.particles[0].name} balances."))
            items.append(Item(eq=numeric_x_check(model.particles[0], values)))
    items += [resolve_item(c, solved) for c in checks]
    return items


def expand(lesson: Lesson, solved: dict, models: dict) -> list[VSlide]:
    out: list[VSlide] = []
    first_fbd = True
    diagrams = {dg.id: dg for dg in lesson.diagrams}
    for s in lesson.slides:
        notes = fill_tokens(s.notes, solved)
        if s.layout != "problem":
            figure = None
            if s.diagram:
                dg = diagrams[s.diagram]
                figure = Figure(dg.kind, dg.caption, dg.problem, credit=dg.credit, params=dict(dg.params))
            out.append(VSlide(s.id, layout_for(s), s.title, notes, s.minutes, s.subtitle, s.stage,
                              [resolve_item(i, solved) for i in s.body], figure))
            continue
        model, values = models[s.problem], solved[s.problem]
        m = s.minutes
        statement = [resolve_item(i, solved) for i in s.body]
        caption = fill_tokens(f"Space diagram for {s.title}", solved)
        out.append(VSlide(f"{s.id}a", d.LAYOUT_CONTENT_DIAGRAM, s.title, notes, round(m * 0.2, 2),
                          body=statement, figure=Figure("space", caption, s.problem)))
        out.append(VSlide(f"{s.id}b", d.LAYOUT_STAGE_DIAGRAM, s.title, fill_tokens(s.stage_notes[0], solved),
                          round(m * 0.3, 2), stage="Stage 1 of 3: Free-body diagram", body=stage1_items(model),
                          figure=Figure("fbd", f"Free-body diagram for {s.title}", s.problem, with_key=first_fbd)))
        first_fbd = False
        out.append(VSlide(f"{s.id}c", d.LAYOUT_STAGE, s.title, fill_tokens(s.stage_notes[1], solved),
                          round(m * 0.3, 2), stage="Stage 2 of 3: Equations of equilibrium", body=stage2_items(model)))
        out.append(VSlide(f"{s.id}d", d.LAYOUT_STAGE, s.title, fill_tokens(s.stage_notes[2], solved),
                          round(m * 0.2, 2), stage="Stage 3 of 3: Solve and check",
                          body=stage3_items(model, values, s.checks, s.problem, solved)))
    return out


def plan(vslides: list[VSlide], report: BuildReport) -> list[PlannedSlide]:
    planned: list[PlannedSlide] = []
    for vs in vslides:
        if vs.layout not in BODY_WIDTH:
            planned.append(PlannedSlide(vs, vs.layout, vs.title, vs.body))
            continue
        limit, width = d.MAX_LINES[vs.layout], BODY_WIDTH[vs.layout]
        chunk: list[Item] = []
        used = 0
        for item in vs.body:
            n = item_lines(item, width)
            if chunk and used + n > limit:
                planned.append(PlannedSlide(vs, vs.layout, vs.title, chunk,
                                            continued=bool(planned and planned[-1].source is vs)))
                report.splits.append(f"slide {vs.id} split: more than {limit} lines")
                chunk, used = [], 0
            chunk.append(item)
            used += n
        planned.append(PlannedSlide(vs, vs.layout, vs.title, chunk,
                                    continued=bool(planned and planned[-1].source is vs)))
    return planned


def resolve_item(item: Item, solved: dict) -> Item:
    data = item.model_dump()
    if item.text is not None:
        data["text"] = typeset(fill_tokens(item.text, solved))
    if item.eq is not None:
        data["eq"] = fill_tokens(item.eq, solved)
    return Item.model_validate(data)


# ---------- slide filling ----------

def placeholder(slide, idx: int):
    for ph in slide.placeholders:
        if ph.placeholder_format.idx == idx:
            return ph
    raise KeyError(f"placeholder idx {idx} not on layout {slide.slide_layout.name}")


def remove_shape(shape) -> None:
    el = shape._element
    el.getparent().remove(el)


def clear_paragraphs(text_frame) -> etree._Element:
    tx = text_frame._txBody
    for p in tx.findall(qn("a:p")):
        tx.remove(p)
    return tx


def text_paragraph(text: str, level: int, size: int, color: str) -> etree._Element:
    p = etree.Element(qn("a:p"))
    if level:
        etree.SubElement(p, qn("a:pPr"), lvl=str(level))
    pos = 0
    for m in INLINE_MATH.finditer(text):
        if m.start() > pos:
            add_run(p, text[pos:m.start()])
        p.append(omml.inline_math(m.group(1), size, color))
        pos = m.end()
    if pos < len(text):
        add_run(p, text[pos:])
    return p


def add_run(p: etree._Element, text: str, italic: bool = False, link_rid: str | None = None) -> None:
    r = etree.SubElement(p, qn("a:r"))
    rpr = etree.SubElement(r, qn("a:rPr"), lang="en-US", dirty="0")
    if italic:
        rpr.set("i", "1")
    if link_rid:
        etree.SubElement(rpr, qn("a:solidFill")).append(etree.Element(qn("a:srgbClr"), val=d.BLUE))
        rpr.set("u", "sng")
        etree.SubElement(rpr, qn("a:hlinkClick")).set(qn("r:id"), link_rid)
    etree.SubElement(r, qn("a:t")).text = text


def fill_body(shape, items: list[Item]) -> None:
    tx = clear_paragraphs(shape.text_frame)
    for item in items:
        if item.eq is not None:
            color = d.CARDINAL if item.answer else d.INK
            tx.append(omml.equation_paragraph(item.eq, d.EQ_PT, color, mar_l_emu=round(0.32 * 914400),
                                              boxed=item.answer))
        else:
            size = d.BODY_L1_PT if item.level == 0 else d.BODY_L2_PT
            color = d.INK if item.level == 0 else d.GRAPHITE
            tx.append(text_paragraph(item.text or "", item.level, size, color))


def set_text(shape, text: str) -> None:
    """One paragraph; a "\\n" in the text becomes a line break (for a title that must break at a set place)."""
    tx = clear_paragraphs(shape.text_frame)
    p = etree.SubElement(tx, qn("a:p"))
    for k, part in enumerate(text.split("\n")):
        if k:
            etree.SubElement(p, qn("a:br"))
        add_run(p, part)


def add_footer(slide, layout, footer_text: str) -> None:
    """python-pptx does not copy footer and slide-number placeholders; clone them from the layout."""
    tree = slide.shapes._spTree
    for ph in layout.placeholders:
        if ph.placeholder_format.idx in (d.IDX_FOOTER, d.IDX_SLDNUM):
            el = copy.deepcopy(ph._element)
            el.find(qn("p:spPr")).clear()  # inherit geometry from the layout
            lst = el.find(f"{qn('p:txBody')}/{qn('a:lstStyle')}")
            if lst is not None:
                lst.clear()
            tree.append(el)
            if ph.placeholder_format.idx == d.IDX_FOOTER:
                tx = el.find(qn("p:txBody"))
                for p in tx.findall(qn("a:p")):
                    tx.remove(p)
                p = etree.SubElement(tx, qn("a:p"))
                add_run(p, footer_text)


def draw_figure(fig: Figure, models: dict, solved: dict, box: d.Box, stem: Path) -> tuple[Path | None, Path]:
    if fig.kind.startswith("image:"):
        return None, flat_png(ASSETS / fig.kind.split(":", 1)[1], stem)
    if fig.kind == "space":
        return figures.space_diagram(models[fig.problem], solved[fig.problem], box, stem)
    if fig.kind == "fbd":
        return figures.fbd(models[fig.problem], solved[fig.problem], box, stem, with_key=fig.with_key)
    if fig.kind.startswith("concept:"):
        name = fig.kind.split(":", 1)[1]
        drawer = (figures.CONCEPTS.get(name) or rigid.DRAWERS.get(name) or elastic.DRAWERS.get(name)
                  or gravity.DRAWERS.get(name) or fluids.DRAWERS.get(name) or measure.DRAWERS.get(name)
                  or vectors.DRAWERS.get(name)
                  or kinematics.DRAWERS.get(name) or dynamics.DRAWERS.get(name) or momentum.DRAWERS.get(name)
                  or rotation.DRAWERS.get(name) or angular.DRAWERS.get(name) or oscillation.DRAWERS.get(name)
                  or waves.DRAWERS.get(name) or thermal.DRAWERS.get(name) or electric.DRAWERS.get(name)
                  or concepts.CONCEPT_DRAWERS[name])
        return drawer(box, stem, **fig.params) if fig.params else drawer(box, stem)
    raise KeyError(f"unknown diagram kind {fig.kind}")


def flat_png(src: Path, stem: Path) -> Path:
    """A reused figure, flattened onto white (book PNGs are often transparent). Small web figures are enlarged
    smoothly so the slide does not show blocky pixels."""
    out = stem.with_suffix(".png")
    out.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGBA")
    if im.width < MIN_FIGURE_PX:
        k = MIN_FIGURE_PX / im.width
        im = im.resize((MIN_FIGURE_PX, round(im.height * k)), Image.Resampling.LANCZOS)
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bg.paste(im, mask=im.split()[3])
    bg.save(out)
    return out


def fit_box(png: Path, box: d.Box) -> d.Box:
    """The largest box of the picture's own shape that fits inside the placeholder, centred. Never stretched."""
    w, h = Image.open(png).size
    k = min(box.width / w, box.height / h)
    fw, fh = w * k, h * k
    return d.Box(box.left + (box.width - fw) / 2, box.top + (box.height - fh) / 2, fw, fh)


def insert_diagram(slide, fig: Figure, models: dict, solved: dict, box: d.Box, stem: Path) -> None:
    svg, png = draw_figure(fig, models, solved, box, stem)
    caption = fig.caption
    if svg is None:
        box = fit_box(png, box)
    ph = placeholder(slide, d.IDX_PIC)
    pic = ph.insert_picture(str(png))
    pic.crop_left = pic.crop_right = pic.crop_top = pic.crop_bottom = 0
    pic.left, pic.top = Emu(round(box.left * 914400)), Emu(round(box.top * 914400))
    pic.width, pic.height = Emu(round(box.width * 914400)), Emu(round(box.height * 914400))
    pic._element.nvPicPr.cNvPr.set("descr", caption)
    sp_pr = pic._element.spPr
    if sp_pr.find(qn("a:prstGeom")) is None:
        geom = etree.SubElement(sp_pr, qn("a:prstGeom"), prst="rect")
        etree.SubElement(geom, qn("a:avLst"))
    if svg is not None:
        embed_svg(slide, pic, svg)


def embed_svg(slide, pic, svg: Path) -> None:
    """Attach the SVG as the picture's vector source; the PNG stays as the fallback."""
    package = slide.part.package
    part = Part(package.next_partname("/ppt/media/image%d.svg"), "image/svg+xml", package, svg.read_bytes())
    rid = slide.part.relate_to(part, RT.IMAGE)
    blip = pic._element.find(f".//{qn('a:blip')}")
    ext_lst = blip.find(qn("a:extLst"))
    if ext_lst is None:
        ext_lst = etree.SubElement(blip, qn("a:extLst"))
    ext = etree.SubElement(ext_lst, qn("a:ext"), uri=SVG_EXT_URI)
    svg_blip = etree.SubElement(ext, f"{{{ASVG_NS}}}svgBlip", nsmap={"asvg": ASVG_NS})
    svg_blip.set(qn("r:embed"), rid)


def set_notes(slide, notes: str) -> None:
    frame = slide.notes_slide.notes_text_frame
    frame.text = notes
    for p in frame.paragraphs:
        for r in p.runs:
            r.font.size = Pt(d.NOTES_PT)
            r.font.name = d.BODY_FONT


def fill_references(slide, lesson: Lesson, shape) -> None:
    """Sources first, then "See also": Chad's book pages that support a claim but were not its source."""
    cited = {src for c in lesson.claims for src in c.sources}
    refs = sorted((r for r in lesson.references if r.id in cited), key=sort_key)
    pages: dict[str, list[str]] = {}
    for c in lesson.claims:
        for extra in c.see_also:
            if extra.page not in pages.setdefault(extra.ref, []):
                pages[extra.ref].append(extra.page)
    see_also = sorted((r for r in lesson.references if r.id in pages and r.id not in cited), key=sort_key)
    tx = clear_paragraphs(shape.text_frame)
    for ref in refs:
        _reference_paragraph(slide, tx, ref)
    if see_also:
        p = etree.SubElement(tx, qn("a:p"))
        add_run(p, "See also")
        for ref in see_also:
            _reference_paragraph(slide, tx, ref, page_list(pages[ref.id]))


def page_list(pages: list[str]) -> str:
    """" See p. 12." or " See pp. 12, 40." (printed page numbers); pages with no printed number read "PDF page 7"."""
    def key(p: str) -> tuple[int, int, str]:
        return (0, int(p), "") if p.isdigit() else (1, 0, p)
    printed = sorted((p for p in pages if not p.startswith("PDF")), key=key)
    other = [p for p in pages if p.startswith("PDF")]
    parts = []
    if printed:
        parts.append(("p. " if len(printed) == 1 else "pp. ") + ", ".join(printed))
    parts.extend(other)
    return f" See {'; '.join(parts)}."


def _reference_paragraph(slide, tx, ref, pages: str | None = None) -> None:
    p = etree.SubElement(tx, qn("a:p"))
    segs = apa7(ref)
    for text, italic in segs:
        if ref.url and text.strip() == ref.url:
            add_run(p, " ")
            rid = slide.part.relate_to(ref.url, RT.HYPERLINK, is_external=True)
            add_run(p, ref.url, link_rid=rid)
        else:
            add_run(p, text, italic=italic)
    if pages:
        add_run(p, pages)


# ---------- build ----------

def build_deck(lesson: Lesson, template: Path, out_path: Path, work_dir: Path) -> BuildReport:
    report = BuildReport(out_path)
    models, solved = {}, {}
    for p in lesson.problems:
        models[p.id], solved[p.id] = solve_problem(p.template, p.params)
    prs = Presentation(str(template))
    layouts = {layout.name: layout for layout in prs.slide_layouts}
    footer_text = f"{lesson.course.code}: {lesson.title}"
    report.models, report.solved = models, solved

    for n, ps in enumerate(plan(expand(lesson, solved, models), report), 1):
        src, layout = ps.source, layouts[ps.layout]
        slide = prs.slides.add_slide(layout)
        title = ps.title + (" (continued)" if ps.continued else "")

        if ps.layout == d.LAYOUT_TITLE:
            # a title slide may give its own line-broken form of the lesson title
            set_text(placeholder(slide, d.IDX_TITLE), ps.title if "\n" in ps.title else lesson.title)
            set_text(placeholder(slide, d.IDX_COURSE), lesson.course.title.replace(" - ", " \u2013 "))
            set_text(placeholder(slide, d.IDX_WEEK), lesson.tag or f"Week {lesson.week}")
            set_text(placeholder(slide, d.IDX_INSTRUCTOR), lesson.course.instructor)
        else:
            set_text(placeholder(slide, d.IDX_TITLE), title)
            credit = src.figure.credit if src.figure else None
            add_footer(slide, layout, credit or footer_text)

        if ps.layout == d.LAYOUT_SECTION:
            body = placeholder(slide, d.IDX_BODY)
            if src.subtitle:
                set_text(body, src.subtitle)
            else:
                remove_shape(body)
        elif ps.layout == d.LAYOUT_REFERENCES:
            fill_references(slide, lesson, placeholder(slide, d.IDX_BODY))
        elif ps.layout != d.LAYOUT_TITLE:
            fill_body(placeholder(slide, d.IDX_BODY), ps.body)

        if ps.layout in (d.LAYOUT_STAGE, d.LAYOUT_STAGE_DIAGRAM):
            label = (src.stage or "") + (" (continued)" if ps.continued else "")
            set_text(placeholder(slide, d.IDX_STAGE), label)

        if ps.layout in (d.LAYOUT_CONTENT_DIAGRAM, d.LAYOUT_STAGE_DIAGRAM):
            box = d.PIC_RIGHT if ps.layout == d.LAYOUT_CONTENT_DIAGRAM else d.STAGE_PIC
            if src.figure is None:
                raise ValueError(f"slide {src.id}: layout {ps.layout} needs a diagram")
            insert_diagram(slide, src.figure, models, solved, box, work_dir / "diagrams" / f"{n:02d}-{src.id}")

        set_notes(slide, src.notes)
        report.slides += 1

    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))
    return report
