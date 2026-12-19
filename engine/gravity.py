"""Concept diagrams for gravitation (University Physics chapter 13), drawn in code. Each drawer takes the picture
box and an output stem and returns (svg, png). Shapes only: no values are read off these drawings."""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch

THIN = "<|-|>,head_length=7,head_width=2.5"
SMALL = ANGLE_PT * 0.85


def _ball(cv: Canvas, xy, r: float, text: str = "", fill: str = d.MIST) -> None:
    cv.ax.add_patch(Circle(xy, r, facecolor=c(fill), edgecolor=c(d.INK), lw=1.5, zorder=3))
    if text:
        cv.label(xy, text, LABEL_PT)


def _dim(cv: Canvas, a, b, text: str, off=(0.0, -0.28)) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=THIN, mutation_scale=1, color=c(d.GRAPHITE), lw=1.0, zorder=3))
    cv.label(((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]), text, ANGLE_PT, d.GRAPHITE)


def two_masses(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Two masses pull on each other with equal and opposite forces along the line joining their centres."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    p1, p2, r1, r2, y = (-1.55, 0.4), (1.65, 0.4), 0.6, 0.42, 0.4
    _ball(cv, p1, r1, "$m_1$")
    _ball(cv, p2, r2, "$m_2$")
    cv.force((p1[0] + r1, y), (p1[0] + r1 + 0.8, y), d.CARDINAL)
    cv.force((p2[0] - r2, y), (p2[0] - r2 - 0.8, y), d.CARDINAL)
    cv.label((p1[0] + r1 + 0.4, y + 0.35), "$F$", LABEL_PT)
    cv.label((p2[0] - r2 - 0.4, y + 0.35), "$F$", LABEL_PT)
    for p, rr in ((p1, r1), (p2, r2)):
        cv.line((p[0], p[1] - rr), (p[0], -0.85), d.GRAPHITE, 0.8, dashed=True)
    _dim(cv, (p1[0], -0.75), (p2[0], -0.75), "$r$ (centre to centre)", off=(0.0, -0.32))
    cv.label((0.05, -1.75), "equal size, opposite directions", SMALL, d.GRAPHITE)
    return cv.save(stem)


def field_lines(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """The gravitational field of a mass M: at every point an arrow points toward the centre."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2 + 0.2))
    _ball(cv, (0, 0), 0.65, "$M$")
    for k in range(12):
        t = math.radians(15 + 30 * k)
        cv.force((2.05 * math.cos(t), 2.05 * math.sin(t)), (0.95 * math.cos(t), 0.95 * math.sin(t)), d.BLUE)
    cv.label((0, -2.35), "$g$ points to the centre; it is weaker farther out", SMALL, d.GRAPHITE)
    return cv.save(stem)


def earth_altitude(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Earth of radius R_E and an object at height h above the surface: r = R_E + h, and g points to the centre."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    ctr, big = (0.0, -1.0), 1.5
    _ball(cv, ctr, big)
    cv.label((ctr[0] + 0.55, ctr[1] - 0.55), "Earth", SMALL, d.GRAPHITE)
    cv.ax.plot([ctr[0]], [ctr[1]], "o", color=c(d.INK), ms=4, zorder=5)
    t = math.radians(215)
    _dim(cv, ctr, (ctr[0] + big * math.cos(t), ctr[1] + big * math.sin(t)), "$R_E$", off=(0.25, -0.2))
    obj = (0.0, ctr[1] + big + 1.0)
    cv.line(ctr, obj, d.GRAPHITE, 0.8, dashed=True)
    _ball(cv, obj, 0.12, fill=d.INK)
    _dim(cv, (0.45, ctr[1] + big), (0.45, obj[1]), "$h$", off=(0.25, 0.0))
    cv.label((0.9, obj[1] + 0.05), "$r = R_E + h$", ANGLE_PT, d.GRAPHITE, ha="left")
    cv.force((obj[0] - 0.35, obj[1] + 0.05), (obj[0] - 0.35, obj[1] - 0.65), d.CARDINAL)
    cv.label((obj[0] - 0.7, obj[1] - 0.3), "$g$", LABEL_PT)
    return cv.save(stem)


def potential_curve(box: d.Box, stem: Path, energies: bool = False) -> tuple[Path, Path]:
    """U = -GMm/r against r, from the surface R outward (shape only). With `energies`, two total-energy lines:
    E < 0 (turns back where the line meets the curve) and E >= 0 (never turns back)."""
    oy = box.height * 0.66
    cv = Canvas(box.width, box.height, origin=(0.75, oy))
    wx = box.width - 1.3
    arrow = "-|>,head_length=8,head_width=3"
    cv.ax.add_patch(FancyArrowPatch((0, 0), (wx, 0), arrowstyle=arrow, mutation_scale=1, color=c(d.INK), lw=1.25))
    cv.ax.add_patch(FancyArrowPatch((0, -oy + 0.35), (0, box.height - oy - 0.25), arrowstyle=arrow,
                                    mutation_scale=1, color=c(d.INK), lw=1.25))
    cv.label((wx, -0.3), "$r$", LABEL_PT, ha="right")
    cv.label((0.15, box.height - oy - 0.3), "$U$", LABEL_PT, ha="left")
    cv.label((-0.15, 0), "0", ANGLE_PT, d.GRAPHITE, ha="right")
    r0, k = 0.55, 1.65
    rs = np.linspace(r0, wx - 0.2, 200)
    cv.ax.plot(rs, -k / rs, color=c(d.CARDINAL), lw=2.5, zorder=4)
    cv.line((r0, 0), (r0, -k / r0), d.GRAPHITE, 0.8, dashed=True)
    cv.label((r0, 0.25), "$R$", ANGLE_PT, d.GRAPHITE)
    cv.label((1.3, -2.5), "$U = -\\dfrac{GMm}{r}$", ANGLE_PT, d.CARDINAL, ha="left")
    if energies:
        e1 = -1.0
        r_turn = -k / e1
        cv.line((r0, e1), (r_turn, e1), d.BLUE, 1.75, dashed=True, z=5)
        cv.ax.plot([r_turn], [e1], "o", color=c(d.BLUE), ms=5, zorder=6)
        cv.label((r_turn + 0.12, e1 - 0.05), "$E<0$: turns back here", SMALL, d.BLUE, ha="left", va="top")
        cv.line((r0, 0.45), (wx - 0.2, 0.45), d.BLUE, 1.75, dashed=True, z=5)
        cv.label((wx - 0.2, 0.7), "$E \\geq 0$: escapes", SMALL, d.BLUE, ha="right")
    else:
        cv.label((wx - 0.2, 0.3), "$U \\to 0$ far away", SMALL, d.GRAPHITE, ha="right")
    return cv.save(stem)


def circular_orbit(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A satellite m on a circle of radius r about M: gravity F points to the centre, the velocity v is along the
    circle."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2 - 0.1))
    big, r = 0.85, 1.95
    cv.ax.add_patch(Circle((0, 0), r, fill=False, edgecolor=c(d.GRAPHITE), lw=1.0, linestyle=(0, (4, 3)), zorder=2))
    _ball(cv, (0, 0), big, "$M$")
    t = math.radians(40)
    s = (r * math.cos(t), r * math.sin(t))
    cv.line((0, 0), s, d.GRAPHITE, 0.8)
    cv.label((0.55 * s[0] + 0.2, 0.55 * s[1] - 0.2), "$r$", LABEL_PT, d.GRAPHITE)
    cv.force(s, (s[0] - 0.75 * math.cos(t), s[1] - 0.75 * math.sin(t)), d.CARDINAL)
    cv.label((s[0] - 0.5 * math.cos(t) - 0.25, s[1] - 0.5 * math.sin(t) + 0.2), "$F$", LABEL_PT)
    cv.force(s, (s[0] - 1.0 * math.sin(t), s[1] + 1.0 * math.cos(t)), d.BLUE)
    cv.label((s[0] - 1.05 * math.sin(t) - 0.15, s[1] + 1.05 * math.cos(t) + 0.2), "$v$", LABEL_PT, d.BLUE)
    _ball(cv, s, 0.13, fill=d.INK)
    cv.label((s[0] + 0.35, s[1] - 0.05), "$m$", LABEL_PT)
    return cv.save(stem)


def _ellipse_pt(a: float, e: float, theta: float) -> tuple[float, float]:
    """A point on the orbit, measured from the focus (the Sun) at angle theta from the near point."""
    rr = a * (1 - e * e) / (1 + e * math.cos(theta))
    return rr * math.cos(theta), rr * math.sin(theta)


def _wedge_area(a: float, e: float, t0: float, t1: float) -> float:
    ts = np.linspace(t0, t1, 400)
    rr = a * (1 - e * e) / (1 + e * np.cos(ts))
    return float(np.trapezoid(0.5 * rr ** 2, ts))


def ellipse_orbit(box: d.Box, stem: Path, areas: bool = False) -> tuple[Path, Path]:
    """An elliptical orbit with the Sun at one focus. Plain: near and far distances and the semi-major axis a.
    With `areas`: two shaded wedges of equal area (swept in equal times), wide near the Sun, narrow far away."""
    a, e = 2.3, 0.6
    cf = a * e
    b = a * math.sqrt(1 - e * e)
    sun = (cf, 0.15)
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    cv.ax.add_patch(Ellipse((0, sun[1]), 2 * a, 2 * b, fill=False, edgecolor=c(d.CARDINAL), lw=2.5, zorder=3))

    def at(theta: float) -> tuple[float, float]:
        x, y = _ellipse_pt(a, e, theta)
        return sun[0] + x, sun[1] + y

    if areas:
        h1 = math.radians(40)
        target = _wedge_area(a, e, -h1, h1)
        lo, hi = 0.0, math.pi / 2
        for _ in range(60):  # half-angle of the far wedge with the same area
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _wedge_area(a, e, math.pi - mid, math.pi + mid) < target else (lo, mid)
        h2 = (lo + hi) / 2
        assert abs(_wedge_area(a, e, math.pi - h2, math.pi + h2) - target) < 1e-6 * target
        for t0, t1 in ((-h1, h1), (math.pi - h2, math.pi + h2)):
            pts = [sun] + [at(t) for t in np.linspace(t0, t1, 100)]
            cv.ax.add_patch(Polygon(pts, closed=True, facecolor=c(d.MIST), edgecolor=c(d.GRAPHITE), lw=1.0,
                                    zorder=2))
        cv.label((a + 0.1, sun[1] + b * 0.95), "near the Sun:\nfast", SMALL, d.GRAPHITE, ha="right")
        cv.label((-a + 0.05, sun[1] + b * 0.95), "far away:\nslow", SMALL, d.GRAPHITE, ha="left")
        cv.label((0, sun[1] - b - 0.45), "shaded areas are equal: swept in equal times", SMALL, d.GRAPHITE)
    else:
        f2 = (-cf, sun[1])
        cv.ax.plot([f2[0]], [f2[1]], "o", mfc="none", mec=c(d.GRAPHITE), ms=6, zorder=5)
        p = at(math.radians(115))
        cv.line(sun, p, d.GRAPHITE, 0.8)
        _ball(cv, p, 0.12, fill=d.INK)
        cv.label((p[0] + 0.1, p[1] + 0.3), "planet", SMALL, d.GRAPHITE)
        cv.label(((sun[0] + p[0]) / 2 + 0.2, (sun[1] + p[1]) / 2 + 0.1), "$r$", LABEL_PT, d.GRAPHITE)
        y = sun[1] - b - 0.35
        cv.line((-a, sun[1]), (-a, y - 0.1), d.GRAPHITE, 0.8, dashed=True)
        cv.line((a, sun[1]), (a, y - 0.1), d.GRAPHITE, 0.8, dashed=True)
        cv.line((sun[0], sun[1] - 0.7), (sun[0], y - 0.1), d.GRAPHITE, 0.8, dashed=True)
        _dim(cv, (-a, y), (sun[0], y), "far distance $r_a$")
        _dim(cv, (sun[0], y), (a, y), "$r_p$")
        cv.line((-a, sun[1]), (a, sun[1]), d.STEEL, 0.75, dashed=True)
        _dim(cv, (-a, sun[1]), (0, sun[1]), "$a$", off=(0.0, 0.25))
        cv.ax.plot([0], [sun[1]], "o", color=c(d.GRAPHITE), ms=3, zorder=5)
    _ball(cv, sun, 0.22, fill=d.CARDINAL)
    cv.label((sun[0], sun[1] - 0.45), "Sun", SMALL, d.INK)
    return cv.save(stem)


def hohmann(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A transfer from Earth's orbit to Mars's orbit: half of an ellipse that touches both circles."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2 + 0.1))
    r1, r2 = 1.3, 1.3 * 1.52
    for rr in (r1, r2):
        cv.ax.add_patch(Circle((0, 0), rr, fill=False, edgecolor=c(d.GRAPHITE), lw=1.0, zorder=2))
    a, e = (r1 + r2) / 2, (r2 - r1) / (r2 + r1)
    ts = np.linspace(0, math.pi, 200)
    rr = a * (1 - e * e) / (1 + e * np.cos(ts))
    cv.ax.plot(rr * np.cos(ts), rr * np.sin(ts), color=c(d.CARDINAL), lw=2.5, zorder=4)
    _ball(cv, (0, 0), 0.2, fill=d.CARDINAL)
    cv.label((0, -0.42), "Sun", SMALL)
    _ball(cv, (r1, 0), 0.12, fill=d.BLUE)
    cv.label(((r1 + r2) / 2, -0.32), "Earth", SMALL, d.BLUE)
    _ball(cv, (-r2, 0), 0.12, fill=d.BLUE)
    cv.label((-r2 - 0.12, -0.32), "Mars", SMALL, d.BLUE, ha="right")
    cv.label((0.0, r2 + 0.3), "transfer orbit: half an ellipse", SMALL, d.CARDINAL)
    cv.label((0.0, -r1 + 0.3), "Earth's orbit", SMALL, d.GRAPHITE)
    cv.label((0.0, -r2 - 0.3), "Mars's orbit", SMALL, d.GRAPHITE)
    return cv.save(stem)


def tides(box: d.Box, stem: Path, mode: str = "moon") -> tuple[Path, Path]:
    """Ocean bulges (not to scale). moon: two bulges, toward and away from the Moon, with the stretching forces.
    spring: Sun and Moon in line, the biggest bulges. neap: Sun at right angles, smaller bulges."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    ctr = (0.0, -0.2)
    stretch = {"moon": (1.45, 1.05), "spring": (1.6, 1.0), "neap": (1.28, 1.08)}[mode]
    cv.ax.add_patch(Ellipse(ctr, 2 * stretch[0], 2 * stretch[1], facecolor="none", edgecolor=c(d.BLUE), lw=2.0,
                            zorder=2))
    _ball(cv, ctr, 1.0)
    cv.label(ctr, "Earth", SMALL, d.GRAPHITE)
    moon = (2.35, ctr[1])
    _ball(cv, moon, 0.25)
    cv.label((moon[0], moon[1] - 0.5), "Moon", SMALL)
    if mode == "moon":
        for sx in (1, -1):
            cv.force((ctr[0] + sx * 1.0, ctr[1]), (ctr[0] + sx * 1.75, ctr[1]), d.CARDINAL)
        for sy in (1, -1):
            cv.force((ctr[0], ctr[1] + sy * 1.65), (ctr[0], ctr[1] + sy * 1.15), d.CARDINAL)
        cv.label((ctr[0] - 1.35, ctr[1] + 0.95), "water", SMALL, d.BLUE)
        caption = "two bulges: toward and away from the Moon"
    elif mode == "spring":
        sun = (-2.45, ctr[1])
        _ball(cv, sun, 0.35, fill=d.CARDINAL)
        cv.label((sun[0], sun[1] - 0.6), "Sun", SMALL)
        caption = "spring tides: Sun, Earth and Moon in line"
    else:
        sun = (ctr[0], ctr[1] + 1.95)
        _ball(cv, sun, 0.35, fill=d.CARDINAL)
        cv.label((sun[0] + 0.55, sun[1]), "Sun", SMALL, ha="left")
        caption = "neap tides: Sun and Moon at right angles"
    cv.label((0.0, -box.height / 2 + 0.25), caption + " (not to scale)", SMALL, d.GRAPHITE)
    return cv.save(stem)


def equivalence(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A closed room in a rocket accelerating at g in space, and the same room at rest on Earth: a dropped ball
    behaves the same in both."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    w, h, y0 = 2.1, 2.5, -1.0
    for x0, title in ((-2.5, "rocket in space"), (0.4, "room on Earth")):
        cv.ax.add_patch(Rectangle((x0, y0), w, h, fill=False, edgecolor=c(d.INK), lw=1.5, zorder=3))
        cv.label((x0 + w / 2, y0 + h + 0.3), title, SMALL)
        ball = (x0 + w / 2, y0 + h - 0.6)
        _ball(cv, ball, 0.14, fill=d.INK)
        cv.force((ball[0], ball[1] - 0.2), (ball[0], ball[1] - 1.05), d.BLUE)
        cv.label((ball[0] + 0.15, ball[1] - 0.65), "falls at $g$", SMALL, d.BLUE, ha="left")
    cv.force((-2.5 + w / 2, y0 - 1.25), (-2.5 + w / 2, y0 - 0.15), d.CARDINAL)
    cv.label((-2.5 + w / 2 + 0.2, y0 - 0.75), "$a = g$", LABEL_PT, ha="left")
    hatch(cv, (0.2, y0), (0.4 + w + 0.2, y0), (0, -1))
    cv.label((0.4 + w / 2, y0 - 0.55), "ground", SMALL, d.GRAPHITE)
    return cv.save(stem)


DRAWERS = {"two_masses": two_masses, "field_lines": field_lines, "earth_altitude": earth_altitude,
           "potential_curve": potential_curve, "circular_orbit": circular_orbit, "ellipse_orbit": ellipse_orbit,
           "hohmann": hohmann, "tides": tides, "equivalence": equivalence}
