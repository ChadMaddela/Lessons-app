"""Diagrams drawn in code (matplotlib), styled per docs/DESIGN.md section 7.

Every figure is drawn at the exact size of its picture placeholder, so 1 pt in the figure is 1 pt on the
slide. Output: an SVG (vector, editable) and a 300 dpi PNG fallback.
"""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Arc, FancyArrowPatch  # noqa: E402

from engine import design as d  # noqa: E402

PT_PER_IN = 72.0
LABEL_PT = 20
ANGLE_PT = 18
FORCE_LW = 2.5
HEAD_LEN_PT = 0.16 * PT_PER_IN
HEAD_HALF_W_PT = 0.05 * PT_PER_IN

plt.rcParams.update({
    "font.family": "Segoe UI",
    "mathtext.fontset": "custom",
    "mathtext.rm": "Cambria",
    "mathtext.it": "Cambria:italic",
    "mathtext.bf": "Cambria:bold",
    "svg.fonttype": "none",
})


def c(hex_: str) -> str:
    return f"#{hex_}"


class Canvas:
    """A figure whose data units are inches on the slide, with the origin at a chosen point."""

    def __init__(self, width_in: float, height_in: float, origin: tuple[float, float]):
        self.fig = plt.figure(figsize=(width_in, height_in), facecolor=c(d.WHITE))
        self.ax = self.fig.add_axes((0, 0, 1, 1))
        ox, oy = origin
        self.ax.set_xlim(-ox, width_in - ox)
        self.ax.set_ylim(-oy, height_in - oy)
        self.ax.set_aspect("equal")
        self.ax.axis("off")

    def force(self, tail: tuple[float, float], head: tuple[float, float], color: str) -> None:
        self.ax.add_patch(FancyArrowPatch(
            tail, head, arrowstyle=f"-|>,head_length={HEAD_LEN_PT},head_width={HEAD_HALF_W_PT}",
            mutation_scale=1, color=c(color), lw=FORCE_LW, shrinkA=0, shrinkB=0, joinstyle="miter",
            capstyle="butt", zorder=4))

    def line(self, p, q, color: str, lw: float, dashed: bool = False, z: int = 2) -> None:
        self.ax.plot([p[0], q[0]], [p[1], q[1]], color=c(color), lw=lw,
                     linestyle=(0, (4, 3)) if dashed else "-", solid_capstyle="butt", zorder=z)

    def label(self, xy, text: str, size: float, color: str = d.INK, ha: str = "center", va: str = "center") -> None:
        self.ax.text(xy[0], xy[1], text, fontsize=size, color=c(color), ha=ha, va=va, zorder=6)

    def angle(self, center, start_deg: float, end_deg: float, text: str) -> None:
        """Angle arc (radius 0.45 in) with the value on the bisector at 0.62 in."""
        lo, hi = sorted((start_deg, end_deg))
        self.ax.add_patch(Arc(center, 0.9, 0.9, theta1=lo, theta2=hi, color=c(d.GRAPHITE), lw=1.0, zorder=3))
        mid = math.radians((lo + hi) / 2)
        self.label((center[0] + 0.66 * math.cos(mid), center[1] + 0.66 * math.sin(mid)), text, ANGLE_PT, d.GRAPHITE)

    def axes_glyph(self, origin) -> None:
        x0, y0 = origin
        for dx, dy, name, off in ((0.6, 0, "$x$", (0.16, 0)), (0, 0.6, "$y$", (0, 0.18))):
            self.ax.add_patch(FancyArrowPatch(
                (x0, y0), (x0 + dx, y0 + dy), arrowstyle="-|>,head_length=7,head_width=2.5", mutation_scale=1,
                color=c(d.GRAPHITE), lw=1.25, shrinkA=0, shrinkB=0, zorder=3))
            self.label((x0 + dx + off[0], y0 + dy + off[1]), name, LABEL_PT, d.GRAPHITE)

    def save(self, stem: Path) -> tuple[Path, Path]:
        stem.parent.mkdir(parents=True, exist_ok=True)
        svg, png = stem.with_suffix(".svg"), stem.with_suffix(".png")
        self.fig.savefig(svg, facecolor=c(d.WHITE))
        self.fig.savefig(png, dpi=300, facecolor=c(d.WHITE))
        plt.close(self.fig)
        return svg, png

