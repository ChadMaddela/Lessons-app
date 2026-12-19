"""Concept diagrams for rigid bodies (torque, lever arm, signs, a beam on two supports), drawn in code.

Each drawer takes the picture box and an output stem (and, where needed, values computed in code) and returns
(svg, png). Lengths that carry meaning are drawn to scale.
"""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import DOT_R, add, u

THIN = "-|>,head_length=9,head_width=3.5"


def _dot(cv: Canvas, p, r: float = DOT_R, color: str = d.INK) -> None:
    cv.ax.add_patch(Circle(p, r, color=c(color), zorder=5))


def _hinge(cv: Canvas, p) -> None:
    """The axis: an open ring around a dot."""
    cv.ax.add_patch(Circle(p, 0.16, facecolor=c(d.WHITE), edgecolor=c(d.INK), lw=1.5, zorder=4))
    _dot(cv, p)


def _bar(cv: Canvas, a, b, half: float = 0.09) -> None:
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    length = math.dist(a, b)
    cv.ax.add_patch(Rectangle((a[0], a[1] - half), length, 2 * half, angle=ang, rotation_point=a,
                              facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))


def lever_arm(box: d.Box, stem: Path, perp: bool = False) -> tuple[Path, Path]:
    """A wrench turning about O: force F at point P, angle theta between OP and F. With perp=True the line of
    action is extended and the lever arm (perpendicular from O) is marked."""
    cv = Canvas(box.width, box.height, origin=(0.6, box.height * 0.35))
    o, r_len, theta = (0.0, 0.0), 2.6, 60.0
    p = (r_len, 0.0)
    _bar(cv, o, p)
    _hinge(cv, o)
    cv.label((-0.3, 0.45), "$O$ (axis)", ANGLE_PT, d.GRAPHITE, ha="left")
    _dot(cv, p)
    f_head = add(p, u(theta), 1.7)
    cv.force(p, f_head, d.INK)
    cv.label(add(f_head, (0.3, 0.0)), "$F$", LABEL_PT)
    cv.line(p, (r_len + 1.0, 0), d.GRAPHITE, 1.0, dashed=True)
    cv.angle(p, 0, theta, r"$\theta$")
    cv.label((r_len / 2, -0.4), "$r$", LABEL_PT)
    if perp:
        back = add(p, u(theta), -1.9)
        cv.line(back, f_head, d.GRAPHITE, 1.0, dashed=True)
        foot = add(p, u(theta), -r_len * math.cos(math.radians(theta)))
        cv.line(o, foot, d.CARDINAL, 2.5)
        mid = (o[0] / 2 + foot[0] / 2, o[1] / 2 + foot[1] / 2)
        cv.label(add(mid, (-0.25, -0.4)), r"$r_{\perp}$", LABEL_PT, d.CARDINAL)
        cv.label((-0.4, box.height * 0.55), "lever arm = $r\\,\\sin\\theta$", ANGLE_PT, d.CARDINAL, ha="left")
    return cv.save(stem)


def torque_signs(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Two bars on axes: counterclockwise turning is +, clockwise is -."""
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    for cx, up_end, text in ((box.width * 0.27, 1, "counterclockwise\n$+$"),
                             (box.width * 0.73, -1, "clockwise\n$-$")):
        a, b = (cx - 1.1, 0.0), (cx + 1.1, 0.0)
        _bar(cv, a, b)
        _hinge(cv, (cx, 0.0))
        # both pushes act at the right end: up turns it counterclockwise, down turns it clockwise
        if up_end == 1:
            cv.force((b[0], -1.1), (b[0], -0.12), d.INK)
        else:
            cv.force((b[0], 1.1), (b[0], 0.12), d.INK)
        # arrow over the top: counterclockwise runs right to left, clockwise left to right
        lo, hi = add((cx, 0.0), (0.75, 0.55)), add((cx, 0.0), (-0.75, 0.55))
        tail, head = (lo, hi) if up_end == 1 else (hi, lo)
        cv.ax.add_patch(FancyArrowPatch(tail, head, connectionstyle=f"arc3,rad={0.45 if up_end == 1 else -0.45}",
                                        arrowstyle=THIN, mutation_scale=1, color=c(d.CARDINAL), lw=2, zorder=4))
        cv.label((cx, -1.65), text, ANGLE_PT, d.GRAPHITE)
    return cv.save(stem)


def two_support_beam(box: d.Box, stem: Path, d_len: float, x: float, front: str, rear: str,
                     pivot: str = "cg") -> tuple[Path, Path]:
    """The car as a beam, to scale: front axle at the left, rear axle d_len to the right, centre of gravity x from
    the rear axle. Upward forces at the axles, the weight down at the centre of gravity, the pivot ringed."""
    cv = Canvas(box.width, box.height, origin=(0.5, box.height * 0.5))
    k = (box.width - 1.0) / d_len
    xf, xr, xg = 0.0, d_len * k, (d_len - x) * k
    cv.line((xf, 0), (xr, 0), d.BLUE, 5, z=3)
    for px in (xf, xg, xr):
        _dot(cv, (px, 0))
    cv.force((xf, 0), (xf, 1.4), d.CARDINAL)
    cv.force((xr, 0), (xr, 1.4), d.CARDINAL)
    cv.force((xg, 0), (xg, -1.5), d.CARDINAL)
    cv.label((xf + 0.15, 1.65), f"$F_{{\\mathrm{{F}}}} = {front}\\,w$", ANGLE_PT, ha="left")
    cv.label((xr - 0.15, 1.65), f"$F_{{\\mathrm{{R}}}} = {rear}\\,w$", ANGLE_PT, ha="right")
    cv.label((xg + 0.2, -1.4), "$w$", LABEL_PT, ha="left")
    cv.label((xg, 0.35), "CG", ANGLE_PT, d.GRAPHITE)
    cv.label((xf, -0.35), "front", ANGLE_PT, d.GRAPHITE, ha="left")
    cv.label((xr, -0.35), "rear", ANGLE_PT, d.GRAPHITE, ha="right")
    y_dim = -0.9
    for a, b, text in ((xf, xg, "$d - x$"), (xg, xr, "$x$")):
        cv.ax.add_patch(FancyArrowPatch((a, y_dim), (b, y_dim), arrowstyle="<|-|>,head_length=7,head_width=2.5",
                                        mutation_scale=1, color=c(d.GRAPHITE), lw=1.0, zorder=3))
        cv.label(((a + b) / 2 + (0.0 if text == "$x$" else -0.3), y_dim - 0.3), text, ANGLE_PT, d.GRAPHITE)
    cv.ax.add_patch(FancyArrowPatch((xf, -1.9), (xr, -1.9), arrowstyle="<|-|>,head_length=7,head_width=2.5",
                                    mutation_scale=1, color=c(d.GRAPHITE), lw=1.0, zorder=3))
    cv.label(((xf + xr) / 2, -2.2), f"$d = {d_len:.2f}$ m", ANGLE_PT, d.GRAPHITE)
    ring = xg if pivot == "cg" else xf
    cv.ax.add_patch(Circle((ring, 0), 0.22, fill=False, edgecolor=c(d.CARDINAL), lw=2, zorder=6))
    cv.label((ring, 0.75 if pivot == "cg" else -0.75), "pivot", ANGLE_PT, d.CARDINAL)
    return cv.save(stem)


def _dim(cv: Canvas, a: float, b: float, y: float, text: str) -> None:
    cv.ax.add_patch(FancyArrowPatch((a, y), (b, y), arrowstyle="<|-|>,head_length=7,head_width=2.5",
                                    mutation_scale=1, color=c(d.GRAPHITE), lw=1.0, zorder=3))
    cv.label(((a + b) / 2, y - 0.22), text, ANGLE_PT, d.GRAPHITE)


def beam_loads(box: d.Box, stem: Path, length: float, loads: list, pivot: float | None = None,
               dims: list | None = None, fulcrum: float | None = None, hinge: float | None = None,
               left_label: str = "", right_label: str = "") -> tuple[Path, Path]:
    """A horizontal beam (to scale) with vertical point forces. loads: [x, "up"|"down", label]; dims: [a, b, label]
    in beam units; pivot rings a point; fulcrum draws a wedge under a point; hinge draws a hinge at a point."""
    n_dims = len(dims or [])
    below = 1.3 + 0.5 * n_dims + 0.3  # room for down arrows, then one row per dimension
    cv = Canvas(box.width, box.height, origin=(0.6, max(below, box.height * 0.45)))
    k = (box.width - 1.2) / length
    cv.line((0, 0), (length * k, 0), d.BLUE, 5, z=3)
    for x, way, text in loads:
        px = x * k
        _dot(cv, (px, 0))
        if way == "up":
            cv.force((px, 0), (px, 1.1), d.CARDINAL)
            cv.label((px, 1.33), text, ANGLE_PT)
        else:
            cv.force((px, 0), (px, -0.9), d.CARDINAL)
            cv.label((px, -1.12), text, ANGLE_PT)
    if fulcrum is not None:
        fx = fulcrum * k
        cv.ax.add_patch(Polygon([(fx, -0.07), (fx - 0.22, -0.45), (fx + 0.22, -0.45)], closed=True,
                                facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=2))
    if hinge is not None:
        _hinge(cv, (hinge * k, 0))
    if pivot is not None:
        cv.ax.add_patch(Circle((pivot * k, 0), 0.22, fill=False, edgecolor=c(d.CARDINAL), lw=2, zorder=6))
    if left_label:
        cv.label((-0.1, 0.35), left_label, ANGLE_PT, d.GRAPHITE, ha="right")
    if right_label:
        cv.label((length * k + 0.1, 0.35), right_label, ANGLE_PT, d.GRAPHITE, ha="left")
    for i, (a, b, text) in enumerate(dims or []):
        _dim(cv, a * k, b * k, -1.5 - 0.5 * i, text)
    return cv.save(stem)


def ladder(box: d.Box, stem: Path, angle: float) -> tuple[Path, Path]:
    """A uniform ladder against a smooth wall at `angle` degrees to the floor: wall push F, floor normal N,
    floor friction f, weight w at the middle."""
    cv = Canvas(box.width, box.height, origin=(0.4, 0.6))
    rad = math.radians(angle)
    length = min((box.height - 1.3) / math.sin(rad), (box.width - 1.6) / math.cos(rad))
    xw = 0.3 + length * math.cos(rad)
    base, top = (0.3, 0.0), (xw, length * math.sin(rad))
    cv.line((-0.3, 0), (xw + 0.4, 0), d.GRAPHITE, 1.5)
    cv.line((xw + 0.05, 0), (xw + 0.05, top[1] + 0.5), d.GRAPHITE, 1.5)
    _bar(cv, base, top, half=0.07)
    mid = ((base[0] + top[0]) / 2, (base[1] + top[1]) / 2)
    _dot(cv, mid)
    cv.force(top, add(top, (-1.0, 0)), d.CARDINAL)
    cv.label(add(top, (-1.25, 0.0)), "$F$", LABEL_PT)
    cv.force(base, add(base, (0, 1.1)), d.CARDINAL)
    cv.label(add(base, (-0.3, 0.95)), "$N$", LABEL_PT)
    cv.force(base, add(base, (0.9, 0)), d.CARDINAL)
    cv.label(add(base, (0.95, -0.3)), "$f$", LABEL_PT)
    cv.force(mid, add(mid, (0, -1.0)), d.CARDINAL)
    cv.label(add(mid, (0.3, -0.85)), "$w$", LABEL_PT)
    cv.angle(base, 0, angle, r"$\beta$")
    cv.label((xw + 0.25, top[1] * 0.5), "smooth\nwall", ANGLE_PT, d.GRAPHITE, ha="left")
    return cv.save(stem)


DRAWERS = {"lever_arm": lever_arm, "torque_signs": torque_signs, "two_support_beam": two_support_beam,
           "beam_loads": beam_loads, "ladder": ladder}
