"""LaTeX -> MathML -> Office Math (OMML) paragraphs for PowerPoint.

Uses latex2mathml and Microsoft's own MML2OMML.XSL stylesheet, which ships with Office.
The result is native, editable PowerPoint math (a14:m inside mc:AlternateContent).
"""

from __future__ import annotations

import copy
import re
from functools import lru_cache
from pathlib import Path

from latex2mathml.converter import convert as latex_to_mathml
from lxml import etree

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "a14": "http://schemas.microsoft.com/office/drawing/2010/main",
}
XSL_CANDIDATES = [
    Path(r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL"),
    Path(r"C:\Program Files (x86)\Microsoft Office\root\Office16\MML2OMML.XSL"),
]


class EquationError(ValueError):
    pass


@lru_cache(maxsize=1)
def _transform() -> etree.XSLT:
    for path in XSL_CANDIDATES:
        if path.exists():
            return etree.XSLT(etree.parse(str(path)))
    raise EquationError("MML2OMML.XSL not found (Microsoft Office is needed for editable equations)")


def _q(tag: str) -> str:
    prefix, name = tag.split(":")
    return f"{{{NS[prefix]}}}{name}"


def _run_props(size_pt: float, color_hex: str) -> etree._Element:
    rpr = etree.Element(_q("a:rPr"), lang="en-US", sz=str(int(size_pt * 100)), i="1")
    fill = etree.SubElement(rpr, _q("a:solidFill"))
    etree.SubElement(fill, _q("a:srgbClr"), val=color_hex.lstrip("#").upper())
    etree.SubElement(rpr, _q("a:latin"), typeface="Cambria Math")
    return rpr


SPACES = [  # MML2OMML drops <mspace>; real Unicode spaces survive as text
    (r"\qquad", "  "),
    (r"\quad", " "),
    (r"\;", " "),
    (r"\:", " "),
    (r"\,", " "),
]
FUNCS = ("cos", "sin", "tan")


def prepare_latex(latex: str) -> str:
    # a power inside a unit (\mathrm{m/s^2}) would print the caret: move it outside the upright text
    # m^3/s -> text{m}^{3}text{/s}; the power is ^3 or ^{-3} (braces only in pairs, so the unit's own closing
    # brace is never taken for the power's)
    latex = re.sub(r"\\mathrm\{([^}^]*)\^(?:\{(-?\d+)\}|(-?\d))([^}^]*)\}",
                   lambda m: f"\\text{{{m[1]}}}^{{{m[2] or m[3]}}}" + (f"\\text{{{m[4]}}}" if m[4] else ""), latex)
    latex = re.sub(r"\\mathrm\{([^}]*)\}", r"\\text{\1}", latex)  # units upright: mathrm is lost in conversion
    for cmd, space in SPACES:
        latex = latex.replace(cmd, r"\text{" + space + "}")
    for fn in FUNCS:  # thin space before and after cos/sin/tan, as Office's own function layout does
        latex = latex.replace("\\" + fn, r"\text{" + " " + "}\\" + fn + r"\text{" + " " + "}")
    return latex


def latex_to_omath(latex: str) -> etree._Element:
    """Return an m:oMath element for the LaTeX string."""
    try:
        mathml = latex_to_mathml(prepare_latex(latex))
        result = _transform()(etree.fromstring(mathml.encode("utf-8")))
    except Exception as exc:  # conversion libraries raise many types
        raise EquationError(f"cannot convert equation: {latex}") from exc
    root = result.getroot()
    omath = root if root.tag == _q("m:oMath") else root.find(".//m:oMath", NS)
    if omath is None:
        raise EquationError(f"no Office math produced for: {latex}")
    _merge_separators(omath)
    _check_faithful(latex, omath)
    return copy.deepcopy(omath)


def _merge_separators(omath: etree._Element) -> None:
    """MML2OMML turns an operator inside \\left( \\right) into a delimiter separator (m:sepChr), which PowerPoint
    draws as an arrow. Put the parts back into one argument with the operator written out as ordinary text."""
    for dlm in omath.iter(_q("m:d")):
        sep = dlm.find("m:dPr/m:sepChr", NS)
        if sep is None:
            continue
        char = sep.get(_q("m:val"))
        sep.getparent().remove(sep)
        parts = dlm.findall("m:e", NS)
        merged = etree.SubElement(dlm, _q("m:e"))
        for i, part in enumerate(parts):
            if i:
                run = etree.SubElement(merged, _q("m:r"))
                etree.SubElement(run, _q("m:t")).text = char
            for child in list(part):
                merged.append(child)
            dlm.remove(part)


ARROWS = "→←↔"


def _check_faithful(latex: str, omath: etree._Element) -> None:
    """The Office conversion has dropped numbers ("(9.80)(6.37 x 10^6)^2" lost the 9.80) and turned a minus inside
    \\left( \\right) into an arrow. Refuse an equation whose digits differ, or which gains an arrow."""
    shown = "".join(omath.itertext()) + "".join(
        el.get(_q("m:val")) or "" for el in omath.iter() if el.tag in (_q("m:begChr"), _q("m:endChr"),
                                                                      _q("m:sepChr"), _q("m:chr")))
    if sorted(re.findall(r"\d", latex)) != sorted(re.findall(r"\d", shown)):
        raise EquationError(f"equation lost or gained digits in conversion: {latex}")
    wants_arrow = any(cmd in latex for cmd in ("\\to", "\\rightarrow", "\\leftarrow", "\\leftrightarrow"))
    vector_arrows = len(re.findall(r"\\(?:vec|overrightarrow)\b", latex))  # each draws one arrow over a letter
    if not wants_arrow and sum(shown.count(a) for a in ARROWS) > vector_arrows:
        raise EquationError(f"equation gained an arrow in conversion: {latex}")


def _adapt_for_drawingml(omath: etree._Element, size_pt: float, color_hex: str) -> None:
    """Word-flavoured OMML uses w:rPr; PowerPoint wants a:rPr inside m:r and m:ctrlPr."""
    for wrpr in omath.findall(".//w:rPr", NS):
        wrpr.getparent().remove(wrpr)
    for run in omath.findall(".//m:r", NS):
        has_mrpr = len(run) and run[0].tag == _q("m:rPr")
        props = _run_props(size_pt, color_hex)
        if has_mrpr:
            sty = run[0].find("m:sty", NS)
            if run[0].find("m:nor", NS) is not None or (sty is not None and sty.get(_q("m:val")) in ("p", "b")):
                props.set("i", "0")  # upright: units, \text, function names
        run.insert(1 if has_mrpr else 0, props)
    for ctrl in omath.findall(".//m:ctrlPr", NS):
        ctrl.append(_run_props(size_pt, color_hex))


def _plain_text(omath: etree._Element) -> str:
    return "".join(t.text or "" for t in omath.iter(_q("m:t")))


def _box(omath: etree._Element) -> None:
    """Wrap the equation's content in an Office Math border box (used for final answers)."""
    children = list(omath)
    for child in children:
        omath.remove(child)
    box = etree.SubElement(omath, _q("m:borderBox"))
    e = etree.SubElement(box, _q("m:e"))
    for child in children:
        e.append(child)


def _alternate(omath_or_para: etree._Element, size_pt: float, color_hex: str, text: str) -> etree._Element:
    """mc:AlternateContent: Office math, with linear text as the fallback for old viewers."""
    alt = etree.Element(_q("mc:AlternateContent"), nsmap={"mc": NS["mc"]})
    choice = etree.SubElement(alt, _q("mc:Choice"), Requires="a14", nsmap={"a14": NS["a14"]})
    etree.SubElement(choice, _q("a14:m")).append(omath_or_para)
    fallback = etree.SubElement(alt, _q("mc:Fallback"))
    run = etree.SubElement(fallback, _q("a:r"))
    rpr = _run_props(size_pt, color_hex)
    del rpr.attrib["i"]
    run.append(rpr)
    etree.SubElement(run, _q("a:t")).text = text
    return alt


def inline_math(latex: str, size_pt: float, color_hex: str) -> etree._Element:
    """Inline Office math to place among the runs of a text paragraph."""
    omath = latex_to_omath(latex)
    _adapt_for_drawingml(omath, size_pt, color_hex)
    return _alternate(omath, size_pt, color_hex, _plain_text(omath))


def equation_paragraph(latex: str, size_pt: float, color_hex: str, *, align: str = "l", mar_l_emu: int = 0,
                       space_pt: float = 8, boxed: bool = False) -> etree._Element:
    """Build an a:p holding one display equation as native Office math."""
    omath = latex_to_omath(latex)
    _adapt_for_drawingml(omath, size_pt, color_hex)
    text = _plain_text(omath)
    if boxed:
        _box(omath)

    p = etree.Element(_q("a:p"), nsmap={"a": NS["a"]})
    ppr = etree.SubElement(p, _q("a:pPr"), marL=str(mar_l_emu), indent="0", algn=align)
    etree.SubElement(etree.SubElement(ppr, _q("a:lnSpc")), _q("a:spcPct"), val="100000")
    etree.SubElement(etree.SubElement(ppr, _q("a:spcBef")), _q("a:spcPts"), val=str(int(space_pt * 100)))
    etree.SubElement(etree.SubElement(ppr, _q("a:spcAft")), _q("a:spcPts"), val=str(int(space_pt * 100)))
    etree.SubElement(ppr, _q("a:buNone"))

    para = etree.Element(_q("m:oMathPara"), nsmap={"m": NS["m"]})
    para_pr = etree.SubElement(para, _q("m:oMathParaPr"))
    etree.SubElement(para_pr, _q("m:jc"), {_q("m:val"): "centerGroup" if align == "ctr" else "left"})
    para.append(omath)
    p.append(_alternate(para, size_pt, color_hex, text))

    etree.SubElement(p, _q("a:endParaRPr"), lang="en-US", sz=str(int(size_pt * 100)))
    return p
