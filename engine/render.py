"""Render a deck to PNG images through Microsoft PowerPoint and measure text overflow.

PowerPoint's own layout engine measures the text, so the overflow report matches what the
instructor will see.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import pythoncom
import win32com.client

MSO_TRUE = -1
OVERFLOW_TOLERANCE_PT = 1.0
# Wrapped lines can end a few points past the box (trailing space, italic overhang) and still look right;
# an equation too wide to wrap runs far past it (a clipped one measured 162 pt).
WIDTH_TOLERANCE_PT = 10.0


@dataclass
class RenderReport:
    images: list[Path] = field(default_factory=list)
    overflows: list[str] = field(default_factory=list)
    opened_cleanly: bool = False


def render_deck(pptx: Path, out_dir: Path, width_px: int = 1920) -> RenderReport:
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("slide-*.png"):
        old.unlink()
    report = RenderReport()
    pythoncom.CoInitialize()
    app = win32com.client.DispatchEx("PowerPoint.Application")
    pres = None
    try:
        pres = app.Presentations.Open(str(pptx.resolve()), True, False, False)  # ReadOnly, Untitled, WithWindow
        report.opened_cleanly = True
        height_px = round(width_px * pres.PageSetup.SlideHeight / pres.PageSetup.SlideWidth)
        for index in range(1, pres.Slides.Count + 1):
            slide = pres.Slides(index)
            image = out_dir / f"slide-{index:02d}.png"
            slide.Export(str(image), "PNG", width_px, height_px)
            report.images.append(image)
            for s in range(1, slide.Shapes.Count + 1):
                shape = slide.Shapes(s)
                if shape.HasTextFrame != MSO_TRUE or shape.TextFrame2.HasText != MSO_TRUE:
                    continue
                frame = shape.TextFrame2
                needed = frame.TextRange.BoundHeight + frame.MarginTop + frame.MarginBottom
                if needed > shape.Height + OVERFLOW_TOLERANCE_PT:
                    report.overflows.append(
                        f"slide {index}, '{shape.Name}': text needs {needed:.0f} pt, box is {shape.Height:.0f} pt"
                    )
                # a wide equation cannot wrap, so it runs off the side instead: measure the width too
                wide = frame.TextRange.BoundLeft + frame.TextRange.BoundWidth - shape.Left
                small_print = shape.Name.startswith(("Slide number", "Footer"))  # right-aligned digits sit on the edge
                if not small_print and wide > shape.Width + WIDTH_TOLERANCE_PT:
                    report.overflows.append(
                        f"slide {index}, '{shape.Name}': text runs {wide - shape.Width:.0f} pt past the right edge"
                    )
    finally:
        if pres is not None:
            pres.Close()
        if app.Presentations.Count == 0:  # never close the user's own open presentations
            app.Quit()
        pythoncom.CoUninitialize()
    return report
