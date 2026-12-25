"""Motion diagrams (University Physics chapters 3 and 4), drawn in code. Each drawer takes the picture box and an
output stem and returns (svg, png). The deck module computes every plotted point and every tick label; the drawers
only place them."""

from __future__ import annotations

from pathlib import Path

from matplotlib.patches import FancyArrowPatch

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c

SMALL = ANGLE_PT * 0.85
AXIS = "-|>,head_length=8,head_width=3"
COLORS = {"blue": d.BLUE, "red": d.CARDINAL, "grey": d.GRAPHITE, "ink": d.INK}


def _axis(cv: Canvas, a, b) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=AXIS, mutation_scale=1, color=c(d.INK), lw=1.25,
                                    shrinkA=0, shrinkB=0, zorder=2))


def graph(box: d.Box, stem: Path, curves: list | None = None, points: list | None = None,
          xlabel: str = "$t$", ylabel: str = "$x$", xticks: list | None = None, yticks: list | None = None,
          dashed: list | None = None, texts: list | None = None, arrows: list | None = None) -> tuple[Path, Path]:
    """A graph of one or more curves. curves = [[label, xs, ys, colour, label_index, label_ha], ...] in data units;
    points = [[x, y, text, colour, ha], ...] marked dots; xticks/yticks = [[value, text], ...];
    dashed = [[x0, y0, x1, y1], ...] thin guide lines; texts = [[x, y, text, colour, ha], ...] labels without a
    dot, centred 0.2 in above the point, or just to its right with ha "left". The horizontal axis is drawn at y = 0."""
    curves, points = curves or [], points or []
    xs = [x for cu in curves for x in cu[1]] + [p[0] for p in points] + [0.0]
    ys = [y for cu in curves for y in cu[2]] + [p[1] for p in points] + [0.0]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    left, right, bottom, top = 0.85, 1.45, 0.55, 0.6
    kx = (box.width - left - right) / ((x1 - x0) or 1.0)
    ky = (box.height - bottom - top) / ((y1 - y0) or 1.0)
    cv = Canvas(box.width, box.height, origin=(left - x0 * kx, bottom - y0 * ky))

    def p(x: float, y: float) -> tuple[float, float]:
        return x * kx, y * ky

    _axis(cv, p(x0, 0), (x1 * kx + 0.35, 0))
    _axis(cv, (x0 * kx, y0 * ky - 0.15), (x0 * kx, y1 * ky + 0.4))
    cv.label((x1 * kx + 0.42, 0), xlabel, LABEL_PT, ha="left")
    cv.label((x0 * kx + 0.12, y1 * ky + 0.35), ylabel, LABEL_PT, ha="left")
    for v, text in xticks or []:
        cv.line(p(v, 0), (v * kx, -0.07), d.INK, 1.0)
        cv.ax.text(v * kx, -0.25, text, fontsize=SMALL, color=c(d.GRAPHITE), ha="center", va="center", zorder=7,
                   bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0})
    for v, text in yticks or []:
        cv.line((x0 * kx, v * ky), (x0 * kx - 0.07, v * ky), d.INK, 1.0)
        cv.label((x0 * kx - 0.12, v * ky), text, SMALL, d.GRAPHITE, ha="right")
    for a, b, e, f in dashed or []:
        cv.line(p(a, b), p(e, f), d.GRAPHITE, 0.8, dashed=True)
    for label, cx, cy, *rest in curves:
        colour = COLORS[rest[0]] if rest else d.CARDINAL
        cv.ax.plot([x * kx for x in cx], [y * ky for y in cy], color=c(colour), lw=2.5, zorder=4)
        if label:
            i = rest[1] if len(rest) > 1 else len(cx) - 1
            ha = rest[2] if len(rest) > 2 else "left"
            dx = 0.1 if ha == "left" else -0.1
            cv.label((cx[i] * kx + dx, cy[i] * ky + 0.22), label, SMALL, colour, ha=ha)
    for x, y, text, *rest in points:
        colour = COLORS[rest[0]] if rest else d.INK
        cv.ax.plot([x * kx], [y * ky], "o", color=c(colour), ms=5, zorder=6)
        if text:
            ha = rest[1] if len(rest) > 1 else "left"
            dx = 0.12 if ha == "left" else -0.12 if ha == "right" else 0.0
            cv.label((x * kx + dx, y * ky + 0.25), text, SMALL, colour, ha=ha)
    for a, b, e, f, *rest in arrows or []:  # direction heads, drawn on a short piece of a path
        colour = COLORS[rest[0]] if rest else d.INK
        cv.ax.add_patch(FancyArrowPatch(p(a, b), p(e, f), arrowstyle="-|>,head_length=9,head_width=4",
                                        mutation_scale=1, color=c(colour), lw=0, zorder=7))
    for x, y, text, *rest in texts or []:
        colour = COLORS[rest[0]] if rest else d.GRAPHITE
        if len(rest) > 1 and rest[1] == "left":  # beside the point, to its right
            cv.label((x * kx + 0.1, y * ky), text, SMALL, colour, ha="left")
        else:
            cv.label((x * kx, y * ky + 0.2), text, SMALL, colour)
    return cv.save(stem)


def number_line(box: d.Box, stem: Path, ticks: list | None = None, legs: list | None = None,
                marks: list | None = None, unit: str = "") -> tuple[Path, Path]:
    """A position axis with displacement legs stacked above it. ticks = [[x, text], ...];
    legs = [[x_from, x_to, label, colour], ...] drawn bottom to top in order; marks = [[x, text], ...] dots on the
    axis. All x in data units."""
    ticks, legs, marks = ticks or [], legs or [], marks or []
    xs = [t[0] for t in ticks] + [v for leg in legs for v in leg[:2]] + [m[0] for m in marks] + [0.0]
    lo, hi = min(xs), max(xs)
    k = (box.width - 1.3) / ((hi - lo) or 1.0)
    step = min(0.75, (box.height - 1.4) / max(len(legs), 1))
    base = box.height / 2 - step * len(legs) / 2
    cv = Canvas(box.width, box.height, origin=(0.65 - lo * k, base))
    _axis(cv, (lo * k - 0.3, 0), (hi * k + 0.45, 0))
    if unit:
        cv.label((hi * k + 0.45, -0.5), unit, SMALL, d.GRAPHITE, ha="right")
    for x, text in ticks:
        cv.line((x * k, 0.07), (x * k, -0.07), d.INK, 1.0)
        cv.label((x * k, -0.28), text, SMALL, d.GRAPHITE)
    for i, (a, b, label, *rest) in enumerate(legs):
        colour = COLORS[rest[0]] if rest else d.BLUE
        y = step * (i + 1)
        cv.line((a * k, y - 0.12), (a * k, y + 0.12), colour, 1.0)
        cv.ax.add_patch(FancyArrowPatch((a * k, y), (b * k, y), arrowstyle="-|>,head_length=9,head_width=3.5",
                                        mutation_scale=1, color=c(colour), lw=2.5, shrinkA=0, shrinkB=0, zorder=4))
        cv.label(((a + b) / 2 * k, y + 0.24), label, SMALL, colour)
    for x, text in marks:
        cv.ax.plot([x * k], [0], "o", color=c(d.CARDINAL), ms=6, zorder=6)
        if text:
            cv.label((x * k, -0.55), text, SMALL, d.CARDINAL)
    return cv.save(stem)


def circular(box: d.Box, stem: Path, tangential: bool = False, t_label: str = "$\\vec{a}_T$"
             ) -> tuple[Path, Path]:
    """A particle on a circle (shape only): velocity along the tangent, centripetal acceleration toward the centre.
    With `tangential`, a tangential acceleration and the total acceleration as well."""
    import math
    r = min(box.width, box.height) / 2 - 0.85
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    ts = [i * 2 * math.pi / 200 for i in range(201)]
    cv.ax.plot([r * math.cos(t) for t in ts], [r * math.sin(t) for t in ts], color=c(d.GRAPHITE), lw=1.2)
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=4)
    th = math.radians(40)
    p = (r * math.cos(th), r * math.sin(th))
    tang = (-math.sin(th), math.cos(th))
    cv.line((0, 0), p, d.GRAPHITE, 0.8, dashed=True)
    q = 0.3 * r
    cv.label((q * math.cos(th) - 0.2 * math.sin(th), q * math.sin(th) + 0.2 * math.cos(th)), "$r$", SMALL,
             d.GRAPHITE)
    arrow = "-|>,head_length=9,head_width=3.5"

    def arr(a, b, colour):
        cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=arrow, mutation_scale=1, color=c(colour), lw=2.5,
                                        shrinkA=0, shrinkB=0, zorder=4))
    v_end = (p[0] + 1.1 * tang[0], p[1] + 1.1 * tang[1])
    arr(p, v_end, d.BLUE)
    cv.label((v_end[0] - 0.15, v_end[1] + 0.2), "$\\vec{v}$", LABEL_PT, d.BLUE)
    ac = (p[0] - 0.85 * math.cos(th), p[1] - 0.85 * math.sin(th))
    arr(p, ac, d.CARDINAL)
    mid = ((p[0] + ac[0]) / 2, (p[1] + ac[1]) / 2)
    cv.label((mid[0] + 0.3 * math.sin(th), mid[1] - 0.3 * math.cos(th)), "$\\vec{a}_c$", LABEL_PT, d.CARDINAL)
    if tangential:
        out = (0.22 * math.cos(th), 0.22 * math.sin(th))  # drawn just outside v, parallel to it
        a0 = (p[0] + out[0], p[1] + out[1])
        at = (a0[0] + 0.6 * tang[0], a0[1] + 0.6 * tang[1])
        arr(a0, at, d.GRAPHITE)
        cv.label((at[0] + 0.3 * math.cos(th), at[1] + 0.3 * math.sin(th)), t_label, LABEL_PT, d.GRAPHITE)
        tot = (ac[0] + 0.55 * tang[0], ac[1] + 0.55 * tang[1])
        arr(p, tot, d.INK)
        cv.label((tot[0] - 0.2, tot[1] + 0.1), "$\\vec{a}$", LABEL_PT, d.INK)
    cv.ax.plot([p[0]], [p[1]], "o", color=c(d.INK), ms=7, zorder=6)
    return cv.save(stem)


DRAWERS = {"graph": graph, "number_line": number_line, "circular": circular}
