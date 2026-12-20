"""Concept diagrams for units and measurement (University Physics chapter 1), drawn in code. Each drawer takes the
picture box and an output stem and returns (svg, png). Shapes only: no values are read off these drawings, and the
powers of ten on the scale ladder are passed in from the deck's data."""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Circle, FancyArrowPatch

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c

SMALL = ANGLE_PT * 0.85
ARROW = "-|>,head_length=7,head_width=2.5"


def scale_ladder(box: d.Box, stem: Path, items: list | None = None, unit: str = "m") -> tuple[Path, Path]:
    """A vertical powers-of-ten axis with things marked at their order of magnitude. items = [[name, power], ...]."""
    items = items or []
    cv = Canvas(box.width, box.height, origin=(1.75, 0.8))
    lo, hi = min(p for _, p in items), max(p for _, p in items)
    top = box.height - 1.85
    y = (lambda p: (p - lo) / (hi - lo) * top) if hi > lo else (lambda p: 0.0)
    cv.ax.add_patch(FancyArrowPatch((0, -0.1), (0, top + 0.45), arrowstyle=ARROW, mutation_scale=1,
                                    color=c(d.INK), lw=1.5))
    cv.label((0, top + 0.62), unit, LABEL_PT)
    for name, p in items:
        yy = y(p)
        cv.line((-0.1, yy), (0.1, yy), d.INK, 1.5, z=4)
        cv.label((-0.2, yy), f"$10^{{{p}}}$", SMALL, d.GRAPHITE, ha="right")
        cv.ax.plot([0], [yy], "o", color=c(d.CARDINAL), ms=6, zorder=5)
        cv.label((0.3, yy), name, SMALL, d.INK, ha="left")
    cv.label((1.9, -0.6), "one more power of ten = 10 times bigger", SMALL, d.GRAPHITE)
    return cv.save(stem)


def _target(cv: Canvas, ctr, hits, title: str) -> None:
    for r, fill in ((1.25, d.MIST), (0.84, d.WHITE), (0.42, d.MIST)):
        cv.ax.add_patch(Circle(ctr, r, facecolor=c(fill), edgecolor=c(d.GRAPHITE), lw=1.0, zorder=2))
    cv.ax.plot([ctr[0]], [ctr[1]], "+", color=c(d.INK), ms=10, mew=1.5, zorder=3)
    for dx, dy in hits:
        cv.ax.plot([ctr[0] + 1.2 * dx], [ctr[1] + 1.2 * dy], "o", color=c(d.CARDINAL), ms=7, zorder=4)
    cv.label((ctr[0], ctr[1] - 1.55), title, SMALL, d.INK)


def targets(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Two targets: (a) hits spread around the centre (accurate, not precise); (b) hits bunched off-centre
    (precise, not accurate). The centre stands for the accepted value."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    spread = [(0.55, 0.45), (-0.6, 0.3), (0.2, -0.65), (-0.35, -0.5), (0.65, -0.15)]
    bunch = [(0.5, 0.55), (0.62, 0.48), (0.55, 0.66), (0.45, 0.45), (0.66, 0.6)]
    _target(cv, (-1.45, 0.65), spread, "accurate, not precise")
    _target(cv, (1.45, 0.65), bunch, "precise, not accurate")
    cv.label((0, -1.75), "centre = accepted value", SMALL, d.GRAPHITE)
    cv.label((0, -2.15), "dots = repeated measurements", SMALL, d.GRAPHITE)
    return cv.save(stem)


def circle_r(box: d.Box, stem: Path, labels: bool = True) -> tuple[Path, Path]:
    """A circle of radius r: the shaded inside is an area (L^2); the rim is a length (L). labels=False hides the
    two words (for the question slide)."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2 + 0.2))
    r = 1.55
    cv.ax.add_patch(Circle((0, 0), r, facecolor=c(d.WATER), edgecolor="none", zorder=1))
    cv.ax.add_patch(Circle((0, 0), r, fill=False, edgecolor=c(d.CARDINAL), lw=2.5, zorder=3))
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=4, zorder=5)
    t = math.radians(30)
    cv.line((0, 0), (r * math.cos(t), r * math.sin(t)), d.INK, 1.5, z=4)
    cv.label((0.55 * r * math.cos(t) - 0.1, 0.55 * r * math.sin(t) + 0.22), "$r$", LABEL_PT)
    if labels:
        cv.label((0, -0.55), "inside: area", SMALL, d.BLUE)
        cv.label((0, -r - 0.4), "rim: length", SMALL, d.CARDINAL)
    return cv.save(stem)


DRAWERS = {"scale_ladder": scale_ladder, "targets": targets, "circle_r": circle_r}
