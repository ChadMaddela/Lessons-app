"""Oscillation diagrams (University Physics chapter 15), drawn in code. Each drawer takes the picture box and an
output stem and returns (svg, png). Shapes are schematic; the deck module writes every label. Graphs of x(t),
energy and resonance use kinematics.graph with points computed in the deck module."""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Arc, Circle, Ellipse, FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch, spring_path

SMALL = ANGLE_PT * 0.85
HEAD = "-|>,head_length=9,head_width=3.5"
THIN = "-|>,head_length=7,head_width=2.5"
BOTH = "<|-|>,head_length=7,head_width=2.5"


def _arrow(cv: Canvas, a, b, colour: str, lw: float = 2.5, style: str = HEAD, dashed: bool = False) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=1, color=c(colour), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=5, linestyle="--" if dashed else "-"))


def _spring(cv: Canvas, a, b, teeth: int = 9, amp: float = 0.12) -> None:
    pts = spring_path(a, b, teeth=teeth, amp=amp)
    cv.ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c(d.INK), lw=1.4, zorder=3)


def _block(cv: Canvas, x: float, y: float, w: float, h: float, text: str = "") -> None:
    cv.ax.add_patch(Rectangle((x, y), w, h, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    if text:
        cv.label((x + w / 2, y + h / 2), text, LABEL_PT)


def spring_amp(box: d.Box, stem: Path, at: float = 1.0, marks: list | None = None, force: str = "",
               velocity: str = "") -> tuple[Path, Path]:
    """A block on a frictionless floor tied to a wall by a spring. Dashed lines mark the block's centre at
    −A, 0 (equilibrium) and +A; the block is drawn at `at` × A. With `force`, the restoring force on the block
    (towards 0) carries that label; with `velocity`, a velocity arrow to the right carries that label."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.4, h / 2 - 0.6))
    floor = w - 0.8
    hatch(cv, (0, 0), (0, 1.3), (-1, 0))
    hatch(cv, (0, 0), (floor, 0), (0, -1))
    bw = 0.8
    x0 = floor * 0.5
    A = min(1.2, floor - x0 - bw / 2 - 0.1, x0 - bw / 2 - 0.7)
    xc = x0 + at * A
    _spring(cv, (0, bw / 2), (xc - bw / 2, bw / 2))
    _block(cv, xc - bw / 2, 0, bw, bw, "$m$")
    for j, text in zip((-1, 0, 1), marks or ["$-A$", "$0$", "$+A$"]):
        cv.line((x0 + j * A, -0.1), (x0 + j * A, bw + 0.25), d.GRAPHITE, 0.8, dashed=True)
        cv.label((x0 + j * A, -0.4), text, SMALL, d.GRAPHITE)
    if force and at:
        sgn = -1 if at > 0 else 1
        _arrow(cv, (xc, bw + 0.45), (xc + sgn * 0.9, bw + 0.45), d.CARDINAL)
        cv.label((xc + sgn * 0.45, bw + 0.75), force, SMALL, d.CARDINAL)
    if velocity:
        yv = bw + (1.15 if force and at else 0.45)
        _arrow(cv, (xc, yv), (xc + 0.9, yv), d.BLUE)
        cv.label((xc + 0.45, yv + 0.3), velocity, SMALL, d.BLUE)
    return cv.save(stem)


def spring_vertical(box: d.Box, stem: Path, captions: list | None = None, stretch: str = "$\\Delta L$",
                    disp: str = "$y$") -> tuple[Path, Path]:
    """Three copies of one spring hung from a ceiling: relaxed; at rest with a block (stretched by `stretch`,
    the spring force balancing the weight); and pulled down a further `disp` below that equilibrium."""
    w, h = box.width, box.height
    s = (h - 1.4) / 3.6
    L0, dL, y, bw, bh = 1.2 * s, 0.8 * s, 0.6 * s, 0.6, 0.5
    xs = (w * 0.17, w * 0.5, w * 0.83)
    cv = Canvas(w, h, origin=(0, h - 0.35))
    hatch(cv, (0.15, 0), (w - 0.15, 0), (0, 1))
    caps = captions or ["relaxed", "equilibrium", "displaced"]
    ends = (L0, L0 + dL, L0 + dL + y)
    for x, end, cap in zip(xs, ends, caps):
        _spring(cv, (x, 0), (x, -end), teeth=8, amp=0.13)
        cv.label((x, -(L0 + dL + y) - bh - 0.4), cap, SMALL, d.GRAPHITE)
    cv.ax.plot([xs[0]], [-L0], "o", color=c(d.INK), ms=4, zorder=6)
    for x, end in zip(xs[1:], ends[1:]):
        _block(cv, x - bw / 2, -end - bh, bw, bh, "$m$")
    for yy in (-L0, -L0 - dL):
        cv.line((xs[0] - 0.3, yy), (w - 0.15, yy), d.GRAPHITE, 0.8, dashed=True)
    xm = (xs[0] + xs[1]) / 2
    _arrow(cv, (xm, -L0), (xm, -L0 - dL), d.GRAPHITE, 1.1, BOTH)
    cv.label((xm + 0.1, -L0 - dL / 2), stretch, SMALL, d.GRAPHITE, ha="left")
    xd = (xs[1] + xs[2]) / 2 + 0.15
    _arrow(cv, (xd, -L0 - dL), (xd, -L0 - dL - y), d.GRAPHITE, 1.1, BOTH)
    cv.label((xd + 0.1, -L0 - dL - y / 2), disp, SMALL, d.GRAPHITE, ha="left")
    return cv.save(stem)


def peg_shadow(box: d.Box, stem: Path, theta: float = 50.0, show: str = "x", radius: str = "$A$",
               angle: str = "$\\omega t$", vec: str = "", comp: str = "",
               marks: list | None = None) -> tuple[Path, Path]:
    """A peg on the rim of a disk turning counterclockwise, with its shadow on an x axis below. The radius is
    `radius`, the angle from the x axis `angle`. show = "x": the shadow's position is marked with `comp`;
    "v": the peg's velocity (tangent, `vec`) and the shadow's velocity (`comp`); "a": the peg's centripetal
    acceleration (`vec`) and the shadow's acceleration (`comp`)."""
    w, h = box.width, box.height
    R = min((h - 2.0) / 2, w / 2 - 1.2, 1.5)
    cv = Canvas(w, h, origin=(w / 2, h - R - 0.75))
    th = math.radians(theta)
    peg = (R * math.cos(th), R * math.sin(th))
    cv.ax.add_patch(Circle((0, 0), R, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.8, zorder=2))
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=5, zorder=6)
    cv.line((0, 0), (R + 0.3, 0), d.GRAPHITE, 0.8, dashed=True)
    cv.line((0, 0), peg, d.INK, 1.2, z=3)
    cv.label((peg[0] / 2 - 0.2, peg[1] / 2 + 0.15), radius, LABEL_PT, ha="right")
    cv.angle((0, 0), 0, theta, angle)
    cv.ax.plot([peg[0]], [peg[1]], "o", color=c(d.CARDINAL), ms=9, zorder=6)
    ya = -R - 0.55
    _arrow(cv, (-R - 0.6, ya), (R + 0.8, ya), d.INK, 1.25, THIN)
    cv.label((R + 0.9, ya), "$x$", LABEL_PT, ha="left")
    for v, text in zip((-R, 0, R), marks or ["$-A$", "$0$", "$A$"]):
        cv.line((v, ya - 0.07), (v, ya + 0.07), d.INK, 1.0)
        cv.label((v, ya - 0.3), text, SMALL, d.GRAPHITE)
    cv.line(peg, (peg[0], ya), d.GRAPHITE, 0.8, dashed=True)
    cv.ax.plot([peg[0]], [ya], "o", color=c(d.BLUE), ms=8, zorder=6)
    if show == "x" and comp:
        cv.label((peg[0] + 0.12, ya + 0.3), comp, SMALL, d.BLUE, ha="left")
    elif show in ("v", "a"):
        L = 1.0 if show == "v" else 0.8
        u = (-math.sin(th), math.cos(th)) if show == "v" else (-math.cos(th), -math.sin(th))
        tip = (peg[0] + L * u[0], peg[1] + L * u[1])
        _arrow(cv, peg, tip, d.CARDINAL)
        if show == "v":
            cv.label((tip[0] + 0.15, tip[1] + 0.2), vec, SMALL, d.CARDINAL)
        else:
            mid = (peg[0] + 0.5 * L * u[0] + 0.3 * math.sin(th), peg[1] + 0.5 * L * u[1] - 0.3 * math.cos(th))
            cv.label(mid, vec, SMALL, d.CARDINAL, ha="left")
        _arrow(cv, (peg[0], ya), (peg[0] + L * u[0], ya), d.BLUE)
        cv.label((peg[0] + L * u[0] / 2, ya + 0.3), comp, SMALL, d.BLUE)
    return cv.save(stem)


def pendulum_forces(box: d.Box, stem: Path, theta: float = 25.0, angle: str = "$\\theta$",
                    length: str = "$L$", arc: str = "$s$") -> tuple[Path, Path]:
    """A simple pendulum hung from a ceiling, the string at `theta` from the vertical. On the bob: the tension
    (along the string), the weight, and the weight's parts along the swing (mg sin θ, back towards the lowest
    point) and along the string (mg cos θ). The arc length from the lowest point is `arc`."""
    w, h = box.width, box.height
    L = h - 2.3
    cv = Canvas(w, h, origin=(w * 0.4, h - 0.4))
    hatch(cv, (-1.0, 0), (1.0, 0), (0, 1))
    th = math.radians(theta)
    bob = (L * math.sin(th), -L * math.cos(th))
    cv.line((0, 0), (0, -L - 0.2), d.GRAPHITE, 0.8, dashed=True)
    cv.line((0, 0), bob, d.INK, 1.4, z=3)
    cv.ax.add_patch(Arc((0, 0), 2 * L, 2 * L, theta1=-90, theta2=-90 + theta, color=c(d.GRAPHITE), lw=1.0,
                        ls="--", zorder=2))
    mid = math.radians(-90 + theta / 2)
    cv.label(((L + 0.2) * math.cos(mid), (L + 0.2) * math.sin(mid)), arc, SMALL, d.GRAPHITE)
    cv.angle((0, 0), -90, -90 + theta, angle)
    cv.label((bob[0] / 2 + 0.2, bob[1] / 2), length, LABEL_PT, ha="left")
    cv.ax.add_patch(Circle(bob, 0.16, facecolor=c(d.CARDINAL), edgecolor=c(d.INK), lw=1.2, zorder=6))
    up = (-math.sin(th), math.cos(th))
    t_tip = (bob[0] + 1.1 * up[0], bob[1] + 1.1 * up[1])
    cv.force(bob, t_tip, d.BLUE)
    cv.label((t_tip[0] - 0.15, t_tip[1] - 0.05), "$\\vec{F}_T$", SMALL, d.BLUE, ha="right")
    W = 1.5
    cv.force(bob, (bob[0], bob[1] - W), d.CARDINAL)
    cv.label((bob[0] + 0.12, bob[1] - W - 0.15), "$m\\vec{g}$", SMALL, d.CARDINAL, ha="left")
    tan = (-math.cos(th), -math.sin(th))
    p = (bob[0] + W * math.sin(th) * tan[0], bob[1] + W * math.sin(th) * tan[1])
    _arrow(cv, bob, p, d.GRAPHITE, 1.6, THIN, dashed=True)
    cv.label((p[0] - 0.05, p[1] - 0.3), "$mg\\,\\sin\\theta$", SMALL, d.GRAPHITE, ha="right")
    q = (bob[0] - W * math.cos(th) * up[0], bob[1] - W * math.cos(th) * up[1])
    _arrow(cv, bob, q, d.GRAPHITE, 1.6, THIN, dashed=True)
    cv.label((q[0] + 0.12, q[1] + 0.1), "$mg\\,\\cos\\theta$", SMALL, d.GRAPHITE, ha="left")
    return cv.save(stem)


def physical_pendulum(box: d.Box, stem: Path, theta: float = 20.0, angle: str = "$\\theta$",
                      length: str = "$L$") -> tuple[Path, Path]:
    """A flat body of any shape hung on a pivot O and turned `theta` from its rest position. The line from O
    to the centre of mass (length `length`) and the weight at the centre of mass are drawn."""
    w, h = box.width, box.height
    k = (h - 1.4) / 2.6
    Lc = 1.25 * k
    shape = [(-0.35, 0.3), (0.4, 0.25), (0.75, -1.0), (0.45, -2.2), (-0.35, -2.4), (-0.8, -1.4), (-0.55, -0.4)]
    th = math.radians(theta)

    def rot(p):
        x, y = p[0] * k, p[1] * k
        return x * math.cos(th) - y * math.sin(th), x * math.sin(th) + y * math.cos(th)

    cv = Canvas(w, h, origin=(w * 0.42, h - 0.6))
    cv.ax.add_patch(Polygon([rot(p) for p in shape], closed=True, facecolor=c(d.MIST), edgecolor=c(d.INK),
                            lw=1.6, zorder=2))
    cm = rot((0, -Lc / k))
    cv.line((0, 0), (0, -Lc - 0.5), d.GRAPHITE, 0.8, dashed=True)
    cv.line((0, 0), cm, d.INK, 1.2, z=3)
    cv.label((cm[0] / 2 + 0.15, cm[1] / 2), length, LABEL_PT, ha="left")
    cv.angle((0, 0), -90, -90 + theta, angle)
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=7, zorder=6)
    cv.label((-0.2, 0.1), "$O$", SMALL, ha="right")
    cv.ax.plot([cm[0]], [cm[1]], "o", color=c(d.CARDINAL), ms=7, zorder=6)
    cv.label((cm[0] + 0.15, cm[1] + 0.2), "CM", SMALL, d.CARDINAL, ha="left")
    cv.force(cm, (cm[0], cm[1] - 1.1), d.CARDINAL)
    cv.label((cm[0] + 0.12, cm[1] - 1.15), "$M\\vec{g}$", SMALL, d.CARDINAL, ha="left")
    return cv.save(stem)


def torsion(box: d.Box, stem: Path, angle: str = "$\\theta$", wire: str = "wire ($\\kappa$)",
            torque: str = "$\\tau = -\\kappa\\theta$") -> tuple[Path, Path]:
    """A rod hung at its centre from a wire, seen from slightly above: its rest position dashed, the rod twisted
    by `angle` around the wire, and the wire's restoring torque `torque`."""
    w, h = box.width, box.height
    a, b = min(w / 2 - 0.5, 2.2), 0.55
    H = h - 1.8
    cv = Canvas(w, h, origin=(w / 2, h - 0.35))
    hatch(cv, (-1.0, 0), (1.0, 0), (0, 1))
    cv.line((0, 0), (0, -H), d.INK, 1.6, z=3)
    cv.label((0.15, -H * 0.4), wire, SMALL, ha="left")
    cv.ax.add_patch(Ellipse((0, -H), 2 * a, 2 * b, fill=False, edgecolor=c(d.GRAPHITE), lw=0.8, ls="--",
                            zorder=2))
    cv.line((-a, -H), (a, -H), d.GRAPHITE, 1.0, dashed=True)
    ph = math.radians(-40)
    tip = (a * math.cos(ph), -H + b * math.sin(ph))
    cv.line((-tip[0], -2 * H - tip[1]), tip, d.INK, 5.0, z=4)
    cv.ax.plot([0], [-H], "o", color=c(d.INK), ms=6, zorder=6)
    cv.ax.add_patch(Arc((0, -H), 2 * a, 2 * b, theta1=-40, theta2=0, color=c(d.CARDINAL), lw=2.0, zorder=5))
    cv.label((a + 0.15, -H - 0.3), angle, LABEL_PT, d.CARDINAL, ha="left")
    cv.label((0, -H - b - 0.45), torque, SMALL, d.BLUE)
    return cv.save(stem)


def damper(box: d.Box, stem: Path, spring: str = "$k$", damping: str = "$b$", mass: str = "$m$",
           force: str = "") -> tuple[Path, Path]:
    """A block on a frictionless floor tied to a wall by a spring (above) and a damper (below: a piston moving
    in a cylinder of oil). With `force`, the damping force arrow carries that label."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.4, h / 2 - 0.6))
    floor = w - 0.8
    hatch(cv, (0, 0), (0, 1.5), (-1, 0))
    hatch(cv, (0, 0), (floor, 0), (0, -1))
    bw, bh = 1.0, 1.2
    xb = floor * 0.58
    _block(cv, xb, 0, bw, bh, mass)
    ys, yd = 0.9, 0.35
    _spring(cv, (0, ys), (xb, ys), teeth=8, amp=0.1)
    cv.label((xb / 2, ys + 0.35), spring, LABEL_PT)
    cx0, cx1 = xb * 0.25, xb * 0.6
    cv.line((0, yd), (cx0, yd), d.INK, 1.4, z=3)
    cv.line((cx0, yd - 0.15), (cx0, yd + 0.15), d.INK, 1.4, z=3)
    cv.line((cx0, yd + 0.15), (cx1, yd + 0.15), d.INK, 1.4, z=3)
    cv.line((cx0, yd - 0.15), (cx1, yd - 0.15), d.INK, 1.4, z=3)
    px = (cx0 + cx1) / 2 + 0.1
    cv.line((px, yd - 0.11), (px, yd + 0.11), d.INK, 2.4, z=3)
    cv.line((px, yd), (xb, yd), d.INK, 1.4, z=3)
    cv.label(((cx0 + cx1) / 2, yd - 0.4), damping, LABEL_PT)
    if force:
        _arrow(cv, (xb + bw / 2, bh + 0.35), (xb + bw / 2 - 0.9, bh + 0.35), d.CARDINAL)
        cv.label((xb + bw / 2 - 0.45, bh + 0.65), force, SMALL, d.CARDINAL)
    return cv.save(stem)


DRAWERS = {"spring_amp": spring_amp, "spring_vertical": spring_vertical, "peg_shadow": peg_shadow,
           "pendulum_forces": pendulum_forces, "physical_pendulum": physical_pendulum, "torsion": torsion,
           "damper": damper}
