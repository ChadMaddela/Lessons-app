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
from PIL import ImageFont
from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.opc.package import Part
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

from engine import design as d
from engine import omml
from engine.citations import apa7, sort_key
from engine.diagrams import DRAWERS
from engine.problems import solve
from engine.spec import Item, Lesson, Slide

TOKEN = re.compile(r"\[\[(\w+)\.(\w+)(?:\|([^\]]+))?\]\]")
INLINE_MATH = re.compile(r"\$([^$]+)\$")
NUMBER_UNIT = re.compile(r"(\d)\s+(N|kN|m|mm|N/m|kN/m|N·m|kg|s)\b")
SVG_EXT_URI = "{96DAC541-7B7A-43D3-8B79-37D633B846F1}"
ASVG_NS = "http://schemas.microsoft.com/office/drawing/2016/SVG/main"
FONT_DIR = Path(r"C:\Windows\Fonts")
EMU_PER_PT = 12700


@dataclass
class PlannedSlide:
    source: Slide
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


def item_lines(item: Item, body_width_in: float) -> int:
    if item.eq is not None:
        return 3 if "\\frac" in item.eq else 2
    size = d.BODY_L1_PT if item.level == 0 else d.BODY_L2_PT
    indent_in = 0.32 if item.level == 0 else 0.80
    return wrapped_lines(item.text or "", size, (body_width_in - indent_in) * 72)


# ---------- planning ----------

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


def plan(lesson: Lesson, solved: dict, report: BuildReport) -> list[PlannedSlide]:
    planned: list[PlannedSlide] = []
    for slide in lesson.slides:
        layout = layout_for(slide)
        items = [resolve_item(i, solved) for i in slide.body]
        if layout not in BODY_WIDTH:
            planned.append(PlannedSlide(slide, layout, slide.title, items))
            continue
        limit, width = d.MAX_LINES[layout], BODY_WIDTH[layout]
        chunk: list[Item] = []
        used = 0
        for item in items:
            n = item_lines(item, width)
            if chunk and used + n > limit:
                planned.append(PlannedSlide(slide, layout, slide.title, chunk, continued=bool(planned and planned[-1].source is slide)))
                report.splits.append(f"slide {slide.id} split: more than {limit} lines")
                chunk, used = [], 0
            chunk.append(item)
            used += n
        planned.append(PlannedSlide(slide, layout, slide.title, chunk,
                                    continued=bool(planned and planned[-1].source is slide)))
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
    tx = clear_paragraphs(shape.text_frame)
    p = etree.SubElement(tx, qn("a:p"))
    add_run(p, text)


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


def insert_diagram(slide, kind: str, values: dict, box: d.Box, out_dir: Path, caption: str, name: str) -> None:
    svg, png = DRAWERS[kind](values, box, out_dir / name)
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
    cited = {src for c in lesson.claims for src in c.sources}
    refs = sorted((r for r in lesson.references if r.id in cited), key=sort_key)
    tx = clear_paragraphs(shape.text_frame)
    for ref in refs:
        p = etree.SubElement(tx, qn("a:p"))
        for text, italic in apa7(ref):
            if ref.url and text.strip() == ref.url:
                add_run(p, " ")
                rid = slide.part.relate_to(ref.url, RT.HYPERLINK, is_external=True)
                add_run(p, ref.url, link_rid=rid)
            else:
                add_run(p, text, italic=italic)


# ---------- build ----------

def build_deck(lesson: Lesson, template: Path, out_path: Path, work_dir: Path) -> BuildReport:
    report = BuildReport(out_path)
    solved = {p.id: solve(p.template, p.params) for p in lesson.problems}
    diagrams = {dg.id: dg for dg in lesson.diagrams}
    prs = Presentation(str(template))
    layouts = {layout.name: layout for layout in prs.slide_layouts}
    footer_text = f"{lesson.course.code}: {lesson.title}"

    for ps in plan(lesson, solved, report):
        src, layout = ps.source, layouts[ps.layout]
        slide = prs.slides.add_slide(layout)
        title = ps.title + (" (continued)" if ps.continued else "")

        if ps.layout == d.LAYOUT_TITLE:
            set_text(placeholder(slide, d.IDX_TITLE), lesson.title)
            set_text(placeholder(slide, d.IDX_COURSE), lesson.course.title.replace(" - ", " \u2013 "))
            set_text(placeholder(slide, d.IDX_WEEK), f"Week {lesson.week}")
            set_text(placeholder(slide, d.IDX_INSTRUCTOR), lesson.course.instructor)
        else:
            set_text(placeholder(slide, d.IDX_TITLE), title)
            add_footer(slide, layout, footer_text)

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
            dg = diagrams[src.diagram]
            values = solved[dg.problem] if dg.problem else {}
            insert_diagram(slide, dg.kind, values, box, work_dir / "diagrams", dg.caption, f"{src.id}-{dg.id}")

        set_notes(slide, src.notes)
        report.slides += 1

    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))
    return report
