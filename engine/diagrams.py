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
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Rectangle  # noqa: E402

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


def unit(deg: float) -> tuple[float, float]:
    r = math.radians(deg)
    return math.cos(r), math.sin(r)


def two_cable_space(v: dict[str, float], size: d.Box, stem: Path) -> tuple[Path, Path]:
    """Space diagram: ring A hangs from supports B and C; the sign hangs below A."""
    left, right = v["theta_left"], v["theta_right"]
    cv = Canvas(size.width, size.height, origin=(size.width * 0.58, size.height * 0.48))
    h = 1.8  # height of the ceiling above A, in inches
    b = (-h / math.tan(math.radians(left)), h)
    cc = (h / math.tan(math.radians(right)), h)
    a = (0.0, 0.0)

    x0, x1 = b[0] - 0.35, cc[0] + 0.35
    cv.line((x0, h), (x1, h), d.GRAPHITE, 1.25)
    x = x0 + 0.06
    while x < x1:  # ground hatching at 45 degrees
        cv.line((x, h), (x + 0.12, h + 0.12), d.STEEL, 0.75)
        x += 0.06 * math.sqrt(2) * 1.5

    cv.line(a, b, d.INK, 1.5)
    cv.line(a, cc, d.INK, 1.5)
    cv.line((-0.85, 0), (0.85, 0), d.STEEL, 1.0, dashed=True)
    cv.angle(a, 180 - left, 180, f"{left:.0f}°")
    cv.angle(a, 0, right, f"{right:.0f}°")

    cv.line(a, (0, -0.55), d.INK, 1.5)
    sign = Rectangle((-0.75, -1.25), 1.5, 0.70, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3)
    cv.ax.add_patch(sign)
    cv.label((0, -0.90), f"{v['W']:.0f} N", LABEL_PT)
    cv.ax.add_patch(Circle(a, 0.07, color=c(d.INK), zorder=5))

    cv.label((a[0] + 0.28, a[1] - 0.22), "A", LABEL_PT)
    cv.label((b[0] + 0.05, b[1] - 0.30), "B", LABEL_PT)
    cv.label((cc[0] - 0.05, cc[1] - 0.30), "C", LABEL_PT)
    return cv.save(stem)


def two_cable_fbd(v: dict[str, float], size: d.Box, stem: Path, with_key: bool = True) -> tuple[Path, Path]:
    """Free-body diagram of ring A: two unknown tensions and the known weight."""
    left, right = v["theta_left"], v["theta_right"]
    cv = Canvas(size.width, size.height, origin=(size.width * 0.52, size.height * 0.52))
    a = (0.0, 0.0)
    length = 1.75

    ul, ur = unit(180 - left), unit(right)
    cv.force(a, (ul[0] * length, ul[1] * length), d.CARDINAL)
    cv.force(a, (ur[0] * length, ur[1] * length), d.CARDINAL)
    cv.force(a, (0, -1.45), d.INK)
    cv.line((-0.95, 0), (0.95, 0), d.STEEL, 1.0, dashed=True)
    cv.angle(a, 180 - left, 180, f"{left:.0f}°")
    cv.angle(a, 0, right, f"{right:.0f}°")
    cv.ax.add_patch(Circle(a, 0.07, color=c(d.INK), zorder=5))

    cv.label((ul[0] * length - 0.15, ul[1] * length + 0.28), r"$T_{AB}$", LABEL_PT, d.CARDINAL)
    cv.label((ur[0] * length + 0.15, ur[1] * length + 0.28), r"$T_{AC}$", LABEL_PT, d.CARDINAL)
    cv.label((0.12, -1.30), f"{v['W']:.0f} N", LABEL_PT, ha="left")
    cv.label((-0.30, -0.30), "A", LABEL_PT)

    cv.axes_glyph((-size.width * 0.52 + 0.35, -size.height * 0.52 + 0.85))
    if with_key:
        y = -size.height * 0.52 + 0.25
        x = -0.55
        for text, color in (("known", d.INK), ("unknown", d.CARDINAL)):
            cv.force((x, y), (x + 0.45, y), color)
            cv.label((x + 0.55, y), text, ANGLE_PT, d.INK, ha="left")
            x += 1.65
    return cv.save(stem)


DRAWERS = {"two_cable_space": two_cable_space, "two_cable_fbd": two_cable_fbd}
