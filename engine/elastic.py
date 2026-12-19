"""Concept diagrams for stress and strain (rod in tension or compression, a squeezed cube, a sheared block, a
stress-strain curve), drawn in code. Each drawer takes the picture box and an output stem and returns (svg, png)."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch

THIN = "<|-|>,head_length=7,head_width=2.5"


def _dim(cv: Canvas, a, b, text: str, off=(0.0, -0.3)) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=THIN, mutation_scale=1, color=c(d.GRAPHITE), lw=1.0, zorder=3))
    cv.label(((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]), text, ANGLE_PT, d.GRAPHITE)


def rod_axial(box: d.Box, stem: Path, mode: str = "tension") -> tuple[Path, Path]:
    """A rod of original length L0 (dashed) pulled longer (tension) or pushed shorter (compression) by F."""
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    x0, l0, h = 0.9, box.width - 2.6, 0.5
    dl = 0.55 if mode == "tension" else -0.55
    cv.ax.add_patch(Rectangle((x0, -h / 2 + 0.9), l0, h, fill=False, edgecolor=c(d.GRAPHITE), lw=1.0,
                              linestyle=(0, (4, 3)), zorder=2))
    cv.label((x0 + l0 / 2, 0.9 + h / 2 + 0.3), "before", ANGLE_PT, d.GRAPHITE)
    cv.ax.add_patch(Rectangle((x0, -h / 2 - 0.4), l0 + dl, h, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5,
                              zorder=3))
    end = x0 + l0 + dl
    y = -0.4
    if mode == "tension":
        cv.force((x0, y), (x0 - 0.75, y), d.CARDINAL)
        cv.force((end, y), (end + 0.75, y), d.CARDINAL)
    else:
        cv.force((x0 - 0.75, y), (x0, y), d.CARDINAL)
        cv.force((end + 0.75, y), (end, y), d.CARDINAL)
    cv.label((x0 - 0.45, y + 0.4), "$F$", LABEL_PT)
    cv.label((end + 0.45, y + 0.4), "$F$", LABEL_PT)
    _dim(cv, (x0, -1.35), (x0 + l0, -1.35), "$L_0$")
    a, b = sorted((x0 + l0, end))
    cv.line((x0 + l0, 0.9 - h / 2), (x0 + l0, -1.9), d.GRAPHITE, 0.8, dashed=True)
    cv.line((end, -0.4 - h / 2), (end, -1.9), d.GRAPHITE, 0.8, dashed=True)
    _dim(cv, (a, -1.75), (b, -1.75), r"$\Delta L$", off=(0.0, -0.32))
    cv.label((x0 + (l0 + dl) / 2, y), "area $A$", ANGLE_PT, d.INK)
    return cv.save(stem)


def bulk_cube(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A block squeezed equally from every side: its volume shrinks from V0 by Delta V."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    big, small = 1.5, 1.25
    cv.ax.add_patch(Rectangle((-big / 2, -big / 2), big, big, fill=False, edgecolor=c(d.GRAPHITE), lw=1.0,
                              linestyle=(0, (4, 3)), zorder=2))
    cv.ax.add_patch(Rectangle((-small / 2, -small / 2), small, small, facecolor=c(d.MIST), edgecolor=c(d.INK),
                              lw=1.5, zorder=3))
    for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for t in (-0.35, 0.35):
            tail = (sx * 1.65 + (t if sx == 0 else 0), sy * 1.65 + (t if sy == 0 else 0))
            head = (sx * (small / 2 + 0.03) + (t if sx == 0 else 0), sy * (small / 2 + 0.03) + (t if sy == 0 else 0))
            cv.force(tail, head, d.CARDINAL)
    cv.label((0, 0), "$V_0 + \\Delta V$", ANGLE_PT)
    cv.label((0, -0.3), r"($\Delta V < 0$)", ANGLE_PT * 0.8, d.GRAPHITE)
    cv.label((big / 2 + 0.05, big / 2 + 0.2), "$V_0$", ANGLE_PT, d.GRAPHITE, ha="left")
    cv.label((0, -2.05), "the same push on every face", ANGLE_PT, d.GRAPHITE)
    return cv.save(stem)


def shear_block(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A block fixed at the bottom, pushed sideways at the top: it leans over by Delta x."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2 - 0.2, box.height / 2 - 0.3))
    w, h, dx = 2.0, 1.7, 0.45
    x0 = -w / 2
    hatch(cv, (x0 - 0.4, -h / 2), (x0 + w + 0.9, -h / 2), (0, -1))
    cv.ax.add_patch(Rectangle((x0, -h / 2), w, h, fill=False, edgecolor=c(d.GRAPHITE), lw=1.0,
                              linestyle=(0, (4, 3)), zorder=2))
    cv.ax.add_patch(Polygon([(x0, -h / 2), (x0 + w, -h / 2), (x0 + w + dx, h / 2), (x0 + dx, h / 2)], closed=True,
                            facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.force((x0 + dx + 0.2, h / 2 + 0.25), (x0 + dx + w - 0.1, h / 2 + 0.25), d.CARDINAL)
    cv.label((x0 + dx + w / 2, h / 2 + 0.6), r"$F_{\parallel}$ on area $A$", ANGLE_PT)
    cv.force((x0 + w - 0.2, -h / 2 - 0.25), (x0 + 0.1, -h / 2 - 0.25), d.CARDINAL)
    cv.label((x0 + w / 2, -h / 2 - 0.55), r"$F_{\parallel}$ from the floor", ANGLE_PT)
    _dim(cv, (x0 + w, h / 2 + 0.05), (x0 + w + dx, h / 2 + 0.05), r"$\Delta x$", off=(0.45, 0.0))
    _dim(cv, (x0 - 0.3, -h / 2), (x0 - 0.3, h / 2), "$L_0$", off=(-0.3, 0.0))
    return cv.save(stem)


def stress_strain(box: d.Box, stem: Path, highlight: str = "") -> tuple[Path, Path]:
    """A typical stress-strain curve for a metal (shape only, no values): straight to the proportional limit H,
    elastic to E, plastic after, highest at the ultimate stress U, ending at fracture; unloading from P leaves a permanent stretch. `highlight` names
    the point a slide is about (H, E, P, U or fracture): it is ringed in red."""
    cv = Canvas(box.width, box.height, origin=(0.7, 0.7))
    wx, hy = box.width - 1.3, box.height - 1.4
    cv.ax.add_patch(FancyArrowPatch((0, 0), (wx, 0), arrowstyle="-|>,head_length=8,head_width=3", mutation_scale=1,
                                    color=c(d.INK), lw=1.25))
    cv.ax.add_patch(FancyArrowPatch((0, 0), (0, hy), arrowstyle="-|>,head_length=8,head_width=3", mutation_scale=1,
                                    color=c(d.INK), lw=1.25))
    cv.label((wx, -0.35), "strain", ANGLE_PT, ha="right")
    cv.label((0.15, hy - 0.05), "stress", ANGLE_PT, ha="left", va="top")
    s = np.linspace(0, 1, 200)
    xs = wx * 0.85 * s
    slope = 0.55 * hy / (0.1 * wx)
    lin_end = 0.1 * wx
    ys = np.where(xs <= lin_end, slope * xs,
                  0.55 * hy + 0.33 * hy * np.sin(np.clip((xs - lin_end) / (0.75 * wx - lin_end), 0, 1) * np.pi * 0.75))
    ys = np.where(xs > 0.75 * wx, ys[np.searchsorted(xs, 0.75 * wx)] - (xs - 0.75 * wx) * 0.9, ys)
    cv.ax.plot(xs, ys, color=c(d.CARDINAL), lw=2.5, zorder=4)
    h = (lin_end, slope * lin_end)
    e_x = lin_end * 1.35
    e = (e_x, float(np.interp(e_x, xs, ys)))
    p_x = 0.32 * wx
    p = (p_x, float(np.interp(p_x, xs, ys)))
    f = (xs[-1], ys[-1])
    top = int(np.argmax(ys))
    u = (float(xs[top]), float(ys[top]))
    cv.line(p, (p[0] - p[1] / slope, 0), d.BLUE, 1.5, dashed=True)
    for pt, name, off in ((h, "H", (-0.3, 0.2)), (e, "E", (0.1, 0.3)), (p, "P", (-0.15, 0.3)), (u, "U", (0.0, 0.3)), (f, "fracture", (0.1, -0.3))):
        cv.ax.plot([pt[0]], [pt[1]], "o", color=c(d.INK), ms=5, zorder=5)
        if name == highlight:
            cv.ax.plot([pt[0]], [pt[1]], "o", mfc="none", mec=c(d.CARDINAL), mew=2.0, ms=16, zorder=6)
        cv.label((pt[0] + off[0], pt[1] + off[1]), name, ANGLE_PT, ha="left" if name == "fracture" else "center")
    cv.label((p[0] - p[1] / slope, -0.35), "permanent\nstretch", ANGLE_PT * 0.8, d.BLUE)
    cv.label((0.09 * wx, 0.4 * hy), "elastic", ANGLE_PT * 0.8, d.GRAPHITE, ha="left")
    cv.label((0.55 * wx, 0.45 * hy), "plastic", ANGLE_PT * 0.8, d.GRAPHITE)
    return cv.save(stem)


DRAWERS = {"rod_axial": rod_axial, "bulk_cube": bulk_cube, "shear_block": shear_block,
           "stress_strain": stress_strain}
