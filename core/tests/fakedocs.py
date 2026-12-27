"""Fake library files for tests and dev-data: a small textbook PDF (roman front matter, printed page numbers offset
from the PDF's, one scanned page), a PDF with its own page labels, an old deck, a module and a past exam.
All text is made up here. The PDF writer is minimal: Helvetica text pages and one grayscale image page."""

from __future__ import annotations

import zlib
from pathlib import Path

FRONT = 6  # roman-numbered front matter pages, so printed page 1 is PDF page 7

# printed page -> what the page is about (other pages get filler on nearby topics)
TOPICS = {
    3: ["The parallelogram law adds two force vectors by placing them tail to tail.",
        "The resultant is the diagonal of the parallelogram formed by the two forces."],
    8: ["A free-body diagram shows a particle isolated from its surroundings.",
        "Every force acting on the particle is drawn as an arrow with its direction."],
    12: ["For equilibrium of a particle in two dimensions the sums of the x and y components are zero.",
         "Two equations allow two unknown cable tensions to be found."],
    17: ["The moment of a force about a point equals the force times its perpendicular distance.",
         "A counterclockwise moment is taken as positive by the right-hand rule."],
    21: ["A couple is two parallel forces of equal size and opposite direction.",
         "The couple moment is the same about every point."],
    26: ["Dry friction resists sliding; the maximum static friction force is the coefficient times the normal force.",
         "Once sliding starts the kinetic coefficient applies."],
    30: ["The centroid of an area is found by dividing the first moment of area by the total area.",
         "Composite areas are split into simple shapes."],
}
SCANNED = 21  # this printed page is an image only, so it needs OCR
PRINTED_PAGES = 32
FILLER = ["Units are stated in newtons and metres throughout this chapter.",
          "Answers are rounded to three significant figures.",
          "Problems at the end of the section practise each idea."]
ROMAN = ["i", "ii", "iii", "iv", "v", "vi"]


def _esc(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _text_stream(lines: list[str], header: str = "", footer: str = "") -> bytes:
    ops = ["BT", "/F1 11 Tf", "72 760 Td"]
    if header:
        ops += [f"({_esc(header)}) Tj", "0 -30 Td"]
    for ln in lines:
        ops += [f"({_esc(ln)}) Tj", "0 -16 Td"]
    ops.append("ET")
    if footer:
        ops += ["BT", "/F1 10 Tf", "300 40 Td", f"({_esc(footer)}) Tj", "ET"]
    return "\n".join(ops).encode("latin-1")


def _image_page_data(lines: list[str]) -> tuple[bytes, int, int]:
    """A 'scanned' page: the lines drawn into a grayscale image (150 dpi letter page)."""
    from PIL import Image, ImageDraw, ImageFont

    w, h = 1275, 1650
    img = Image.new("L", (w, h), 255)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 30)
    except OSError:
        font = ImageFont.load_default()
    y = 150
    for ln in lines:
        draw.text((150, y), ln, fill=0, font=font)
        y += 50
    return img.tobytes(), w, h


def write_pdf(path: Path, pages: list[dict], page_labels: list[tuple[int, str]] | None = None) -> Path:
    """pages: {"lines", "header", "footer"} or {"image_lines"}. page_labels: [(start index, "r"|"D"), ...]."""
    objs: list[bytes] = []

    def add(body: bytes) -> int:
        objs.append(body)
        return len(objs)

    font = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    pages_id = len(objs) + 1
    add(b"")  # placeholder for the Pages object
    kids = []
    for p in pages:
        if "image_lines" in p:
            data, w, h = _image_page_data(p["image_lines"])
            comp = zlib.compress(data)
            img = add(b"<< /Type /XObject /Subtype /Image /Width %d /Height %d /ColorSpace /DeviceGray "
                      b"/BitsPerComponent 8 /Filter /FlateDecode /Length %d >>\nstream\n" % (w, h, len(comp))
                      + comp + b"\nendstream")
            stream = b"q 612 0 0 792 0 0 cm /Im1 Do Q"
            content = add(b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream")
            res = b"<< /XObject << /Im1 %d 0 R >> >>" % img
        else:
            stream = _text_stream(p.get("lines", []), p.get("header", ""), p.get("footer", ""))
            content = add(b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream")
            res = b"<< /Font << /F1 %d 0 R >> >>" % font
        kids.append(add(b"<< /Type /Page /Parent %d 0 R /MediaBox [0 0 612 792] /Resources %s /Contents %d 0 R >>"
                        % (pages_id, res, content)))
    objs[pages_id - 1] = (b"<< /Type /Pages /Kids [" + b" ".join(b"%d 0 R" % k for k in kids)
                          + b"] /Count %d >>" % len(kids))
    labels = b""
    if page_labels:
        nums = b" ".join(b"%d << /S /%s >>" % (i, s.encode()) for i, s in page_labels)
        labels = b" /PageLabels << /Nums [" + nums + b"] >>"
    catalog = add(b"<< /Type /Catalog /Pages %d 0 R%s >>" % (pages_id, labels))
    out = bytearray(b"%PDF-1.4\n")
    offsets = []
    for i, body in enumerate(objs, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % i + body + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    for off in offsets:
        out += b"%010d 00000 n \n" % off
    out += b"trailer\n<< /Size %d /Root %d 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, catalog, xref)
    path.write_bytes(bytes(out))
    return path


def textbook_pages(scanned: bool = True) -> list[dict]:
    pages = []
    for r in ROMAN:
        pages.append({"lines": ["Preface and contents of this fake statics book.", "Read the chapters in order."],
                      "footer": r})
    for n in range(1, PRINTED_PAGES + 1):
        lines = TOPICS.get(n, [FILLER[n % 3], FILLER[(n + 1) % 3]])
        if scanned and n == SCANNED:
            pages.append({"image_lines": lines + [str(n)]})
        else:
            pages.append({"lines": lines, "header": f"Chapter {1 + n // 10}  Fake Statics", "footer": str(n)})
    return pages


def make_textbook(path: Path, scanned: bool = True) -> Path:
    return write_pdf(path, textbook_pages(scanned))


def make_labelled(path: Path) -> Path:
    """Four roman pages then arabic pages, said by the PDF's own /PageLabels (no numbers printed on the pages)."""
    pages = [{"lines": [f"Front matter page {i}.", "Nothing printed in the margin."]} for i in range(4)]
    pages += [{"lines": [f"Body page about torque and levers, part {i}."]} for i in range(6)]
    return write_pdf(path, pages, page_labels=[(0, "r"), (4, "D")])


def make_deck(path: Path) -> Path:
    from pptx import Presentation

    prs = Presentation()
    for title, body in [("Force vectors", "Add forces with the parallelogram law."),
                        ("Equilibrium", "Sum of forces equals zero for a particle at rest."),
                        ("Moments", "Moment equals force times distance.")]:
        s = prs.slides.add_slide(prs.slide_layouts[1])
        s.shapes.title.text = title
        s.placeholders[1].text = body
        s.notes_slide.notes_text_frame.text = f"Old note on {title.lower()}."
    prs.save(str(path))
    return path


def make_docx(path: Path, kind: str = "module") -> Path:
    from docx import Document

    doc = Document()
    doc.add_heading("Module 1: Force systems" if kind == "module" else "Midterm Examination (old)", 1)
    for i in range(1, 6):
        doc.add_paragraph(f"Item {i}. A force of {100 * i} N acts on a bracket. Find its components. "
                          + "Show the free-body diagram and state your units. " * 20)
        if i == 3:
            doc.add_heading("Part 2: Moments", 2)
    doc.save(str(path))
    return path
