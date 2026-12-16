"""Build templates/tup-engineering.pptx: theme, slide master and eight layouts, per docs/DESIGN.md.

The template is a real .pptx file. Slides are generated from its layouts and placeholders only.
Run: python -m engine.template
"""

from __future__ import annotations

from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml import parse_xml
from pptx.util import Inches

from engine import design as d

NSDECL = (
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
    'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
)
EMU = 914400
TEMPLATE_PATH = Path(__file__).resolve().parent.parent / "templates" / "tup-engineering.pptx"


def emu(inches: float) -> int:
    return round(inches * EMU)


def xfrm(b: d.Box) -> str:
    return f'<a:xfrm><a:off x="{emu(b.left)}" y="{emu(b.top)}"/><a:ext cx="{emu(b.width)}" cy="{emu(b.height)}"/></a:xfrm>'


def fill(hex_: str) -> str:
    return f'<a:solidFill><a:srgbClr val="{hex_}"/></a:solidFill>'


def rpr(size: float, color: str, font: str, bold: bool = False) -> str:
    b = ' b="0"'
    return (
        f'<a:defRPr sz="{int(size * 100)}"{b} i="0" spc="0">{fill(color)}'
        f'<a:latin typeface="{font}"/><a:cs typeface="{font}"/></a:defRPr>'
    )


def ppr(level: int, *, size: float, color: str, font: str, line: str, before: float = 0, after: float = 0,
        mar_l: float = 0, indent: float = 0, bullet: str | None = None, bullet_color: str | None = None,
        algn: str = "l") -> str:
    """One a:lvlNpPr element. line is 'exact:30' (points) or 'pct:95'."""
    kind, value = line.split(":")
    ln = f'<a:spcPts val="{int(float(value) * 100)}"/>' if kind == "exact" else f'<a:spcPct val="{int(float(value) * 1000)}"/>'
    if bullet:
        bu = (f'<a:buClr><a:srgbClr val="{bullet_color}"/></a:buClr><a:buSzPct val="100000"/>'
              f'<a:buFont typeface="{d.BODY_FONT}"/><a:buChar char="{bullet}"/>')
    else:
        bu = "<a:buNone/>"
    return (
        f'<a:lvl{level}pPr marL="{emu(mar_l)}" indent="{emu(indent)}" algn="{algn}">'
        f'<a:lnSpc>{ln}</a:lnSpc><a:spcBef><a:spcPts val="{int(before * 100)}"/></a:spcBef>'
        f'<a:spcAft><a:spcPts val="{int(after * 100)}"/></a:spcAft>{bu}{rpr(size, color, font)}</a:lvl{level}pPr>'
    )


def body_pr(anchor: str = "t") -> str:
    return (f'<a:bodyPr vert="horz" wrap="square" lIns="0" tIns="{emu(0.05)}" rIns="0" bIns="{emu(0.05)}" '
            f'anchor="{anchor}" anchorCtr="0"><a:noAutofit/></a:bodyPr>')


class Shapes:
    """Collects shape XML for one spTree, numbering ids."""

    def __init__(self) -> None:
        self.items: list[str] = []
        self.next_id = 2

    def _id(self) -> int:
        self.next_id += 1
        return self.next_id - 1

    def placeholder(self, name: str, ph: str, box: d.Box, *, anchor: str = "t", lst: str = "",
                    prompt: str = "", field: bool = False) -> None:
        sid = self._id()
        if field:
            para = ('<a:p><a:fld id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum">'
                    '<a:rPr lang="en-US"/><a:t>&#8249;#&#8250;</a:t></a:fld></a:p>')
        else:
            para = f'<a:p><a:r><a:rPr lang="en-US"/><a:t>{prompt}</a:t></a:r></a:p>' if prompt else '<a:p><a:endParaRPr lang="en-US"/></a:p>'
        self.items.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            f'<p:nvPr>{ph}</p:nvPr></p:nvSpPr><p:spPr>{xfrm(box)}</p:spPr>'
            f'<p:txBody>{body_pr(anchor)}<a:lstStyle>{lst}</a:lstStyle>{para}</p:txBody></p:sp>'
        )

    def picture(self, name: str, box: d.Box) -> None:
        sid = self._id()
        self.items.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            f'<p:nvPr><p:ph type="pic" idx="{d.IDX_PIC}"/></p:nvPr></p:nvSpPr>'
            f'<p:spPr>{xfrm(box)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>'
            f'<p:txBody>{body_pr("ctr")}<a:lstStyle><a:lvl1pPr marL="0" indent="0" algn="ctr"><a:buNone/>'
            f'{rpr(18, d.SLATE, d.BODY_FONT)}</a:lvl1pPr></a:lstStyle>'
            f'<a:p><a:r><a:rPr lang="en-US"/><a:t>Diagram</a:t></a:r></a:p></p:txBody></p:sp>'
        )

    def rect(self, name: str, box: d.Box, color: str) -> None:
        sid = self._id()
        self.items.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr/><p:nvPr userDrawn="1"/></p:nvSpPr>'
            f'<p:spPr>{xfrm(box)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>{fill(color)}<a:ln><a:noFill/></a:ln></p:spPr></p:sp>'
        )

    def line(self, name: str, x1: float, y1: float, x2: float, y2: float, color: str, pt: float) -> None:
        sid = self._id()
        box = d.Box(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1))
        self.items.append(
            f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvCxnSpPr/><p:nvPr userDrawn="1"/></p:nvCxnSpPr>'
            f'<p:spPr>{xfrm(box)}<a:prstGeom prst="line"><a:avLst/></a:prstGeom>'
            f'<a:ln w="{int(pt * 12700)}" cap="flat">{fill(color)}</a:ln></p:spPr></p:cxnSp>'
        )

    def footer(self, rule: bool = True) -> None:
        """Footer and slide-number placeholders. The rule is drawn here only where the master is hidden."""
        if rule:
            self.line("Footer rule", 0.75, 6.95, 12.583, 6.95, d.STEEL, 0.75)
        self.placeholder("Footer", f'<p:ph type="ftr" sz="quarter" idx="{d.IDX_FOOTER}"/>', d.FOOTER_BOX, anchor="ctr",
                         lst=ppr(1, size=12, color=d.SLATE, font=d.BODY_FONT, line="pct:100"))
        self.placeholder("Slide number", f'<p:ph type="sldNum" sz="quarter" idx="{d.IDX_SLDNUM}"/>', d.SLDNUM_BOX,
                         anchor="ctr", lst=ppr(1, size=14, color=d.GRAPHITE, font=d.BODY_SEMIBOLD, line="pct:100", algn="r"),
                         field=True)

    def title_rule(self) -> None:
        self.line("Title rule", 0.75, 1.45, 12.583, 1.45, d.STEEL, 0.75)
        self.rect("Title rule lead", d.Box(0.75, 1.42, 1.20, 0.06), d.CARDINAL)

    def sptree(self) -> str:
        return (
            '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/>'
            '<a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>' + "".join(self.items) + "</p:spTree>"
        )


TITLE_LST = ppr(1, size=32, color=d.INK, font=d.HEADING_FONT, line="pct:95")
BODY_LST = (
    ppr(1, size=d.BODY_L1_PT, color=d.INK, font=d.BODY_FONT, line="exact:30", before=10, mar_l=0.32, indent=-0.32,
        bullet="•", bullet_color=d.CARDINAL)
    + ppr(2, size=d.BODY_L2_PT, color=d.GRAPHITE, font=d.BODY_FONT, line="exact:26", before=4, mar_l=0.80, indent=-0.32,
          bullet="–", bullet_color=d.GRAPHITE)
)
REF_LST = ppr(1, size=d.REF_PT, color=d.INK, font=d.BODY_FONT, line="exact:24", before=8, mar_l=0.50, indent=-0.50)
STAGE_LST = ppr(1, size=20, color=d.CARDINAL, font=d.BODY_SEMIBOLD, line="pct:100")


def title_ph(s: Shapes, anchor: str = "b", box: d.Box = d.TITLE_BOX, lst: str = TITLE_LST) -> None:
    s.placeholder("Title", '<p:ph type="title"/>', box, anchor=anchor, lst=lst, prompt="Slide title")


def body_ph(s: Shapes, box: d.Box, lst: str = BODY_LST, prompt: str = "Body text", master: bool = False) -> None:
    ph = f'<p:ph type="body" idx="{d.IDX_BODY}"/>' if master else f'<p:ph idx="{d.IDX_BODY}"/>'
    s.placeholder("Body", ph, box, lst=lst, prompt=prompt)


def layout_xml(name: str, shapes: Shapes, *, bg: str | None = None, show_master: bool = True) -> str:
    bg_xml = f'<p:bg><p:bgPr>{fill(bg)}<a:effectLst/></p:bgPr></p:bg>' if bg else ""
    sm = "" if show_master else ' showMasterSp="0"'
    return (f'<p:sldLayout {NSDECL} preserve="1" userDrawn="1"{sm}><p:cSld name="{name}">{bg_xml}{shapes.sptree()}'
            '</p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>')


def build_layouts() -> list[str]:
    out = []

    s = Shapes()  # 6.1 Title
    s.placeholder("Course", f'<p:ph type="body" idx="{d.IDX_COURSE}"/>', d.Box(0.75, 0.70, 11.833, 0.50),
                  lst=ppr(1, size=22, color=d.WHITE, font=d.BODY_SEMIBOLD, line="pct:100"), prompt="Course")
    s.placeholder("Lesson title", '<p:ph type="ctrTitle"/>', d.Box(0.75, 1.90, 10.80, 2.80), anchor="b",
                  lst=ppr(1, size=48, color=d.WHITE, font=d.HEADING_FONT, line="pct:95"), prompt="Lesson title")
    s.line("Title slide rule", 0.75, 4.95, 12.583, 4.95, d.WHITE, 1.0)
    s.placeholder("Week", f'<p:ph type="body" idx="{d.IDX_WEEK}"/>', d.Box(0.75, 5.15, 6.00, 0.55),
                  lst=ppr(1, size=24, color=d.WHITE, font=d.BODY_FONT, line="pct:100"), prompt="Week")
    s.placeholder("Instructor", f'<p:ph type="body" idx="{d.IDX_INSTRUCTOR}"/>', d.Box(0.75, 5.75, 11.833, 0.80),
                  lst=ppr(1, size=20, color=d.MIST, font=d.BODY_FONT, line="pct:100"), prompt="Instructor")
    out.append(layout_xml(d.LAYOUT_TITLE, s, bg=d.CARDINAL, show_master=False))

    s = Shapes()  # 6.2 Section header
    s.rect("Section band", d.Box(0, 0, 0.40, 7.50), d.CARDINAL)
    title_ph(s, box=d.Box(1.10, 2.20, 11.00, 1.80),
             lst=ppr(1, size=44, color=d.CARDINAL, font=d.HEADING_FONT, line="pct:95"))
    s.rect("Section lead", d.Box(1.10, 4.02, 1.20, 0.06), d.CARDINAL)
    body_ph(s, d.Box(1.10, 4.20, 11.00, 1.40),
            lst=ppr(1, size=24, color=d.GRAPHITE, font=d.BODY_FONT, line="exact:30"), prompt="Subtitle")
    s.footer()
    out.append(layout_xml(d.LAYOUT_SECTION, s, show_master=False))

    s = Shapes()  # 6.3 Content
    title_ph(s)
    body_ph(s, d.BODY_FULL)
    s.footer(rule=False)
    out.append(layout_xml(d.LAYOUT_CONTENT, s))

    s = Shapes()  # 6.4 Content and diagram
    title_ph(s)
    body_ph(s, d.BODY_LEFT)
    s.picture("Diagram", d.PIC_RIGHT)
    s.footer(rule=False)
    out.append(layout_xml(d.LAYOUT_CONTENT_DIAGRAM, s))

    for name, body_box, pic in ((d.LAYOUT_STAGE_DIAGRAM, d.STAGE_BODY_LEFT, True),
                                (d.LAYOUT_STAGE, d.STAGE_BODY_FULL, False)):  # 6.5, 6.6
        s = Shapes()
        title_ph(s)
        s.placeholder("Stage label", f'<p:ph type="body" idx="{d.IDX_STAGE}"/>', d.STAGE_LABEL, lst=STAGE_LST,
                      prompt="Stage 1 of 3: Stage name")
        body_ph(s, body_box)
        if pic:
            s.picture("Diagram", d.STAGE_PIC)
        s.footer(rule=False)
        out.append(layout_xml(name, s))

    s = Shapes()  # 6.7 Summary
    title_ph(s, anchor="t", box=d.Box(0.75, 0.40, 3.10, 1.60))
    s.rect("Summary lead", d.Box(0.75, 2.10, 1.20, 0.06), d.CARDINAL)
    s.line("Summary divider", 4.10, 0.40, 4.10, 6.80, d.STEEL, 0.75)
    body_ph(s, d.Box(4.40, 0.40, 8.183, 6.40))
    s.footer()
    out.append(layout_xml(d.LAYOUT_SUMMARY, s, show_master=False))

    s = Shapes()  # 6.8 References
    title_ph(s)
    body_ph(s, d.BODY_FULL, lst=REF_LST, prompt="References")
    s.footer(rule=False)
    out.append(layout_xml(d.LAYOUT_REFERENCES, s))
    return out


def master_sptree() -> str:
    s = Shapes()
    title_ph(s)
    body_ph(s, d.BODY_FULL, master=True)
    s.title_rule()
    s.footer()
    return s.sptree()


def master_txstyles() -> str:
    other = ppr(1, size=18, color=d.INK, font=d.BODY_FONT, line="pct:100")
    return (f'<p:txStyles xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            f'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
            f'<p:titleStyle>{TITLE_LST}</p:titleStyle><p:bodyStyle>{BODY_LST}</p:bodyStyle>'
            f'<p:otherStyle>{other}</p:otherStyle></p:txStyles>')


THEME_COLORS = {
    "dk1": d.INK, "lt1": d.WHITE, "dk2": d.GRAPHITE, "lt2": d.MIST,
    "accent1": d.CARDINAL, "accent2": d.BLUE, "accent3": d.GRAPHITE, "accent4": d.STEEL,
    "accent5": d.SLATE, "accent6": d.CARDINAL_DEEP, "hlink": d.BLUE, "folHlink": d.GRAPHITE,
}


def restyle_theme(theme_xml: bytes) -> bytes:
    a = "http://schemas.openxmlformats.org/drawingml/2006/main"
    root = etree.fromstring(theme_xml)
    root.set("name", "TUP Engineering")
    scheme = root.find(f".//{{{a}}}clrScheme")
    scheme.set("name", "TUP Engineering")
    for slot, hex_ in THEME_COLORS.items():
        el = scheme.find(f"{{{a}}}{slot}")
        for child in list(el):
            el.remove(child)
        etree.SubElement(el, f"{{{a}}}srgbClr", val=hex_)
    fonts = root.find(f".//{{{a}}}fontScheme")
    fonts.set("name", "TUP Engineering")
    fonts.find(f"{{{a}}}majorFont/{{{a}}}latin").set("typeface", d.HEADING_FONT)
    fonts.find(f"{{{a}}}minorFont/{{{a}}}latin").set("typeface", d.BODY_FONT)
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def build_template(path: Path = TEMPLATE_PATH) -> Path:
    prs = Presentation()
    prs.slide_width = Inches(d.SLIDE_W_IN)
    prs.slide_height = Inches(d.SLIDE_H_IN)
    master = prs.slide_master

    layouts = list(master.slide_layouts)
    new_layouts = build_layouts()
    for extra in layouts[len(new_layouts):]:
        master.slide_layouts.remove(extra)
    for layout, xml in zip(layouts, new_layouts):
        layout.part._element = parse_xml(xml)

    mel = master.part._element
    p = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
    csld = mel.find(f"{p}cSld")
    old_bg = csld.find(f"{p}bg")
    if old_bg is not None:
        csld.remove(old_bg)
    csld.insert(0, parse_xml(f'<p:bg {NSDECL}><p:bgPr>{fill(d.WHITE)}<a:effectLst/></p:bgPr></p:bg>'))
    csld.replace(csld.find(f"{p}spTree"), parse_xml(master_sptree().replace("<p:spTree>", f"<p:spTree {NSDECL}>", 1)))
    mel.replace(mel.find(f"{p}txStyles"), parse_xml(master_txstyles()))

    theme = master.part.part_related_by(RT.THEME)
    theme._blob = restyle_theme(theme.blob)

    path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(path))
    return path


if __name__ == "__main__":
    print(build_template())
