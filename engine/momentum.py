"""Momentum and centre-of-mass diagrams (University Physics chapter 9), drawn in code. Each drawer takes the picture
box and an output stem and returns (svg, png). Shapes are schematic; the deck module writes every label and passes
any position it wants drawn to scale. No answer is drawn unless the deck module passes it."""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch

SMALL = ANGLE_PT * 0.85
HEAD = "-|>,head_length=9,head_width=3.5"
THIN = "-|>,head_length=7,head_width=2.5"
COLORS = {"blue": d.BLUE, "red": d.CARDINAL, "grey": d.GRAPHITE, "ink": d.INK}


def _arrow(cv: Canvas, a, b, colour: str, lw: float = 2.5, style: str = HEAD) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=1, color=c(colour), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=5))


def collide(box: d.Box, stem: Path, rows: list | None = None) -> tuple[Path, Path]:
    """Objects on a straight track, one row per moment (before, after). rows = [[row label, items], ...];
    items = [[name, x_frac, v_label, dir, size_in], ...]: x_frac 0..1 across the row, dir +1 right, -1 left,
    0 at rest (label written above the block, no arrow). x_frac None puts the block touching the one before it
    (objects stuck together)."""
    rows = rows or []
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    rh = h / max(len(rows), 1)
    for k, (row_label, items) in enumerate(rows):
        floor = h * 0.3 if len(rows) == 1 else h - (k + 1) * rh + 0.45
        hatch(cv, (0.25, floor), (w - 0.25, floor), (0, -1))
        if row_label:
            cv.label((0.3, min(floor + rh - 0.75, floor + 1.7)), row_label, SMALL, d.GRAPHITE, ha="left")
        prev = None
        for name, xf, v_label, sign, size in items:
            x = prev[0] + prev[1] / 2 + size / 2 if xf is None else 0.6 + xf * (w - 1.2)
            prev = (x, size)
            cv.ax.add_patch(Rectangle((x - size / 2, floor), size, size * 0.8, facecolor=c(d.MIST),
                                      edgecolor=c(d.INK), lw=1.5, zorder=3))
            cv.label((x, floor + size * 0.4), name, LABEL_PT)
            top = floor + size * 0.8 + 0.3
            if sign:
                _arrow(cv, (x - sign * 0.45, top), (x + sign * 0.45, top), d.BLUE)
                cv.label((x, top + 0.35), v_label, LABEL_PT, d.BLUE)
            elif v_label:
                cv.label((x, top), v_label, SMALL, d.GRAPHITE)
    return cv.save(stem)


def bounce(box: d.Box, stem: Path, before: str = "$\\vec{p}_1$", after: str = "$\\vec{p}_2$") -> tuple[Path, Path]:
    """A ball just before it hits the floor (moving down) and just after (moving up)."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0.8))
    hatch(cv, (0.3, 0), (w - 0.3, 0), (0, -1))
    r = 0.3
    for k, (text, name, sign) in enumerate(((before, "just before", -1), (after, "just after", 1))):
        x = w * (0.28 + 0.44 * k)
        cv.ax.add_patch(Circle((x, r + 0.05), r, facecolor=c(d.CARDINAL), edgecolor=c(d.INK), lw=1.2, zorder=4))
        y0 = 2 * r + 0.25
        a, b = ((x, y0 + 1.4), (x, y0)) if sign < 0 else ((x, y0), (x, y0 + 1.4))
        _arrow(cv, a, b, d.BLUE)
        cv.label((x + 0.3, y0 + 0.7), text, LABEL_PT, d.BLUE, ha="left")
        cv.label((x, -0.45), name, SMALL, d.GRAPHITE)
    return cv.save(stem)


def masses(box: d.Box, stem: Path, points: list | None = None, cm: list | None = None, axes: list | None = None,
           xticks: list | None = None, yticks: list | None = None) -> tuple[Path, Path]:
    """Point masses in a plane, placed to scale. points = [[x, y, label, radius_in], ...] in data units;
    cm = [x, y, label] marks the centre of mass with a red cross; axes = [x name, y name] thin axes through the
    origin; xticks/yticks = [[value, text], ...]."""
    points = points or []
    xs = [p[0] for p in points] + [0.0] + ([cm[0]] if cm else [])
    ys = [p[1] for p in points] + [0.0] + ([cm[1]] if cm else [])
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    k = min((box.width - 2.0) / ((x1 - x0) or 1.0), (box.height - 1.8) / ((y1 - y0) or 1.0))
    ox = 1.0 - x0 * k + (box.width - 2.0 - (x1 - x0) * k) / 2
    oy = 0.9 - y0 * k + (box.height - 1.8 - (y1 - y0) * k) / 2
    cv = Canvas(box.width, box.height, origin=(ox, oy))
    if axes:
        for a, b in (((x0 * k - 0.5, 0), (x1 * k + 0.6, 0)), ((0, y0 * k - 0.5), (0, y1 * k + 0.6))):
            cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=THIN, mutation_scale=1, color=c(d.GRAPHITE), lw=1.0,
                                            shrinkA=0, shrinkB=0, zorder=1))
        cv.label((x1 * k + 0.65, -0.25), axes[0], SMALL, d.GRAPHITE, ha="right")
        cv.label((0.2, y1 * k + 0.55), axes[1], SMALL, d.GRAPHITE, ha="left")
    for v, text in xticks or []:
        cv.line((v * k, 0), (v * k, -0.08), d.GRAPHITE, 1.0)
        cv.label((v * k, -0.3), text, SMALL, d.GRAPHITE)
    for v, text in yticks or []:
        cv.line((0, v * k), (-0.08, v * k), d.GRAPHITE, 1.0)
        cv.label((-0.15, v * k), text, SMALL, d.GRAPHITE, ha="right")
    for x, y, label, r in points:
        cv.ax.add_patch(Circle((x * k, y * k), r, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.3, zorder=4))
        cv.label((x * k + r + 0.08, y * k + r + 0.12), label, SMALL, d.INK, ha="left")
    if cm:
        px, py = cm[0] * k, cm[1] * k
        for dx, dy in ((0.16, 0), (0, 0.16)):
            cv.line((px - dx, py - dy), (px + dx, py + dy), d.CARDINAL, 2.0, z=6)
        cv.label((px + 0.2, py - 0.3), cm[2], SMALL, d.CARDINAL, ha="left")
    return cv.save(stem)


def hoop(box: d.Box, stem: Path, theta: float = 40.0) -> tuple[Path, Path]:
    """A thin hoop of radius r centred on the origin, with a small piece ds (mass dm) at angle theta."""
    w, h = box.width, box.height
    R = min(w, h) / 2 - 0.8
    cv = Canvas(w, h, origin=(w / 2, h / 2))
    for a, b in (((-R - 0.5, 0), (R + 0.6, 0)), ((0, -R - 0.5), (0, R + 0.6))):
        cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=THIN, mutation_scale=1, color=c(d.GRAPHITE), lw=1.0,
                                        shrinkA=0, shrinkB=0, zorder=1))
    cv.label((R + 0.55, -0.25), "$x$", SMALL, d.GRAPHITE)
    cv.label((0.25, R + 0.5), "$y$", SMALL, d.GRAPHITE)
    cv.ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=c(d.INK), lw=2.0, zorder=3))
    cv.ax.add_patch(Arc((0, 0), 2 * R, 2 * R, theta1=theta - 5, theta2=theta + 5, color=c(d.CARDINAL), lw=6,
                        zorder=4))
    t = math.radians(theta)
    cv.line((0, 0), (R * math.cos(t), R * math.sin(t)), d.INK, 1.2, z=3)
    cv.label((R * 0.45 * math.cos(t) - 0.2, R * 0.45 * math.sin(t) + 0.2), "$r$", LABEL_PT)
    cv.angle((0, 0), 0, theta, "")
    cv.label((0.75 * math.cos(t / 2) + 0.1, 0.75 * math.sin(t / 2)), "$\\theta$", SMALL, d.GRAPHITE, ha="left")
    cv.label(((R + 0.4) * math.cos(t), (R + 0.4) * math.sin(t)), "$dm$", LABEL_PT, d.CARDINAL)
    return cv.save(stem)


def rocket(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A rocket of mass m moving right at v, throwing a small mass dm_g backward at speed u relative to it, inside
    a dashed system boundary."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(w / 2 + 0.3, h / 2))
    L, H = 2.2, 0.8
    body = [(-L / 2, -H / 2), (L / 2, -H / 2), (L / 2 + 0.6, 0), (L / 2, H / 2), (-L / 2, H / 2)]
    cv.ax.add_patch(Polygon(body, closed=True, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.label((0, 0), "$m$", LABEL_PT)
    _arrow(cv, (-0.3, H / 2 + 0.45), (1.1, H / 2 + 0.45), d.BLUE)
    cv.label((0.4, H / 2 + 0.8), "$\\vec{v}$", LABEL_PT, d.BLUE)
    gx = -L / 2 - 0.6
    cv.ax.add_patch(Circle((gx, 0), 0.22, facecolor=c(d.CARDINAL), edgecolor=c(d.INK), lw=1.2, zorder=4))
    cv.label((gx, -0.55), "$dm_g$", LABEL_PT, d.CARDINAL)
    _arrow(cv, (gx - 0.3, 0), (gx - 1.3, 0), d.CARDINAL)
    cv.label((gx - 0.8, 0.35), "$\\vec{u}$", LABEL_PT, d.CARDINAL)
    x0, x1 = gx - 1.55, L / 2 + 0.85
    for p, q in (((x0, -1.3), (x1, -1.3)), ((x1, -1.3), (x1, 1.55)), ((x1, 1.55), (x0, 1.55)), ((x0, 1.55), (x0, -1.3))):
        cv.line(p, q, d.GRAPHITE, 0.9, dashed=True)
    cv.label((x0 + 0.1, -1.55), "system: rocket + fuel", SMALL, d.GRAPHITE, ha="left")
    return cv.save(stem)


DRAWERS = {"collide": collide, "bounce": bounce, "masses": masses, "hoop": hoop, "rocket": rocket}
