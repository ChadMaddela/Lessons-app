"""Wave and sound diagrams (University Physics chapters 16 and 17), drawn in code. Each drawer takes the picture
box and an output stem and returns (svg, png). Shapes are schematic; the deck module writes every label and
passes any number that is drawn to scale. Plain wave graphs use kinematics.graph."""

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
BOTH = "<|-|>,head_length=7,head_width=2.5"


def _arrow(cv: Canvas, a, b, colour: str, lw: float = 2.2, style: str = HEAD) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=1, color=c(colour), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=5))


def _curve(cv: Canvas, xs, ys, colour: str, lw: float = 2.0, dashed: bool = False, z: int = 4) -> None:
    cv.ax.plot(xs, ys, color=c(colour), lw=lw, zorder=z, linestyle=(0, (4, 3)) if dashed else "-")


def wave_types(box: d.Box, stem: Path, trans: str = "transverse", long: str = "longitudinal",
               wave: str = "wave", medium: str = "medium") -> tuple[Path, Path]:
    """Top: a transverse wave on a rope, the rope moving up and down while the wave moves right. Bottom: a
    longitudinal wave, the medium squeezed and stretched along the direction the wave moves."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.3, 0))
    L = w - 1.2
    lam = L / 2.5
    yt = h * 0.72
    xs = [L * i / 200 for i in range(201)]
    _curve(cv, xs, [yt + 0.45 * math.sin(2 * math.pi * x / lam) for x in xs], d.CARDINAL)
    cv.label((0, yt + 1.1), trans, LABEL_PT, ha="left")
    for x in (lam * 0.25, lam * 1.0, lam * 1.75):
        y = yt + 0.45 * math.sin(2 * math.pi * x / lam)
        cv.ax.plot([x], [y], "o", color=c(d.INK), ms=5, zorder=6)
    xm = lam * 1.0
    _arrow(cv, (xm + 0.15, yt - 0.35), (xm + 0.15, yt + 0.35), d.BLUE, 1.4, BOTH)
    cv.label((xm + 0.3, yt - 0.5), medium, SMALL, d.BLUE, ha="left")
    _arrow(cv, (L * 0.62, yt + 0.85), (L * 0.95, yt + 0.85), d.GRAPHITE, 1.6, THIN)
    cv.label((L * 0.6, yt + 0.85), wave, SMALL, d.GRAPHITE, ha="right")
    yl = h * 0.25
    cv.label((0, yl + 1.05), long, LABEL_PT, ha="left")
    n = 46
    for i in range(n + 1):
        u = L * i / n
        x = u + 0.12 * math.sin(2 * math.pi * u / lam)
        cv.line((x, yl - 0.4), (x, yl + 0.4), d.INK, 1.2, z=3)
    _arrow(cv, (L * 0.36, yl - 0.65), (L * 0.52, yl - 0.65), d.BLUE, 1.4, BOTH)
    cv.label((L * 0.54, yl - 0.65), medium, SMALL, d.BLUE, ha="left")
    _arrow(cv, (L * 0.62, yl + 0.65), (L * 0.95, yl + 0.65), d.GRAPHITE, 1.6, THIN)
    cv.label((L * 0.6, yl + 0.65), wave, SMALL, d.GRAPHITE, ha="right")
    return cv.save(stem)


def string_pulley(box: d.Box, stem: Path, mode: int = 0, mass: str = "$m$", length: str = "$L$",
                  source: str = "vibrator") -> tuple[Path, Path]:
    """A string tied to a vibrator on the left, run over a pulley at the edge of a table and holding a hanging
    mass. With mode n > 0, the standing wave's envelope (n loops) is drawn on the string."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.3, 0.3))
    L = w - 1.6
    ys = h - 1.4
    cv.ax.add_patch(Rectangle((-0.1, ys - 0.35), 0.6, 0.7, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.4,
                              zorder=3))
    cv.label((0.2, ys - 0.6), source, SMALL, d.GRAPHITE)
    x0, x1 = 0.5, 0.5 + L
    r = 0.22
    if mode:
        xs = [x0 + (x1 - x0) * i / 200 for i in range(201)]
        env = [0.35 * math.sin(mode * math.pi * (x - x0) / (x1 - x0)) for x in xs]
        _curve(cv, xs, [ys + e for e in env], d.CARDINAL)
        _curve(cv, xs, [ys - e for e in env], d.BLUE, dashed=True)
    else:
        cv.line((x0, ys), (x1, ys), d.INK, 1.4, z=3)
    cv.ax.add_patch(Circle((x1, ys - r), r, facecolor="white", edgecolor=c(d.INK), lw=1.4, zorder=4))
    cv.line((x1, ys - r), (x1, -0.2), d.GRAPHITE, 3.0, z=2)
    hatch(cv, (x1 - 0.45, -0.2), (x1 + 0.05, -0.2), (0, -1))
    cv.line((x1 + r, ys - r), (x1 + r, 0.7), d.INK, 1.4, z=3)
    cv.ax.add_patch(Rectangle((x1 + r - 0.3, 0.1), 0.6, 0.6, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.4,
                              zorder=3))
    cv.label((x1 + r, 0.4), mass, LABEL_PT)
    _arrow(cv, (x0, ys + 0.6), (x1, ys + 0.6), d.GRAPHITE, 1.1, BOTH)
    cv.label(((x0 + x1) / 2, ys + 0.85), length, LABEL_PT, d.GRAPHITE)
    return cv.save(stem)


def string_element(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A short piece of a stretched string, curved by a passing wave: the tension pulls along the string at
    each end, at slightly different angles, so the vertical parts do not cancel."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.6, h / 2 - 0.6))
    x1, x2 = 0.9, w - 2.1
    L = x2 - x1

    def y(x):
        return 1.1 * math.sin(math.pi * (x - x1 + 0.35 * L) / (1.7 * L))

    def dy(x):
        return 1.1 * math.pi / (1.7 * L) * math.cos(math.pi * (x - x1 + 0.35 * L) / (1.7 * L))

    xs = [x1 - 0.5 + (L + 1.0) * i / 200 for i in range(201)]
    _curve(cv, xs, [y(x) for x in xs], d.GRAPHITE, 1.0, dashed=True, z=2)
    xe = [x1 + L * i / 100 for i in range(101)]
    _curve(cv, xe, [y(x) for x in xe], d.INK, 2.6)
    for x, sgn, name in ((x1, -1, "$\\vec{F}_T$"), (x2, 1, "$\\vec{F}_T$")):
        s = dy(x)
        n = math.hypot(1, s)
        tip = (x + sgn * 1.0 / n, y(x) + sgn * s / n)
        cv.force((x, y(x)), tip, d.CARDINAL)
        cv.label((tip[0] + sgn * 0.15, tip[1] + 0.2), name, SMALL, d.CARDINAL, ha="left" if sgn > 0 else "right")
        cv.line((x, y(x) - 0.05), (x, -0.9), d.GRAPHITE, 0.8, dashed=True)
    cv.label((x1, -1.1), "$x_1$", SMALL, d.GRAPHITE)
    cv.label((x2, -1.1), "$x_2$", SMALL, d.GRAPHITE)
    cv.label(((x1 + x2) / 2, -0.75), "$\\Delta m = \\mu\\,\\Delta x$", SMALL, d.GRAPHITE)
    return cv.save(stem)


def pulse_reflect(box: d.Box, stem: Path, fixed: bool = True, before: str = "before", after: str = "after"
                  ) -> tuple[Path, Path]:
    """A pulse on a string running into the end at the right (top), and its reflection running back (bottom):
    upside down at a fixed end, the same way up at a free end (a ring sliding on a rod)."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.3, 0))
    L = w - 1.0

    def row(y0, centre, up, arrow_dir, text):
        xs = [L * i / 200 for i in range(201)]
        ys = [y0 + up * 0.6 * math.exp(-((x - centre) / 0.35) ** 2) for x in xs]
        _curve(cv, xs, ys, d.CARDINAL)
        cv.label((0, y0 + 0.95), text, LABEL_PT, ha="left")
        a = centre - 0.4 * arrow_dir
        _arrow(cv, (a, y0 + 0.95), (a + 0.8 * arrow_dir, y0 + 0.95), d.GRAPHITE, 1.6, THIN)
        if fixed:
            hatch(cv, (L, y0 - 0.7), (L, y0 + 0.7), (1, 0))
        else:
            cv.line((L + 0.08, y0 - 0.8), (L + 0.08, y0 + 0.8), d.GRAPHITE, 2.0)
            cv.ax.add_patch(Circle((L + 0.08, y0), 0.08, fill=False, edgecolor=c(d.INK), lw=1.4, zorder=6))

    row(h * 0.7, L * 0.45, 1, 1, before)
    row(h * 0.22, L * 0.55, -1 if fixed else 1, -1, after)
    return cv.save(stem)


def modes(box: d.Box, stem: Path, kind: str = "string", labels: list | None = None) -> tuple[Path, Path]:
    """The first three normal modes, one row each, with the label above each row. kind "string": nodes at both
    ends (n = 1, 2, 3); "open": a tube open at both ends, displacement antinodes at both ends (n = 1, 2, 3);
    "closed": a tube closed at the left and open at the right (n = 1, 3, 5)."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.3, 0))
    L = w - 0.8
    rows = 3
    ns = (1, 3, 5) if kind == "closed" else (1, 2, 3)
    labels = labels or ["" for _ in ns]
    dh = h / rows
    for j, (n, text) in enumerate(zip(ns, labels)):
        y0 = h - dh * (j + 0.62)
        xs = [L * i / 200 for i in range(201)]
        if kind == "string":
            env = [math.sin(n * math.pi * x / L) for x in xs]
        elif kind == "open":
            env = [math.cos(n * math.pi * x / L) for x in xs]
        else:
            env = [math.sin(n * math.pi * x / (2 * L)) for x in xs]
        a = 0.3
        _curve(cv, xs, [y0 + a * e for e in env], d.CARDINAL)
        _curve(cv, xs, [y0 - a * e for e in env], d.BLUE, dashed=True)
        if kind == "string":
            for x in (0, L):
                cv.ax.plot([x], [y0], "o", color=c(d.INK), ms=5, zorder=6)
        else:
            cv.line((0, y0 + 0.45), (L, y0 + 0.45), d.GRAPHITE, 1.4)
            cv.line((0, y0 - 0.45), (L, y0 - 0.45), d.GRAPHITE, 1.4)
            if kind == "closed":
                cv.line((0, y0 - 0.45), (0, y0 + 0.45), d.INK, 4.0)
        cv.label((0, y0 + 0.72), text, SMALL, d.INK, ha="left")
    return cv.save(stem)


def sound_tube(box: d.Box, stem: Path, top: str = "air molecules", bottom: str = "$\\Delta P$",
               marks: list | None = None) -> tuple[Path, Path]:
    """A loudspeaker sending a sound wave down a tube: layers of air bunched (compressions) and spread
    (rarefactions); below, the pressure change against position, high at each compression."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.6, 0))
    L = w - 1.1
    lam = L / 2.5
    yt = h * 0.68
    cv.ax.add_patch(Polygon([(-0.5, yt - 0.3), (-0.2, yt - 0.3), (0, yt - 0.6), (0, yt + 0.6), (-0.2, yt + 0.3),
                             (-0.5, yt + 0.3)], closed=True, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.2,
                            zorder=3))
    n = 56
    for i in range(n + 1):
        u = 0.1 + (L - 0.1) * i / n
        x = u - 0.1 * math.sin(2 * math.pi * u / lam)
        cv.line((x, yt - 0.55), (x, yt + 0.55), d.INK, 1.1, z=3)
    cv.label((0, yt + 0.95), top, SMALL, d.GRAPHITE, ha="left")
    yb = h * 0.3
    xs = [0.1 + (L - 0.1) * i / 200 for i in range(201)]
    _curve(cv, xs, [yb + 0.5 * math.cos(2 * math.pi * x / lam) for x in xs], d.CARDINAL)
    cv.line((0.1, yb), (L, yb), d.GRAPHITE, 0.8)
    cv.label((-0.1, yb + 0.5), bottom, SMALL, d.CARDINAL, ha="right")
    for k, text, dy in zip((0, 0.5), marks or ["compression", "rarefaction"], (0.75, 1.05)):
        x = lam * (1 + k)
        cv.line((x, yb - dy + 0.2), (x, yt - 0.6), d.GRAPHITE, 0.8, dashed=True)
        cv.label((x, yb - dy), text, SMALL, d.GRAPHITE)
    return cv.save(stem)


def two_speakers(box: d.Box, stem: Path, out: float = 6.0, y1: float = 2.0, y2: float = 3.0,
                 r1: str = "$r_1$", r2: str = "$r_2$", dims: list | None = None) -> tuple[Path, Path]:
    """Two loudspeakers on a vertical line, a listener `out` to the right, `y1` below speaker 1 and `y2` above
    speaker 2 (drawn to scale). The paths r1 and r2 are drawn; dims = [out label, y1 label, y2 label]."""
    w, h = box.width, box.height
    k = min((w - 2.6) / out, (h - 1.0) / (y1 + y2))
    cv = Canvas(w, h, origin=(0.8, 0.5))
    s1, s2 = (0, (y1 + y2) * k), (0, 0)
    p = (out * k, y2 * k)
    for s, name in ((s1, "$S_1$"), (s2, "$S_2$")):
        cv.ax.add_patch(Rectangle((s[0] - 0.3, s[1] - 0.18), 0.3, 0.36, facecolor=c(d.MIST), edgecolor=c(d.INK),
                                  lw=1.2, zorder=4))
        cv.label((s[0] - 0.4, s[1]), name, SMALL, ha="right")
    cv.ax.plot([p[0]], [p[1]], "o", color=c(d.CARDINAL), ms=8, zorder=6)
    cv.line(s1, p, d.BLUE, 1.6, z=3)
    cv.line(s2, p, d.BLUE, 1.6, z=3)
    cv.label(((s1[0] + p[0]) / 2, (s1[1] + p[1]) / 2 + 0.25), r1, SMALL, d.BLUE)
    cv.label(((s2[0] + p[0]) / 2, (s2[1] + p[1]) / 2 - 0.25), r2, SMALL, d.BLUE)
    cv.line((0, p[1]), p, d.GRAPHITE, 0.8, dashed=True)
    dims = dims or ["", "", ""]
    cv.label((p[0] / 2, p[1] - 0.2), dims[0], SMALL, d.GRAPHITE)
    _arrow(cv, (p[0] + 0.35, p[1]), (p[0] + 0.35, s1[1]), d.GRAPHITE, 1.0, BOTH)
    cv.label((p[0] + 0.45, (p[1] + s1[1]) / 2), dims[1], SMALL, d.GRAPHITE, ha="left")
    _arrow(cv, (p[0] + 0.35, 0), (p[0] + 0.35, p[1]), d.GRAPHITE, 1.0, BOTH)
    cv.label((p[0] + 0.45, p[1] / 2), dims[2], SMALL, d.GRAPHITE, ha="left")
    cv.line(s1, (p[0] + 0.45, s1[1]), d.GRAPHITE, 0.6, dashed=True)
    cv.line(s2, (p[0] + 0.45, 0), d.GRAPHITE, 0.6, dashed=True)
    return cv.save(stem)


def _boxed(cv: Canvas, xy, text: str, colour: str, ha: str = "center") -> None:
    """A label on a white patch, so lines behind it do not cut through the text."""
    cv.ax.text(xy[0], xy[1], text, fontsize=SMALL, color=c(colour), ha=ha, va="center", zorder=8,
               bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})


def doppler(box: d.Box, stem: Path, ratio: float = 0.5, ahead: str = "higher $f$", behind: str = "lower $f$",
            source: str = "$\\vec{v}_s$", angle: str = "$\\theta$", hyp: str = "", leg: str = ""
            ) -> tuple[Path, Path]:
    """Wave crests sent out by a source moving right at `ratio` times the wave speed, each circle centred where
    the source was when it sent it. ratio < 1: crests bunch ahead (`ahead`) and spread behind (`behind`).
    ratio > 1: the circles pile up on a cone (a shock wave) with half-angle `angle`, sin(theta) = 1/ratio; a
    dashed flight line runs behind the source. With `hyp` and `leg` set, the right triangle is drawn: the source's
    path `hyp` (v_s t) along the axis and the oldest crest's radius `leg` (v t) to its tangent point."""
    w, h = box.width, box.height
    n = 5
    step = 1.0
    R = n * step
    span = R * (1 + ratio) if ratio < 1 else n * step * ratio + R
    k = min((w - 1.6) / span, (h - 0.8) / (2 * R))
    cv = Canvas(w, h, origin=(0.8 + R * k, h / 2))
    xs_now = n * step * ratio * k
    for i in range(1, n + 1):
        cx = (n - i) * step * ratio * k
        cv.ax.add_patch(Circle((cx, 0), i * step * k, fill=False, edgecolor=c(d.BLUE), lw=1.2, zorder=3))
    cv.ax.plot([xs_now], [0], "o", color=c(d.CARDINAL), ms=8, zorder=6)
    _arrow(cv, (xs_now, 0), (xs_now + 0.8, 0), d.CARDINAL, 2.0)
    if ratio < 1:
        _boxed(cv, (xs_now + 0.5, 0.3), source, d.CARDINAL)
        _boxed(cv, (R * k - 0.05, -0.75 * R * k), ahead, d.INK, ha="left")
        _boxed(cv, (-R * k + 0.05, -0.75 * R * k), behind, d.INK, ha="right")
    else:
        _boxed(cv, (xs_now + 0.5, 0.3), source, d.CARDINAL)
        th = math.asin(1 / ratio)
        L = 1.15 * xs_now * math.cos(th)
        for sgn in (1, -1):
            tip = (xs_now - L * math.cos(th), sgn * L * math.sin(th))
            cv.line((xs_now, 0), tip, d.CARDINAL, 1.6, z=4)
        cv.line((-R * k, 0), (xs_now, 0), d.GRAPHITE, 0.9, dashed=True, z=4)
        ra = 0.45 * xs_now
        cv.ax.add_patch(Arc((xs_now, 0), 2 * ra, 2 * ra, theta1=180 - math.degrees(th), theta2=180,
                            color=c(d.GRAPHITE), lw=1.2, zorder=5))
        mid = math.pi - th / 2
        _boxed(cv, (xs_now + 1.18 * ra * math.cos(mid), 1.18 * ra * math.sin(mid)), angle, d.GRAPHITE)
        if hyp:
            tx, ty = xs_now - xs_now * math.cos(th) ** 2, xs_now * math.cos(th) * math.sin(th)
            cv.line((0, 0), (tx, ty), d.INK, 1.8, z=6)
            cv.ax.plot([0], [0], "o", color=c(d.INK), ms=5, zorder=6)
            _boxed(cv, (tx / 2 - 0.15, ty / 2 + 0.05), leg, d.INK, ha="right")
            _boxed(cv, (xs_now / 2, -0.25), hyp, d.INK)
    return cv.save(stem)


def point_source(box: d.Box, stem: Path, r1: str = "$r_1$", r2: str = "$r_2$", i1: str = "$I_1$",
                 i2: str = "$I_2$", source: str = "$P$") -> tuple[Path, Path]:
    """A point source sending sound out evenly: two spheres (seen as circles) of radius r1 and r2; the same
    power passes through each, spread over 4 pi r^2."""
    w, h = box.width, box.height
    R2 = min(h / 2 - 0.4, w / 2 - 0.4)
    R1 = R2 * 0.45
    cv = Canvas(w, h, origin=(w / 2, h / 2))
    for R, ls in ((R1, "--"), (R2, "--")):
        cv.ax.add_patch(Circle((0, 0), R, fill=False, edgecolor=c(d.GRAPHITE), lw=1.0, ls=ls, zorder=2))
    cv.ax.plot([0], [0], "o", color=c(d.CARDINAL), ms=8, zorder=6)
    cv.label((0, -0.3), source, SMALL, d.CARDINAL)
    for R, text, ang in ((R1, r1, 75), (R2, r2, 15)):
        a = math.radians(ang)
        _arrow(cv, (0, 0), (R * math.cos(a), R * math.sin(a)), d.INK, 1.2, THIN)
        cv.label((R * math.cos(a) / 2 - 0.1, R * math.sin(a) / 2 + 0.2), text, SMALL)
    cv.label((-R1 * 0.7 - 0.05, -R1 * 0.7 - 0.05), i1, SMALL, d.BLUE, ha="right")
    cv.label((-R2 * 0.7 - 0.05, -R2 * 0.7 - 0.05), i2, SMALL, d.BLUE, ha="right")
    return cv.save(stem)


DRAWERS = {"wave_types": wave_types, "string_pulley": string_pulley, "string_element": string_element,
           "pulse_reflect": pulse_reflect, "modes": modes, "sound_tube": sound_tube, "two_speakers": two_speakers,
           "doppler": doppler, "point_source": point_source}
