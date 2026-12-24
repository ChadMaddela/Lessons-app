"""Fixed-axis rotation diagrams (University Physics chapter 10), drawn in code. Each drawer takes the picture box and
an output stem and returns (svg, png). Shapes are schematic unless a deck module passes positions to scale; the deck
module writes every label. No answer is drawn unless the deck module passes it."""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Arc, Circle, FancyArrowPatch, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch

SMALL = ANGLE_PT * 0.85
HEAD = "-|>,head_length=9,head_width=3.5"
THIN = "-|>,head_length=7,head_width=2.5"
COLORS = {"blue": d.BLUE, "red": d.CARDINAL, "grey": d.GRAPHITE, "ink": d.INK}


def _u(deg: float) -> tuple[float, float]:
    return math.cos(math.radians(deg)), math.sin(math.radians(deg))


def _arrow(cv: Canvas, a, b, colour: str, lw: float = 2.5, style: str = HEAD, rad: float = 0.0) -> None:
    kw = {"connectionstyle": f"arc3,rad={rad}"} if rad else {}
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=1, color=c(colour), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=5, **kw))


def _turn(cv: Canvas, r: float, a1: float, a2: float, sign: int, colour: str, label: str, lw: float = 2.2) -> None:
    """A curved arrow on a circle of radius r from angle a1 to a2 (counterclockwise if sign > 0), label beside it."""
    tail, head = (a1, a2) if sign > 0 else (a2, a1)
    _arrow(cv, (r * _u(tail)[0], r * _u(tail)[1]), (r * _u(head)[0], r * _u(head)[1]), colour, lw, THIN,
           0.25 if sign > 0 else -0.25)
    mid = (a1 + a2) / 2
    cv.label(((r + 0.38) * _u(mid)[0], (r + 0.38) * _u(mid)[1]), label, LABEL_PT, colour)


def spinner(box: d.Box, stem: Path, points: list | None = None, omega: list | None = None, alpha: list | None = None,
            force: list | None = None, disk: bool = True, radius: str = "$R$", radius_deg: float = -35.0
            ) -> tuple[Path, Path]:
    """A disk (or, with disk=False, just the circular path) seen along its axis, the axis O at the centre.
    points = [[r_frac, deg, label], ...] dots at a fraction of the radius; omega = [label, +1 ccw / -1 cw]: curved
    arrow outside the rim; alpha = [label, +1/-1]: curved arrow inside; force = [deg, label]: a push at the rim at
    angle deg, along the tangent, counterclockwise; radius = label of a radius drawn at radius_deg ('' for none)."""
    w, h = box.width, box.height
    R = min(w, h) / 2 - 0.9
    cv = Canvas(w, h, origin=(w / 2, h / 2))
    if disk:
        cv.ax.add_patch(Circle((0, 0), R, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.8, zorder=2))
    else:
        cv.ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=c(d.GRAPHITE), lw=1.2, ls="--", zorder=2))
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=5, zorder=6)
    cv.label((-0.2, -0.25), "$O$", SMALL, d.INK, ha="right")
    if radius:
        e = (R * _u(radius_deg)[0], R * _u(radius_deg)[1])
        cv.line((0, 0), e, d.INK, 1.1, z=3)
        n = _u(radius_deg + 90)
        cv.label((e[0] / 2 + 0.22 * n[0], e[1] / 2 + 0.22 * n[1]), radius, LABEL_PT)
    for frac, deg, label in points or []:
        p = (frac * R * _u(deg)[0], frac * R * _u(deg)[1])
        cv.ax.add_patch(Circle(p, 0.13, facecolor=c(d.CARDINAL), edgecolor=c(d.INK), lw=1.0, zorder=6))
        if label:
            cv.label((p[0] + 0.3 * _u(deg)[0], p[1] + 0.3 * _u(deg)[1] + 0.05), label, SMALL, d.INK)
    if omega:
        _turn(cv, R + 0.3, 100, 160, omega[1], d.BLUE, omega[0])
    if alpha:
        _turn(cv, R * 0.55, 200, 250, alpha[1], d.CARDINAL, alpha[0])
    if force:
        deg, label = force
        p = (R * _u(deg)[0], R * _u(deg)[1])
        t = _u(deg + 90)
        q = (p[0] + 1.3 * t[0], p[1] + 1.3 * t[1])
        _arrow(cv, p, q, d.INK)
        cv.label((q[0] + 0.3 * _u(deg)[0], q[1] + 0.3 * _u(deg)[1]), label, LABEL_PT)
    return cv.save(stem)


def arc_angle(box: d.Box, stem: Path, theta: float = 55.0) -> tuple[Path, Path]:
    """Angular position: a circle of radius r, the radius swept from the x-axis through theta, the arc s in red."""
    w, h = box.width, box.height
    R = min(w, h) / 2 - 0.8
    cv = Canvas(w, h, origin=(w / 2, h / 2))
    for a, b in (((-R - 0.4, 0), (R + 0.5, 0)), ((0, -R - 0.4), (0, R + 0.5))):
        _arrow(cv, a, b, d.GRAPHITE, 1.0, THIN)
    cv.label((R + 0.5, -0.25), "$x$", SMALL, d.GRAPHITE)
    cv.label((0.25, R + 0.45), "$y$", SMALL, d.GRAPHITE)
    cv.ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=c(d.GRAPHITE), lw=1.2, zorder=2))
    cv.ax.add_patch(Arc((0, 0), 2 * R, 2 * R, theta1=0, theta2=theta, color=c(d.CARDINAL), lw=4, zorder=4))
    p = (R * _u(theta)[0], R * _u(theta)[1])
    cv.line((0, 0), p, d.INK, 1.6, z=3)
    cv.ax.plot([p[0]], [p[1]], "o", color=c(d.INK), ms=7, zorder=6)
    cv.label((p[0] * 0.5 - 0.25, p[1] * 0.5 + 0.2), "$r$", LABEL_PT)
    cv.angle((0, 0), 0, theta, "$\\theta$")
    m = _u(theta / 2)
    cv.label(((R + 0.35) * m[0], (R + 0.35) * m[1]), "$s$", LABEL_PT, d.CARDINAL)
    return cv.save(stem)


def rod_axis(box: d.Box, stem: Path, length: float = 1.0, axis: float = 0.0, masses: list | None = None,
             ticks: list | None = None, ball: list | None = None, dm: list | None = None,
             axis_label: str = "axis") -> tuple[Path, Path]:
    """A thin rod from 0 to `length` (data units, drawn to scale), side view, with a vertical axis (dashed) at x =
    axis. masses = [[x, label], ...] small washers on the rod; ball = [radius, label]: a sphere joined at the right
    end; dm = [x, label]: a short red piece of the rod; ticks = [[x, text], ...] below the rod."""
    span = length + (2 * ball[0] if ball else 0.0)
    k = (box.width - 1.6) / span
    cv = Canvas(box.width, box.height, origin=(0.8, box.height / 2))
    cv.ax.add_patch(Rectangle((0, -0.06), length * k, 0.12, facecolor=c(d.GRAPHITE), edgecolor=c(d.INK), lw=1.0,
                              zorder=3))
    if ball:
        cv.ax.add_patch(Circle(((length + ball[0]) * k, 0), ball[0] * k, facecolor=c(d.MIST), edgecolor=c(d.INK),
                               lw=1.5, zorder=3))
        cv.label(((length + ball[0]) * k, 0), ball[1], SMALL, d.INK)
    for x, label in masses or []:
        cv.ax.add_patch(Rectangle((x * k - 0.06, -0.3), 0.12, 0.6, facecolor=c(d.CARDINAL), edgecolor=c(d.INK),
                                  lw=1.0, zorder=4))
        if label:
            cv.label((x * k, 0.55), label, SMALL, d.INK)
    if dm:
        cv.line((dm[0] * k - 0.12, 0), (dm[0] * k + 0.12, 0), d.CARDINAL, 7.0, z=5)
        cv.label((dm[0] * k, 0.4), dm[1], LABEL_PT, d.CARDINAL)
    top = box.height / 2 - 0.3
    cv.line((axis * k, -top), (axis * k, top - 0.25), d.BLUE, 1.4, dashed=True, z=2)
    cv.label((axis * k, top), axis_label, SMALL, d.BLUE)
    for x, text in ticks or []:
        cv.line((x * k, -0.35), (x * k, -0.5), d.GRAPHITE, 1.0)
        cv.ax.text(x * k, -0.75, text, fontsize=SMALL, color=c(d.GRAPHITE), ha="center", va="center", zorder=7,
                   bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0})
    return cv.save(stem)


def forces_xy(box: d.Box, stem: Path, forces: list | None = None, circle: float | None = None,
              xticks: list | None = None, yticks: list | None = None, arrow_in: float = 1.1,
              rays: str = "") -> tuple[Path, Path]:
    """Forces acting at points of a plane, positions to scale (data units), axis O at the origin. forces =
    [[x, y, deg, label, side], ...]: an arrow of fixed length from (x, y) at deg from +x; the label sits beside the
    arrow head (side +1 left of the arrow, -1 right);
    an optional sixth item [from_deg, text] draws a dashed reference line and the angle from it to the force. circle = radius of a disk centred on O (optional). rays =
    a label such as "$\\vec{r}$": a grey position vector from O to each point, labelled at its middle."""
    forces = forces or []
    xs = [f[0] for f in forces] + [0.0] + ([circle, -circle] if circle else [])
    ys = [f[1] for f in forces] + [0.0] + ([circle, -circle] if circle else [])
    m = arrow_in + 0.45
    k = min((box.width - 2 * m) / ((max(xs) - min(xs)) or 1.0), (box.height - 2 * m) / ((max(ys) - min(ys)) or 1.0))
    ox = box.width / 2 - (max(xs) + min(xs)) / 2 * k
    oy = box.height / 2 - (max(ys) + min(ys)) / 2 * k
    cv = Canvas(box.width, box.height, origin=(ox, oy))
    if circle:
        cv.ax.add_patch(Circle((0, 0), circle * k, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.8, zorder=2))
    else:
        x0, x1 = min(xs) * k - 0.5, max(xs) * k + 0.5
        y0, y1 = min(ys) * k - 0.5, max(ys) * k + 0.5
        _arrow(cv, (x0, 0), (x1, 0), d.GRAPHITE, 1.0, THIN)
        _arrow(cv, (0, y0), (0, y1), d.GRAPHITE, 1.0, THIN)
        cv.label((x1, -0.25), "$x$", SMALL, d.GRAPHITE, ha="right")
        cv.label((0.2, y1), "$y$", SMALL, d.GRAPHITE, ha="left")
    for v, text in xticks or []:
        cv.line((v * k, 0.07), (v * k, -0.07), d.GRAPHITE, 1.0)
        cv.label((v * k, -0.28), text, SMALL, d.GRAPHITE)
    for v, text in yticks or []:
        cv.line((0.07, v * k), (-0.07, v * k), d.GRAPHITE, 1.0)
        cv.label((0.15, v * k), text, SMALL, d.GRAPHITE, ha="left")
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=5, zorder=6)
    cv.label((-0.15, -0.25), "$O$", SMALL, d.INK, ha="right")
    for x, y, deg, label, *rest in forces:
        side = rest[0] if rest else 1
        arc = rest[1] if len(rest) > 1 else None
        a = (x * k, y * k)
        if rays:
            _arrow(cv, (0, 0), a, d.GRAPHITE, 1.4, THIN)
            n = _u(math.degrees(math.atan2(a[1], a[0])) + 90)
            cv.label((a[0] / 2 + 0.25 * n[0], a[1] / 2 + 0.25 * n[1]), rays, SMALL, d.GRAPHITE)
        u = _u(deg)
        b = (a[0] + arrow_in * u[0], a[1] + arrow_in * u[1])
        cv.ax.plot([a[0]], [a[1]], "o", color=c(d.INK), ms=4, zorder=6)
        _arrow(cv, a, b, d.CARDINAL)
        if arc:
            ref = _u(arc[0])
            cv.line(a, (a[0] + 0.75 * ref[0], a[1] + 0.75 * ref[1]), d.GRAPHITE, 0.9, dashed=True)
            cv.angle(a, arc[0], deg, arc[1])
        n = _u(deg + 90 * side)
        cv.label((b[0] + 0.15 * u[0] + 0.3 * n[0], b[1] + 0.15 * u[1] + 0.3 * n[1]), label, SMALL, d.CARDINAL)
    return cv.save(stem)


def pulley_pull(box: d.Box, stem: Path, force: str = "$\\vec{F}$", radius: str = "$R$") -> tuple[Path, Path]:
    """A pulley on a fixed axle with a string wound on it, pulled straight down at the right side; the pulley turns
    clockwise."""
    w, h = box.width, box.height
    R = max(0.4, min(min(w, h) * 0.28, (h - 2.4) / 3))  # room for the support above and the pull below
    cv = Canvas(w, h, origin=(w / 2 - 0.3, h - R - 0.7))
    hatch(cv, (-0.6, R + 0.45), (0.6, R + 0.45), (0, 1))
    cv.line((0, R + 0.45), (0, 0), d.INK, 1.5, z=1)
    cv.ax.add_patch(Circle((0, 0), R, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.8, zorder=2))
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=5, zorder=6)
    cv.line((0, 0), (-R * 0.8, -R * 0.6), d.INK, 1.1, z=3)
    cv.label((-R * 0.4 - 0.15, -R * 0.3 + 0.2), radius, LABEL_PT)
    cv.line((R, 0), (R, -R - 0.4), d.INK, 1.6, z=3)
    _arrow(cv, (R, -R - 0.4), (R, -R - 1.4), d.INK)
    cv.label((R + 0.35, -R - 1.0), force, LABEL_PT, ha="left")
    _turn(cv, R + 0.3, 20, 70, -1, d.BLUE, "$\\omega$")
    return cv.save(stem)


def swing_rod(box: d.Box, stem: Path, theta: float = 30.0, angle_text: str = "", length: str = "$L$",
              drop: str = "$h$") -> tuple[Path, Path]:
    """A thin rod hung from a pivot at its top end, released at theta from the vertical. The lowest position is drawn
    faint and dashed; the centre of mass (red dot, CM) is at L/2 and drops `drop` = (L/2)(1 - cos theta) between the
    two positions (marked at the right)."""
    w, h = box.width, box.height
    L = h - 1.0
    cv = Canvas(w, h, origin=(w / 2 + 0.2, h - 0.45))
    hatch(cv, (-0.9, 0), (0.9, 0), (0, 1))
    th = math.radians(theta)
    end = (-L * math.sin(th), -L * math.cos(th))
    cv.line((0, 0), (0, -L), d.GRAPHITE, 2.5, dashed=True, z=2)
    cv.line((0, 0), end, d.INK, 5.0, z=3)
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=6, zorder=6)
    cm_up, cm_low = (end[0] / 2, end[1] / 2), (0, -L / 2)
    cv.ax.add_patch(Circle(cm_up, 0.09, facecolor=c(d.CARDINAL), edgecolor=c(d.CARDINAL), zorder=6))
    cv.ax.add_patch(Circle(cm_low, 0.09, facecolor="white", edgecolor=c(d.CARDINAL), lw=1.2, zorder=6))
    cv.label((cm_up[0] - 0.3, cm_up[1] + 0.05), "CM", SMALL, d.CARDINAL, ha="right")
    cv.angle((0, 0), -90 - theta, -90, "")
    mid = _u(-90 - theta / 2)
    cv.label((1.15 * mid[0], 1.15 * mid[1]), angle_text or f"${theta:g}^\\circ$", SMALL, d.GRAPHITE)
    q = (end[0] * 0.78, end[1] * 0.78)
    n = _u(-theta + 180)
    cv.label((q[0] + 0.3 * n[0], q[1] + 0.3 * n[1]), length, LABEL_PT, ha="right")
    if drop:
        x = 0.55
        for y in (cm_up[1], cm_low[1]):
            cv.line((0.12, y), (x + 0.12, y), d.GRAPHITE, 0.8, dashed=True)
        _arrow(cv, (x, cm_up[1]), (x, cm_low[1]), d.GRAPHITE, 1.0, THIN)
        cv.label((x + 0.15, (cm_up[1] + cm_low[1]) / 2), drop, SMALL, d.GRAPHITE, ha="left")
    return cv.save(stem)


DRAWERS = {"spinner": spinner, "arc_angle": arc_angle, "rod_axis": rod_axis, "forces_xy": forces_xy,
           "pulley_pull": pulley_pull, "swing_rod": swing_rod}
