"""Rolling and angular-momentum diagrams (University Physics chapter 11), drawn in code. Each drawer takes the
picture box and an output stem and returns (svg, png). Shapes are schematic; the deck module writes every label.
No answer is drawn unless the deck module passes it."""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch

SMALL = ANGLE_PT * 0.85
HEAD = "-|>,head_length=9,head_width=3.5"
THIN = "-|>,head_length=7,head_width=2.5"


def _u(deg: float) -> tuple[float, float]:
    return math.cos(math.radians(deg)), math.sin(math.radians(deg))


def _arrow(cv: Canvas, a, b, colour: str, lw: float = 2.5, style: str = HEAD, rad: float = 0.0) -> None:
    kw = {"connectionstyle": f"arc3,rad={rad}"} if rad else {}
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=1, color=c(colour), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=5, **kw))


def _turn(cv: Canvas, centre, r: float, a1: float, a2: float, sign: int, colour: str, label: str) -> None:
    """A curved arrow on a circle about `centre` from angle a1 to a2 (counterclockwise if sign > 0)."""
    tail, head = (a1, a2) if sign > 0 else (a2, a1)
    p = (centre[0] + r * _u(tail)[0], centre[1] + r * _u(tail)[1])
    q = (centre[0] + r * _u(head)[0], centre[1] + r * _u(head)[1])
    _arrow(cv, p, q, colour, 2.2, THIN, 0.25 if sign > 0 else -0.25)
    mid = (a1 + a2) / 2
    cv.label((centre[0] + (r + 0.35) * _u(mid)[0], centre[1] + (r + 0.35) * _u(mid)[1]), label, LABEL_PT, colour)


def rolling_wheel(box: d.Box, stem: Path, velocities: bool = True, top: str = "$2v_{\\mathrm{CM}}$",
                  centre: str = "$v_{\\mathrm{CM}}$", contact: str = "$P$: at rest") -> tuple[Path, Path]:
    """A wheel rolling to the right on level ground without slipping, turning clockwise. With `velocities`, the
    velocity arrows of the top, the centre and the contact point P (zero) are drawn, lengths in the ratio 2 : 1."""
    w, h = box.width, box.height
    R = min((h - 0.9) / 2, w / 3.2)
    cv = Canvas(w, h, origin=(w * 0.36, 0.55))
    hatch(cv, (-w * 0.36 + 0.2, 0), (w * 0.64 - 0.2, 0), (0, -1))
    o = (0, R)
    cv.ax.add_patch(Circle(o, R, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.8, zorder=2))
    cv.ax.plot([0], [R], "o", color=c(d.INK), ms=5, zorder=6)
    cv.line(o, (R * _u(-150)[0], R + R * _u(-150)[1]), d.INK, 1.1, z=3)
    cv.label((-R * 0.43 - 0.05, R * 0.75 - 0.1), "$R$", LABEL_PT)
    _turn(cv, o, R + 0.25, 100, 150, -1, d.BLUE, "$\\omega$")
    cv.ax.plot([0], [0], "o", color=c(d.CARDINAL), ms=7, zorder=6)
    cv.label((0.15, -0.28), contact, SMALL, d.CARDINAL, ha="left")
    if velocities:
        unit = min(1.0, (w * 0.64 - 0.9) / 2)
        cv.ax.plot([0], [2 * R], "o", color=c(d.INK), ms=4, zorder=6)
        _arrow(cv, (0, 2 * R), (2 * unit, 2 * R), d.CARDINAL)
        cv.label((2 * unit + 0.1, 2 * R + 0.25), top, SMALL, d.CARDINAL, ha="left")
        _arrow(cv, o, (unit, R), d.CARDINAL)
        cv.label((unit + 0.12, R + 0.22), centre, SMALL, d.CARDINAL, ha="left")
    return cv.save(stem)


def incline_roll(box: d.Box, stem: Path, theta: float = 30.0, forces: bool = True, height: str = "",
                 angle_text: str = "", accel: str = "$a_{\\mathrm{CM}}$") -> tuple[Path, Path]:
    """A round body rolling down a slope that rises to the left at theta. With `forces`: the weight from the
    centre, the normal force and the static friction (up the slope) at the contact point, and the acceleration
    down the slope. With `height`, the drop from the start to the bottom is marked with that label."""
    w, h = box.width, box.height
    base = w - 0.9
    rise = min(base * math.tan(math.radians(theta)), h - 1.0)
    run = rise / math.tan(math.radians(theta))
    cv = Canvas(w, h, origin=(0.45, 0.45))
    cv.ax.add_patch(Polygon([(0, 0), (run, 0), (0, rise)], closed=True, facecolor="white", edgecolor=c(d.GRAPHITE),
                            lw=1.25, zorder=2))
    cv.angle((run, 0), 180 - theta, 180, angle_text or f"${theta:g}^\\circ$")
    down = _u(-theta)
    norm = (-down[1], down[0])
    R = min(0.55, rise * 0.22)
    s = math.hypot(run, rise) * (0.38 if forces else 0.3)
    foot = (s * down[0], rise + s * down[1])
    o = (foot[0] + R * norm[0], foot[1] + R * norm[1])
    cv.ax.add_patch(Circle(o, R, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.8, zorder=3))
    cv.ax.plot([o[0]], [o[1]], "o", color=c(d.INK), ms=5, zorder=6)
    if forces:
        L = min(1.0, o[1] - 0.1)
        cv.force(o, (o[0], o[1] - L), d.CARDINAL)
        cv.label((o[0] + 0.15, o[1] - L + 0.05), "$m\\vec{g}$", SMALL, d.CARDINAL, ha="left")
        cv.force(foot, (foot[0] + (2 * R + 0.6) * norm[0], foot[1] + (2 * R + 0.6) * norm[1]), d.BLUE)
        tip = (foot[0] + (2 * R + 0.6) * norm[0], foot[1] + (2 * R + 0.6) * norm[1])
        cv.label((tip[0] - 0.25, tip[1] + 0.1), "$\\vec{N}$", SMALL, d.BLUE)
        f_tip = (foot[0] - 0.8 * down[0], foot[1] - 0.8 * down[1])
        cv.force(foot, f_tip, d.INK)
        cv.label((f_tip[0] - 0.05, f_tip[1] - 0.3), "$\\vec{f}_s$", SMALL, d.INK)
        a0 = (o[0] + (R + 0.45) * norm[0], o[1] + (R + 0.45) * norm[1])
        a1 = (a0[0] + 0.8 * down[0], a0[1] + 0.8 * down[1])
        _arrow(cv, a0, a1, d.GRAPHITE, 1.4, THIN)
        cv.label((a1[0] + 0.15, a1[1] + 0.2), accel, SMALL, d.GRAPHITE, ha="left")
    if height:
        x = -0.2
        cv.line((x, 0), (x, o[1]), d.GRAPHITE, 1.0, dashed=True)
        cv.line((x - 0.08, o[1]), (o[0], o[1]), d.GRAPHITE, 0.8, dashed=True)
        cv.label((x - 0.1, o[1] / 2), height, LABEL_PT, d.GRAPHITE, ha="right")
    return cv.save(stem)


def bullet_disk(box: d.Box, stem: Path, bullet: str = "$m,\\ v$", disk: str = "$M$", radius: str = "$R$"
                ) -> tuple[Path, Path]:
    """A disk on a fixed axle, seen along the axle; a bullet flies in along a tangent and strikes the rim."""
    w, h = box.width, box.height
    R = min(h / 2 - 0.5, w / 3.0)
    cv = Canvas(w, h, origin=(w * 0.58, h / 2))
    cv.ax.add_patch(Circle((0, 0), R, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.8, zorder=2))
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=5, zorder=6)
    cv.label((0.2, -0.25), "$O$", SMALL, d.INK, ha="left")
    cv.line((0, 0), (0, R), d.INK, 1.1, z=3)
    cv.label((0.2, R / 2), radius, LABEL_PT, ha="left")
    cv.label((R * 0.45, -R * 0.45), disk, LABEL_PT)
    start = -w * 0.58 + 0.35
    cv.ax.add_patch(Rectangle((start, R - 0.06), 0.3, 0.12, facecolor=c(d.CARDINAL), edgecolor=c(d.INK), lw=0.8,
                              zorder=6))
    _arrow(cv, (start + 0.35, R), (-0.15, R), d.CARDINAL)
    cv.label((start + 0.2, R + 0.35), bullet, SMALL, d.CARDINAL, ha="left")
    return cv.save(stem)


def gyro_side(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A spinning gyroscope disk on a horizontal axle, one end resting on a pivot. Side view: r from the pivot to
    the centre of mass, the weight at the centre, L along the axle, the torque into the page."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.8, 0.6))
    top = min(h - 1.6, 2.0)
    cv.ax.add_patch(Rectangle((-0.12, 0), 0.24, top, facecolor=c(d.GRAPHITE), edgecolor=c(d.INK), lw=1.0, zorder=2))
    hatch(cv, (-0.6, 0), (0.6, 0), (0, -1))
    r = min(w - 2.8, 2.6)
    cv.line((0, top), (r + 0.4, top), d.INK, 2.5, z=3)
    cv.ax.add_patch(Ellipse((r, top), 0.35, 1.5, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.8, zorder=4))
    cv.ax.plot([0], [top], "o", color=c(d.INK), ms=6, zorder=6)
    cv.label((-0.2, top + 0.3), "pivot", SMALL, d.INK, ha="right")
    cv.line((0, top - 0.95), (r, top - 0.95), d.GRAPHITE, 0.9)
    for x in (0, r):
        cv.line((x, top - 0.85), (x, top - 1.05), d.GRAPHITE, 0.9)
    cv.label((r / 2, top - 1.2), "$r$", LABEL_PT, d.GRAPHITE)
    cv.force((r, top), (r, top - min(1.4, top - 0.1)), d.CARDINAL)
    cv.label((r + 0.15, top - 1.25), "$M\\vec{g}$", SMALL, d.CARDINAL, ha="left")
    _arrow(cv, (r + 0.4, top), (r + 1.3, top), d.BLUE)
    cv.label((r + 1.0, top + 0.3), "$\\vec{L}$", LABEL_PT, d.BLUE)
    tx = 0.35
    cv.ax.add_patch(Circle((tx, top + 0.6), 0.16, facecolor="white", edgecolor=c(d.INK), lw=1.2, zorder=6))
    cv.label((tx, top + 0.6), "×", SMALL, d.INK)
    cv.label((tx + 0.3, top + 0.6), "$\\vec{\\tau}$ (into the page)", SMALL, d.INK, ha="left")
    return cv.save(stem)


def gyro_top(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Seen from above: the tip of L moves on a circle about the pivot; in a time dt it gains dL = tau dt at right
    angles to L, so L turns through d-phi."""
    w, h = box.width, box.height
    R = min(w, h) / 2 - 0.7
    cv = Canvas(w, h, origin=(w / 2, h / 2))
    cv.ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=c(d.GRAPHITE), lw=1.0, ls="--", zorder=2))
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=5, zorder=6)
    cv.label((-0.15, -0.25), "pivot", SMALL, d.INK, ha="right")
    phi = 25.0
    _arrow(cv, (0, 0), (R, 0), d.BLUE)
    cv.label((R * 0.55, -0.3), "$\\vec{L}$", LABEL_PT, d.BLUE)
    tip = (R * _u(phi)[0], R * _u(phi)[1])
    _arrow(cv, (0, 0), tip, d.BLUE, 1.4, THIN)
    _arrow(cv, (R, 0), tip, d.CARDINAL, 2.0, THIN)
    cv.label((R + 0.45, tip[1] / 2), "$d\\vec{L}$", SMALL, d.CARDINAL)
    cv.angle((0, 0), 0, phi, "$d\\phi$")
    _turn(cv, (0, 0), R + 0.3, 60, 110, 1, d.GRAPHITE, "$\\omega_P$")
    return cv.save(stem)


DRAWERS = {"rolling_wheel": rolling_wheel, "incline_roll": incline_roll, "bullet_disk": bullet_disk,
           "gyro_side": gyro_side, "gyro_top": gyro_top}
