"""Electric and magnetic diagrams (University Physics Vol. 2, chapters 5-11), drawn in code. Each drawer takes the
picture box and an output stem and returns (svg, png). Positions are schematic world units scaled to fit the box;
the deck module writes every label and passes every number that is printed."""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from matplotlib.patches import Arc, Circle, Ellipse, FancyArrowPatch, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c

SMALL = ANGLE_PT * 0.85
HEAD = "-|>,head_length=9,head_width=3.5"
BOTH = "<|-|>,head_length=7,head_width=2.5"
COL = {"red": d.CARDINAL, "blue": d.BLUE, "grey": d.GRAPHITE, "ink": d.INK}
MINUS = "−"


def _col(name: str) -> str:
    return COL.get(name, name)


def _arrow(cv: Canvas, a, b, colour: str, lw: float = 2.2, style: str = HEAD, z: int = 5) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=1, color=c(colour), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=z))


def _sign_colour(sign: str) -> str:
    return d.CARDINAL if sign.startswith("+") else d.BLUE


def _charge(cv: Canvas, xy, sign: str, r: float = 0.26) -> None:
    """A point charge: a filled disc (cardinal for +, blue for -) with its sign in white."""
    if not sign:
        cv.ax.add_patch(Circle(xy, 0.07, color=c(d.INK), zorder=6))
        return
    cv.ax.add_patch(Circle(xy, r, facecolor=c(_sign_colour(sign)), edgecolor="none", zorder=6))
    cv.ax.text(xy[0], xy[1] - 0.01, sign.replace("-", MINUS), fontsize=SMALL, color="white", ha="center",
               va="center", zorder=7, fontweight="bold")


class _Fit:
    """Maps world units into the picture box with equal scale and an inch margin."""

    def __init__(self, box: d.Box, bounds, margin: float = 0.55):
        x0, x1, y0, y1 = bounds
        self.k = min((box.width - 2 * margin) / (x1 - x0), (box.height - 2 * margin) / (y1 - y0))
        self.ox = box.width / 2 - self.k * (x0 + x1) / 2
        self.oy = box.height / 2 - self.k * (y0 + y1) / 2
        self.cv = Canvas(box.width, box.height, origin=(0, 0))

    def __call__(self, x: float, y: float) -> tuple[float, float]:
        return self.ox + self.k * x, self.oy + self.k * y


OFFSETS = {"above": (0, 0.48, "center"), "below": (0, -0.48, "center"), "left": (-0.42, 0, "right"),
           "right": (0.42, 0, "left")}


def charges(box: d.Box, stem: Path, items: list | None = None, arrows: list | None = None,
            texts: list | None = None, dashed: list | None = None, axes: bool = False,
            bounds: list | None = None) -> tuple[Path, Path]:
    """Point charges and force or field arrows. items = [[x, y, sign, name, where], ...] (sign "+", "-", or "" for
    a field point drawn as a dot; where = above/below/left/right); arrows = [[x0, y0, x1, y1, colour, label,
    where], ...] in world units, label placed at the head; texts = [[x, y, text, colour], ...]; dashed = guide
    lines; axes draws x and y axes through the world origin."""
    items, arrows = items or [], arrows or []
    pts = [(i[0], i[1]) for i in items] + [(a[0], a[1]) for a in arrows] + [(a[2], a[3]) for a in arrows]
    if bounds is None:
        xs, ys = [p[0] for p in pts] + [0.0], [p[1] for p in pts] + [0.0]
        bounds = [min(xs) - 0.6, max(xs) + 0.6, min(ys) - 0.6, max(ys) + 0.6]
    f = _Fit(box, bounds)
    cv = f.cv
    if axes:
        x0, x1, y0, y1 = bounds
        _arrow(cv, f(x0, 0), f(x1, 0), d.GRAPHITE, 1.2, "-|>,head_length=7,head_width=2.5", 2)
        _arrow(cv, f(0, y0), f(0, y1), d.GRAPHITE, 1.2, "-|>,head_length=7,head_width=2.5", 2)
        cv.label((f(x1, 0)[0] + 0.05, f(x1, 0)[1] - 0.25), "$x$", LABEL_PT, d.GRAPHITE, ha="right")
        cv.label((f(0, y1)[0] + 0.12, f(0, y1)[1] - 0.05), "$y$", LABEL_PT, d.GRAPHITE, ha="left", va="top")
    for a, b, e, g in dashed or []:
        cv.line(f(a, b), f(e, g), d.GRAPHITE, 0.9, dashed=True)
    for x0, y0, x1, y1, colour, *rest in arrows:
        _arrow(cv, f(x0, y0), f(x1, y1), _col(colour), 2.5)
        if rest and rest[0]:
            dx, dy, ha = OFFSETS[rest[1] if len(rest) > 1 else "above"]
            hx, hy = f(x1, y1)
            cv.label((hx + dx * 0.7, hy + dy * 0.7), rest[0], LABEL_PT, _col(colour), ha=ha)
    for x, y, sign, *rest in items:
        _charge(cv, f(x, y), sign)
        if rest and rest[0]:
            dx, dy, ha = OFFSETS[rest[1] if len(rest) > 1 else "above"]
            cx, cy = f(x, y)
            cv.label((cx + dx, cy + dy), rest[0], LABEL_PT, ha=ha)
    for x, y, text, *rest in texts or []:
        cv.label(f(x, y), text, LABEL_PT, _col(rest[0]) if rest else d.INK)
    return cv.save(stem)


def _field(p: np.ndarray, qs: list) -> np.ndarray:
    e = np.zeros(2)
    for x, y, q in qs:
        r = p - np.array([x, y])
        e += q * r / (np.hypot(*r) ** 3 + 1e-12)
    return e


def _trace(start: np.ndarray, qs: list, sign: float, lim: list, stop: float) -> np.ndarray:
    """Follows the field (sign +1) or against it (-1) from start until it reaches another charge or leaves."""
    x0, x1, y0, y1 = lim
    path, p, ds = [start.copy()], start.copy(), 0.02
    for _ in range(4000):
        k1 = _field(p, qs)
        n1 = np.hypot(*k1)
        if n1 < 1e-9:
            break
        mid = p + 0.5 * ds * sign * k1 / n1
        k2 = _field(mid, qs)
        p = p + ds * sign * k2 / (np.hypot(*k2) + 1e-12)
        path.append(p.copy())
        if not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1):
            break
        if any(math.hypot(p[0] - x, p[1] - y) < stop and q * sign < 0 for x, y, q in qs):
            break
    return np.array(path)


def field_lines(box: d.Box, stem: Path, qs: list | None = None, n: int = 8, bounds: list | None = None,
                names: list | None = None) -> tuple[Path, Path]:
    """Field lines of point charges qs = [[x, y, q], ...] (q in units of the smallest charge): n lines per unit of
    charge leave each positive charge (or enter each negative charge when there is no positive one), evenly
    spaced, with an arrowhead on each. names = [[x, y, text], ...] labels written next to the charges."""
    qs = [[float(a), float(b), float(q)] for a, b, q in (qs or [[0, 0, 1]])]
    n = int(n)
    bounds = bounds or [-3, 3, -2.2, 2.2]
    f = _Fit(box, bounds, margin=0.3)
    cv = f.cv
    x0, x1, y0, y1 = bounds
    lim = [x0 - 2, x1 + 2, y0 - 2, y1 + 2]
    pos = [q for q in qs if q[2] > 0]
    starts = pos if pos else [q for q in qs if q[2] < 0]
    sign = 1.0 if pos else -1.0
    r0 = 0.12
    far = [x0 - 15, x1 + 15, y0 - 15, y1 + 15]

    def draw(path: np.ndarray, forward: bool) -> None:
        pts = [f(px, py) for px, py in path]
        cv.ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c(d.GRAPHITE), lw=1.3, zorder=3)
        seg = np.cumsum([0] + [math.dist(pts[j], pts[j + 1]) for j in range(len(pts) - 1)])
        j = int(np.searchsorted(seg, min(1.1, 0.45 * seg[-1])))
        if 0 < j < len(pts) - 1:
            a_, b_ = (pts[j - 1], pts[j]) if forward else (pts[j], pts[j - 1])
            _arrow(cv, a_, b_, d.GRAPHITE, 1.3, "-|>,head_length=8,head_width=3.2", 4)

    def start(x: float, y: float, a: float) -> np.ndarray:
        return np.array([x + r0 * math.cos(a), y + r0 * math.sin(a)])

    def ends_on(path: np.ndarray, charges: list) -> int | None:
        for k, (x, y, _) in enumerate(charges):
            if math.hypot(path[-1][0] - x, path[-1][1] - y) < 2 * r0:
                return k
        return None

    neg = [q for q in qs if q[2] < 0]
    if pos and neg and sum(q[2] for q in qs) > 0:
        # Lines in proportion to charge: every line ending on a negative charge is traced back from it, then each
        # positive charge sends its remaining lines, evenly spaced, across the arc of start angles that escape.
        landed = [0] * len(pos)
        for x, y, q in neg:
            count = int(round(n * abs(q)))
            for i in range(count):
                path = _trace(start(x, y, 2 * math.pi * (i + 0.5) / count), qs, -1.0, far, r0)
                draw(path, False)
                k = ends_on(path, pos)
                if k is not None:
                    landed[k] += 1
        for k, (x, y, q) in enumerate(pos):
            rest = int(round(n * q)) - landed[k]
            samples = 180
            esc = [ends_on(_trace(start(x, y, 2 * math.pi * i / samples), qs, 1.0, far, r0), neg) is None
                   for i in range(samples)]
            if rest <= 0 or not any(esc):
                continue
            first = next(i for i in range(samples) if esc[i] and not esc[i - 1]) if not all(esc) else 0
            length = next((m for m in range(samples) if not esc[(first + m) % samples]), samples)
            for i in range(rest):
                a = 2 * math.pi * (first + (i + 0.5) * length / rest) / samples
                draw(_trace(start(x, y, a), qs, 1.0, far, r0), True)
    else:
        starts = pos if pos else neg
        sign = 1.0 if pos else -1.0
        for x, y, q in starts:
            count = int(round(n * abs(q)))
            for i in range(count):
                draw(_trace(start(x, y, 2 * math.pi * (i + 0.5) / count), qs, sign, lim, r0), sign > 0)
    cv.ax.set_xlim(0, box.width)
    cv.ax.set_ylim(0, box.height)
    for x, y, q in qs:
        _charge(cv, f(x, y), "+" if q > 0 else "-", 0.22)
    for x, y, text in names or []:
        cv.ax.text(*f(x, y), text, fontsize=LABEL_PT, color=c(d.INK), ha="center", va="center", zorder=8,
                   bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0})
    return cv.save(stem)


def _signs(cv: Canvas, pts, sign: str) -> None:
    for x, y in pts:
        cv.ax.text(x, y, sign.replace("-", MINUS), fontsize=LABEL_PT, color=c(_sign_colour(sign)), ha="center",
                   va="center", zorder=7, fontweight="bold")


def _sphere(cv: Canvas, xy, r: float) -> None:
    cv.ax.add_patch(Circle(xy, r, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))


def _rod(cv: Canvas, x: float, y: float, sign: str) -> None:
    cv.ax.add_patch(Rectangle((x - 0.25, y - 1.1), 0.5, 2.2, facecolor="white", edgecolor=c(d.INK), lw=1.5,
                              zorder=3))
    _signs(cv, [(x, y - 0.75 + 0.5 * i) for i in range(4)], sign)


def induction(box: d.Box, stem: Path, stage: str = "polarize", rod: str = "+", label: str = "",
              flow: str = "electrons", flow2: str = "from ground") -> tuple[Path, Path]:
    """Charging by induction, one stage per picture. stage: "polarize" (charged rod near a neutral metal sphere),
    "pair" (rod near two touching spheres), "apart" (the spheres pulled apart, rod gone), "ground" (rod near a
    grounded sphere, electrons flow along the wire) or "after" (grounded sphere left charged, rod gone)."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    other = "-" if rod == "+" else "+"
    cy, r = h / 2 + 0.2, 0.95
    near = lambda cx: [(cx - r * 0.62, cy + 0.45), (cx - r * 0.75, cy), (cx - r * 0.62, cy - 0.45)]  # noqa: E731
    far = lambda cx: [(cx + r * 0.62, cy + 0.45), (cx + r * 0.75, cy), (cx + r * 0.62, cy - 0.45)]  # noqa: E731
    spread = lambda cx: [(cx + 0.6 * math.cos(a), cy + 0.6 * math.sin(a)) for a in (0.5, 2.6, 4.7)]  # noqa: E731
    if stage in ("polarize", "ground", "grounded"):
        _rod(cv, 0.7, cy, rod)
        cx = w / 2 - 0.4
        _sphere(cv, (cx, cy), r)
        if stage != "grounded":
            _signs(cv, near(cx), other)
        if stage == "polarize":
            _signs(cv, far(cx), rod)
        else:
            gx = cx + r + 1.0
            cv.line((cx + r, cy), (gx, cy), d.INK, 1.5)
            cv.line((gx, cy), (gx, 0.7), d.INK, 1.5)
            for i, half in enumerate((0.35, 0.24, 0.13)):
                cv.line((gx - half, 0.7 - 0.12 * i), (gx + half, 0.7 - 0.12 * i), d.INK, 1.5)
            if stage == "ground":
                ends = [(gx - 0.25, 0.9), (gx - 0.25, cy - 0.3)]
                _arrow(cv, *(ends if rod == "+" else ends[::-1]), d.BLUE, 1.8)
                cv.label((gx - 0.4, 1.25), flow, SMALL, d.BLUE, ha="right")
                cv.label((gx - 0.4, 0.9), flow2, SMALL, d.BLUE, ha="right")
    elif stage == "pair":
        _rod(cv, 0.9, cy, rod)
        c1, c2 = w / 2 - 0.35, w / 2 - 0.35 + 2 * r
        _sphere(cv, (c1, cy), r)
        _sphere(cv, (c2, cy), r)
        _signs(cv, near(c1), other)
        _signs(cv, far(c2), rod)
    elif stage == "apart":
        c1, c2 = w / 2 - 1.5, w / 2 + 1.5
        _sphere(cv, (c1, cy), r)
        _sphere(cv, (c2, cy), r)
        _signs(cv, spread(c1), other)
        _signs(cv, spread(c2), rod)
    else:
        cx = w / 2
        _sphere(cv, (cx, cy), r)
        _signs(cv, spread(cx), other)
    if label:
        cv.label((w / 2, 0.3), label, SMALL, d.GRAPHITE)
    return cv.save(stem)


def distribution(box: d.Box, stem: Path, kind: str = "line", size: str = "$L$", height: str = "$z$",
                 element: str = "$dq$", field: str = "$d\\vec{E}$", arrows: bool = True,
                 distance: str = "") -> tuple[Path, Path]:
    """A charge distribution and a point P on its axis at height z. kind "line": a rod with two matching elements
    whose sideways field parts cancel; "ring": a ring of radius R seen at an angle; "disk": a disk made of rings.
    arrows False leaves out the field arrows (for potential); distance labels the line from an element to P."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    cx, base = w / 2, 1.1
    pz = h - 1.7
    if kind == "line":
        half = 2.1
        cv.ax.plot([cx - half, cx + half], [base, base], color=c(d.CARDINAL), lw=6, solid_capstyle="butt", zorder=3)
        _arrow(cv, (cx - half, base - 0.45), (cx + half, base - 0.45), d.GRAPHITE, 1.1, BOTH)
        cv.label((cx, base - 0.72), size, LABEL_PT, d.GRAPHITE)
        els = [(cx - 1.2, base), (cx + 1.2, base)]
    else:
        rx, ry = 2.0, 0.55
        if kind == "disk":
            cv.ax.add_patch(Ellipse((cx, base), 2 * rx, 2 * ry, facecolor=c("F4D9DD"),
                                    edgecolor=c(d.CARDINAL), lw=2, zorder=2))
            cv.ax.add_patch(Ellipse((cx, base), 1.2 * rx, 1.2 * ry, facecolor="none", edgecolor=c(d.CARDINAL),
                                    lw=3, zorder=3))
            els = [(cx - 0.6 * rx, base), (cx + 0.6 * rx, base)]
        else:
            cv.ax.add_patch(Ellipse((cx, base), 2 * rx, 2 * ry, facecolor="none", edgecolor=c(d.CARDINAL), lw=5,
                                    zorder=3))
            els = [(cx - rx, base), (cx + rx, base)]
        cv.line((cx, base), (cx + rx, base), d.GRAPHITE, 1.1)
        cv.label((cx + 0.55 * rx, base + 0.18), size, SMALL, d.GRAPHITE)
    cv.line((cx, base), (cx, pz), d.GRAPHITE, 1.0, dashed=True)
    cv.label((cx - 0.15, (base + pz) / 2), height, LABEL_PT, d.GRAPHITE, ha="right")
    cv.ax.add_patch(Circle((cx, pz), 0.07, color=c(d.INK), zorder=6))
    cv.label((cx - 0.2, pz + 0.05), "$P$", LABEL_PT, ha="right")
    for i, (ex, ey) in enumerate(els):
        cv.ax.add_patch(Circle((ex, ey), 0.09, color=c(d.INK), zorder=6))
        cv.line((ex, ey), (cx, pz), d.GRAPHITE, 0.9, dashed=True)
        ux, uy = cx - ex, pz - ey
        n = math.hypot(ux, uy)
        if arrows:
            _arrow(cv, (cx, pz), (cx + 0.9 * ux / n, pz + 0.9 * uy / n), d.BLUE, 2.2)
    if distance:
        ex, ey = els[1]
        cv.label(((ex + cx) / 2 + 0.2, (ey + pz) / 2 + 0.1), distance, SMALL, d.GRAPHITE, ha="left")
    cv.label((els[0][0], els[0][1] + 0.35), element, SMALL)
    if not arrows:
        return cv.save(stem)
    _arrow(cv, (cx, pz), (cx, pz + 1.2), d.CARDINAL, 2.6)
    cv.label((cx - 0.15, pz + 1.15), "$\\vec{E}$", SMALL, d.CARDINAL, ha="right")
    cv.label((cx + 0.9 * (cx - els[0][0]) / math.hypot(cx - els[0][0], pz - base) + 0.15, pz + 0.75), field,
             SMALL, d.BLUE, ha="left")
    return cv.save(stem)


def plates(box: d.Box, stem: Path, left: str = "$+\\sigma$", right: str = "$-\\sigma$", inside: str = "$E$",
           outside: str = "$E = 0$") -> tuple[Path, Path]:
    """Two large parallel plates, positive on the left and negative on the right: a uniform field between them
    (arrows left to right) and none outside."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    xl, xr, y0, y1 = w / 2 - 1.4, w / 2 + 1.4, 0.7, h - 0.9
    for x, sign in ((xl, "+"), (xr, "-")):
        cv.ax.add_patch(Rectangle((x - 0.08, y0), 0.16, y1 - y0, facecolor=c(_sign_colour(sign)), edgecolor="none",
                                  zorder=3))
        _signs(cv, [(x + (-0.3 if sign == "+" else 0.3), y0 + 0.35 + i * (y1 - y0 - 0.7) / 4) for i in range(5)],
               sign)
    for i in range(5):
        y = y0 + 0.35 + i * (y1 - y0 - 0.7) / 4
        _arrow(cv, (xl + 0.2, y), (xr - 0.2, y), d.GRAPHITE, 1.4)
    cv.label((xl, y1 + 0.35), left, LABEL_PT, d.CARDINAL)
    cv.label((xr, y1 + 0.35), right, LABEL_PT, d.BLUE)
    cv.ax.text(w / 2, (y0 + y1) / 2 + (y1 - y0) / 8, inside, fontsize=LABEL_PT, color=c(d.INK), ha="center",
               va="center", zorder=7, bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
    cv.label((xl - 0.9, (y0 + y1) / 2), outside, SMALL, d.GRAPHITE)
    cv.label((xr + 0.9, (y0 + y1) / 2), outside, SMALL, d.GRAPHITE)
    return cv.save(stem)


def dipole(box: d.Box, stem: Path, angle: float = 35.0, field: str = "$\\vec{E}$", moment: str = "$\\vec{p}$",
           theta: str = "$\\theta$", fplus: str = "$\\vec{F}_+$", fminus: str = "$\\vec{F}_-$") -> tuple[Path, Path]:
    """A dipole (-q and +q joined by a rod) tilted at an angle to a uniform field pointing right: equal and
    opposite forces (no net force) that turn it toward the field."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    for y in (0.45, 0.95, h - 1.45, h - 0.95):
        _arrow(cv, (0.3, y), (w - 0.4, y), d.STEEL, 1.1, "-|>,head_length=8,head_width=3")
    cv.label((w - 0.45, h - 0.65), field, LABEL_PT, d.GRAPHITE, ha="right")
    cx, cy, half = w / 2 - 0.2, h / 2 - 0.15, 1.35
    a = math.radians(angle)
    pp = (cx + half * math.cos(a), cy + half * math.sin(a))
    pm = (cx - half * math.cos(a), cy - half * math.sin(a))
    cv.line(pm, pp, d.INK, 2.0, z=5)
    _arrow(cv, (cx - 0.55 * math.cos(a), cy - 0.55 * math.sin(a)), (cx + 0.75 * math.cos(a), cy + 0.75 * math.sin(a)),
           d.INK, 3.0, z=6)
    cv.label((cx - 0.25, cy + 0.35), moment, LABEL_PT, ha="right")
    _charge(cv, pp, "+")
    _charge(cv, pm, "-")
    _arrow(cv, (pp[0] + 0.3, pp[1]), (pp[0] + 1.3, pp[1]), d.CARDINAL, 2.5, z=6)
    cv.label((pp[0] + 0.8, pp[1] + 0.32), fplus, LABEL_PT, d.CARDINAL)
    _arrow(cv, (pm[0] - 0.3, pm[1]), (pm[0] - 1.3, pm[1]), d.BLUE, 2.5, z=6)
    cv.label((pm[0] - 0.8, pm[1] + 0.32), fminus, LABEL_PT, d.BLUE)
    cv.line((cx, cy), (cx + 1.2, cy), d.GRAPHITE, 0.9, dashed=True)
    cv.angle((cx, cy), 0, angle, theta)
    return cv.save(stem)


def flux(box: d.Box, stem: Path, angle: float = 30.0, field: str = "$\\vec{E}$", normal: str = "$\\hat{n}$",
         theta: str = "$\\theta$", area: str = "$A$") -> tuple[Path, Path]:
    """Side view of a flat surface of area A in a uniform field pointing right: the surface's normal makes the
    angle theta with the field, so only E cos(theta) crosses it."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    for i in range(6):
        y = 0.5 + i * (h - 1.2) / 5
        _arrow(cv, (0.3, y), (w - 0.4, y), d.STEEL, 1.1, "-|>,head_length=8,head_width=3")
    cv.label((w - 0.45, h - 0.4), field, LABEL_PT, d.GRAPHITE, ha="right")
    cx, cy, half = w / 2 - 0.3, h / 2 - 0.2, 1.5
    a = math.radians(angle)
    t = (-math.sin(a), math.cos(a))  # along the surface; the normal is (cos a, sin a)
    cv.ax.plot([cx - half * t[0], cx + half * t[0]], [cy - half * t[1], cy + half * t[1]], color=c(d.CARDINAL),
               lw=6, solid_capstyle="butt", zorder=5)
    cv.label((cx + half * t[0] - 0.3, cy + half * t[1] + 0.15), area, LABEL_PT, d.CARDINAL, ha="right")
    _arrow(cv, (cx, cy), (cx + 1.4 * math.cos(a), cy + 1.4 * math.sin(a)), d.INK, 2.8, z=6)
    cv.label((cx + 1.55 * math.cos(a) + 0.1, cy + 1.55 * math.sin(a) + 0.15), normal, LABEL_PT, ha="left")
    cv.line((cx, cy), (cx + 1.3, cy), d.GRAPHITE, 0.9, dashed=True, z=6)
    cv.angle((cx, cy), 0, angle, theta)
    return cv.save(stem)


def _dashed_circle(cv: Canvas, xy, r: float, label: str = "") -> None:
    cv.ax.add_patch(Circle(xy, r, facecolor="none", edgecolor=c(d.GRAPHITE), lw=1.6, linestyle=(0, (5, 3)),
                           zorder=2))
    if label:
        cv.label((xy[0] + r * 0.75 + 0.15, xy[1] + r * 0.75 + 0.15), label, LABEL_PT, d.GRAPHITE, ha="left")


def gauss(box: d.Box, stem: Path, mode: str = "charges", items: list | None = None, label: str = "$S$",
          inside: str = "", outside: str = "", charge: str = "") -> tuple[Path, Path]:
    """Gaussian surfaces (dashed) for Gauss's law.
    mode "charges": a closed surface with point charges items = [[x, y, sign, name], ...] in inches from the
    centre (inside or outside it); "sphere": a charged ball inside a larger Gaussian sphere, field radial;
    "cylinder": a line charge through a Gaussian cylinder, field radial; "plane": a charged sheet (edge on) with
    a Gaussian box through it, field out of both faces; "conductor": a charged conductor, charge on its surface,
    field zero inside and at right angles outside; "cavity": a neutral conductor with a charge in a hollow;
    "pillbox": a conductor's surface (edge on) with a small Gaussian box half in the metal; "box": a closed cube
    (edge on) in a uniform upward field, with outward normals."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    cx, cy = w / 2, h / 2
    if mode == "charges":
        _dashed_circle(cv, (cx, cy), 1.5, label)
        for x, y, sign, *rest in items or []:
            _charge(cv, (cx + x, cy + y), sign, 0.24)
            if rest and rest[0]:
                cv.label((cx + x, cy + y - 0.45), rest[0], SMALL)
    elif mode == "sphere":
        cv.ax.add_patch(Circle((cx, cy), 0.9, facecolor=c("F4D9DD"), edgecolor=c(d.CARDINAL), lw=1.8, zorder=2))
        _dashed_circle(cv, (cx, cy), 1.6, label)
        for k in range(8):
            a = 2 * math.pi * (k + 0.5) / 8
            _arrow(cv, (cx + 1.0 * math.cos(a), cy + 1.0 * math.sin(a)),
                   (cx + 2.2 * math.cos(a), cy + 2.2 * math.sin(a)), d.BLUE, 1.6)
        cv.line((cx, cy), (cx + 0.9, cy), d.INK, 1.0)
        cv.label((cx + 0.45, cy + 0.2), "$R$", SMALL)
        cv.line((cx, cy), (cx - 1.13, cy - 1.13), d.GRAPHITE, 1.0, dashed=True)
        cv.label((cx - 1.05, cy - 0.72), "$r$", LABEL_PT, d.GRAPHITE)
    elif mode == "cylinder":
        cv.ax.plot([0.3, w - 0.3], [cy, cy], color=c(d.CARDINAL), lw=5, zorder=3)
        x0, x1, rr = cx - 1.6, cx + 1.6, 1.0
        for x in (x0, x1):
            cv.ax.add_patch(Ellipse((x, cy), 0.6, 2 * rr, facecolor="none", edgecolor=c(d.GRAPHITE), lw=1.5,
                                    linestyle=(0, (5, 3)), zorder=2))
        cv.line((x0, cy + rr), (x1, cy + rr), d.GRAPHITE, 1.5, dashed=True)
        cv.line((x0, cy - rr), (x1, cy - rr), d.GRAPHITE, 1.5, dashed=True)
        for x in (cx - 1.0, cx, cx + 1.0):
            _arrow(cv, (x, cy + 0.15), (x, cy + rr + 0.8), d.BLUE, 1.6)
            _arrow(cv, (x, cy - 0.15), (x, cy - rr - 0.8), d.BLUE, 1.6)
        _arrow(cv, (x0, cy - rr - 0.35), (x1, cy - rr - 0.35), d.GRAPHITE, 1.0, BOTH)
        cv.label((cx + 0.5, cy - rr - 0.6), "$L$", SMALL, d.GRAPHITE)
        cv.label((x1 + 0.45, cy + 0.5), "$r$", SMALL, d.GRAPHITE)
        cv.line((x1 + 0.3, cy), (x1 + 0.3, cy + rr), d.GRAPHITE, 1.0)
    elif mode == "plane":
        cv.ax.plot([cx, cx], [0.3, h - 0.3], color=c(d.CARDINAL), lw=5, zorder=3)
        cv.ax.add_patch(Rectangle((cx - 1.2, cy - 0.8), 2.4, 1.6, facecolor="none", edgecolor=c(d.GRAPHITE),
                                  lw=1.5, linestyle=(0, (5, 3)), zorder=2))
        for y in (cy - 0.45, cy, cy + 0.45):
            _arrow(cv, (cx + 0.15, y), (cx + 2.0, y), d.BLUE, 1.6)
            _arrow(cv, (cx - 0.15, y), (cx - 2.0, y), d.BLUE, 1.6)
        cv.label((cx - 1.3, cy + 1.05), "$A$", SMALL, d.GRAPHITE)
        cv.label((cx + 1.3, cy + 1.05), "$A$", SMALL, d.GRAPHITE)
    elif mode in ("conductor", "cavity"):
        R = 1.5
        cv.ax.add_patch(Circle((cx, cy), R, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.6, zorder=2))
        pts = [(cx + (R - 0.2) * math.cos(a), cy + (R - 0.2) * math.sin(a))
               for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
        _signs(cv, pts, "+")
        if mode == "conductor":
            for k in range(8):
                a = 2 * math.pi * (k + 0.5) / 8
                _arrow(cv, (cx + (R + 0.05) * math.cos(a), cy + (R + 0.05) * math.sin(a)),
                       (cx + (R + 0.75) * math.cos(a), cy + (R + 0.75) * math.sin(a)), d.BLUE, 1.6)
            cv.label((cx, cy), inside or "$E = 0$", LABEL_PT)
        else:
            cv.ax.add_patch(Circle((cx, cy), 0.6, facecolor="white", edgecolor=c(d.INK), lw=1.4, zorder=3))
            _charge(cv, (cx, cy), "+", 0.2)
            _signs(cv, [(cx + 0.42 * math.cos(a), cy + 0.42 * math.sin(a))
                        for a in np.linspace(0, 2 * math.pi, 6, endpoint=False) + 0.5], "-")
            if charge:
                cv.label((cx + 0.95, cy + 0.0), charge, SMALL)
                _arrow(cv, (cx + 0.75, cy), (cx + 0.28, cy), d.GRAPHITE, 1.0)
            cv.label((cx - R - 0.55, cy + 0.0), "wall $-q$", SMALL, d.BLUE)
            cv.label((cx, cy + R + 0.3), "outer surface $+q$", SMALL, d.CARDINAL)
    elif mode == "pillbox":
        cv.ax.add_patch(Rectangle((0.3, 0.3), cx - 0.3, h - 0.6, facecolor=c(d.MIST), edgecolor="none", zorder=1))
        cv.line((cx, 0.3), (cx, h - 0.3), d.INK, 1.6)
        _signs(cv, [(cx - 0.18, 0.6 + i * (h - 1.2) / 5) for i in range(6)], "+")
        cv.ax.add_patch(Rectangle((cx - 0.8, cy - 0.6), 1.6, 1.2, facecolor="none", edgecolor=c(d.GRAPHITE),
                                  lw=1.5, linestyle=(0, (5, 3)), zorder=4))
        for y in (cy - 0.35, cy, cy + 0.35):
            _arrow(cv, (cx + 0.05, y), (cx + 1.9, y), d.BLUE, 1.6)
        cv.label((cx - 1.5, cy), inside or "$E = 0$", LABEL_PT)
        cv.label((cx + 2.2, cy + 0.0), "$\\vec{E}$", LABEL_PT, d.BLUE)
        cv.label((cx + 0.8, cy - 0.85), "$A$", SMALL, d.GRAPHITE)
        cv.label((cx - 1.5, cy - 0.85), "metal", SMALL, d.GRAPHITE)
    elif mode == "box":
        a = 1.0
        cv.ax.add_patch(Rectangle((cx - a, cy - a), 2 * a, 2 * a, facecolor="none", edgecolor=c(d.GRAPHITE),
                                  lw=1.5, linestyle=(0, (5, 3)), zorder=2))
        for x in (cx - 0.6, cx + 0.6):
            _arrow(cv, (x, cy - a - 0.7), (x, cy + a + 0.7), d.BLUE, 1.6)
        cv.label((cx - 0.6 - 0.3, cy + a + 0.55), "$\\vec{E}$", LABEL_PT, d.BLUE)
        for (x0, y0, x1, y1) in ((cx, cy + a, cx, cy + a + 0.6), (cx, cy - a, cx, cy - a - 0.6),
                                 (cx - a, cy, cx - a - 0.6, cy), (cx + a, cy, cx + a + 0.6, cy)):
            _arrow(cv, (x0, y0), (x1, y1), d.CARDINAL, 1.3)
        cv.label((cx + a + 0.6, cy + 0.3), "$\\hat{n}$", SMALL, d.CARDINAL)
        cv.label((cx + 0.3, cy + a + 0.5), "$\\hat{n}$", SMALL, d.CARDINAL)
    if outside:
        cv.label((w / 2, 0.25), outside, SMALL, d.GRAPHITE)
    return cv.save(stem)


def equip(box: d.Box, stem: Path, mode: str = "point", labels: list | None = None, left: str = "",
          right: str = "", radii: list | None = None) -> tuple[Path, Path]:
    """Equipotentials (dashed, blue) and field lines (grey). mode "point": a + charge with radial field lines and
    equipotential circles labelled labels (not to scale); "plates": a + plate (left) and a - plate (right) with
    vertical equipotential lines between, labelled labels, left and right naming the plates' potentials;
    "spheres": a large and a small charged metal sphere joined by a wire, charge crowded on the small one."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    cx, cy = w / 2, h / 2
    labels = labels or []
    if mode == "point":
        rmax = min(w, h) / 2 - 0.25
        if radii:  # in proportion, the largest drawn at rmax
            radii = [rmax * r / max(radii) for r in radii]
        else:
            n = max(len(labels), 3)
            radii = [0.55 + (rmax - 0.55) * i / (n - 1) for i in range(n)]
        for k in range(8):
            a = 2 * math.pi * (k + 0.5) / 8
            _arrow(cv, (cx + 0.3 * math.cos(a), cy + 0.3 * math.sin(a)),
                   (cx + rmax * math.cos(a), cy + rmax * math.sin(a)), d.GRAPHITE, 1.3)
        for i, r in enumerate(radii):
            cv.ax.add_patch(Circle((cx, cy), r, facecolor="none", edgecolor=c(d.BLUE), lw=1.4,
                                   linestyle=(0, (5, 3)), zorder=3))
            if i < len(labels):
                spot = [(cx, cy + r + 0.13, "center"), (cx + r + 0.04, cy, "left"), (cx, cy - r - 0.13, "center"),
                        (cx - r - 0.04, cy, "right")][i % 4]  # top, right, bottom, left: between field lines
                cv.ax.text(spot[0], spot[1], labels[i], fontsize=SMALL, color=c(d.BLUE), ha=spot[2], va="center",
                           zorder=8, bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0})
        _charge(cv, (cx, cy), "+", 0.24)
    elif mode == "plates":
        xl, xr, y0, y1 = cx - 1.8, cx + 1.8, 0.7, h - 0.9
        for x, sign in ((xl, "+"), (xr, "-")):
            cv.ax.add_patch(Rectangle((x - 0.08, y0), 0.16, y1 - y0, facecolor=c(_sign_colour(sign)),
                                      edgecolor="none", zorder=3))
        for i in range(4):
            y = y0 + 0.35 + i * (y1 - y0 - 0.7) / 3
            _arrow(cv, (xl + 0.15, y), (xr - 0.15, y), d.GRAPHITE, 1.2)
        n = len(labels)
        for i, text in enumerate(labels):
            x = xl + (xr - xl) * (i + 1) / (n + 1)
            cv.line((x, y0), (x, y1), d.BLUE, 1.4, dashed=True)
            cv.label((x, y1 + 0.3), text, SMALL, d.BLUE)
        cv.label((xl, y1 + 0.3), left, SMALL, d.CARDINAL)
        cv.label((xr, y1 + 0.3), right, SMALL, d.BLUE)
    elif mode == "spheres":
        x1, r1, x2, r2 = cx - 1.3, 1.0, cx + 1.7, 0.25
        cv.line((x1 + r1, cy), (x2 - r2, cy), d.INK, 1.6)
        _sphere(cv, (x1, cy), r1)
        _sphere(cv, (x2, cy), r2)
        _signs(cv, [(x1 + (r1 + 0.15) * math.cos(a), cy + (r1 + 0.15) * math.sin(a))
                    for a in np.linspace(0.5, 2 * math.pi - 0.5, 10)], "+")
        _signs(cv, [(x2 + (r2 + 0.14) * math.cos(a), cy + (r2 + 0.14) * math.sin(a))
                    for a in (math.pi / 3, 2 * math.pi / 3, 4 * math.pi / 3, 5 * math.pi / 3)], "+")
        cv.label((x1, cy - r1 - 0.45), left or "$R_1$", LABEL_PT)
        cv.label((x2, cy - r2 - 0.5), right or "$R_2$", LABEL_PT)
    return cv.save(stem)


def _cap_h(cv: Canvas, x: float, y: float, label: str = "", below: bool = False) -> None:
    """A capacitor on a horizontal wire at (x, y): two vertical plates; the wire must stop at x -/+ 0.09."""
    for dx in (-0.09, 0.09):
        cv.line((x + dx, y - 0.28), (x + dx, y + 0.28), d.INK, 2.4)
    if label:
        cv.label((x, y - 0.55 if below else y + 0.5), label, SMALL)


def _cap_v(cv: Canvas, x: float, y: float, label: str = "") -> None:
    """A capacitor on a vertical wire at (x, y): two horizontal plates; the wire must stop at y -/+ 0.09."""
    for dy in (-0.09, 0.09):
        cv.line((x - 0.28, y + dy), (x + 0.28, y + dy), d.INK, 2.4)
    if label:
        cv.label((x + 0.38, y), label, SMALL, ha="left")


def _ind_v(cv: Canvas, x: float, y: float, label: str = "") -> None:
    """An inductor (four loops) on a vertical wire at (x, y); the wire must stop at y -/+ 0.45; label on the right."""
    r = 0.1125
    for k in range(4):
        cv.ax.add_patch(Arc((x, y + 0.45 - r - 2 * r * k), 2 * r * 1.6, 2 * r, theta1=-90, theta2=90,
                            color=c(d.INK), lw=1.8, zorder=4))
    if label:
        cv.label((x + 0.45, y), label, SMALL, ha="left")


def _battery_v(cv: Canvas, x: float, y: float, label: str = "") -> None:
    """A battery on a vertical wire at (x, y): long (+) plate on top, short (-) plate below."""
    cv.line((x - 0.3, y + 0.09), (x + 0.3, y + 0.09), d.INK, 1.8)
    cv.line((x - 0.15, y - 0.09), (x + 0.15, y - 0.09), d.INK, 3.2)
    cv.ax.text(x + 0.42, y + 0.22, "+", fontsize=SMALL, color=c(d.INK), ha="center", va="center", zorder=7)
    cv.ax.text(x + 0.42, y - 0.22, MINUS, fontsize=SMALL, color=c(d.INK), ha="center", va="center", zorder=7)
    if label:
        cv.label((x - 0.4, y), label, SMALL, ha="right")


def _ac_v(cv: Canvas, x: float, y: float, label: str = "") -> None:
    """An ac source on a vertical wire at (x, y): a circle with one sine period inside; the wire must stop at
    y -/+ 0.35; label on the left."""
    cv.ax.add_patch(Circle((x, y), 0.35, fill=False, edgecolor=c(d.INK), lw=1.8, zorder=5))
    t = np.linspace(-0.22, 0.22, 40)
    cv.ax.plot(x + t, y + 0.12 * np.sin(t / 0.22 * math.pi), color=c(d.INK), lw=1.6, zorder=6)
    if label:
        cv.label((x - 0.5, y), label, SMALL, ha="right")


def _wire(cv: Canvas, pts) -> None:
    for a, b in zip(pts, pts[1:]):
        cv.line(a, b, d.INK, 1.4)


def caps(box: d.Box, stem: Path, mode: str = "series", labels: list | None = None,
         battery: str = "") -> tuple[Path, Path]:
    """Capacitor circuits with a battery on the left. mode "series": the labelled capacitors in a row on the top
    wire; "parallel": one capacitor in each vertical branch between the top and bottom wires; "network": the first
    capacitor on the top wire, then the other two in parallel branches; "dielectric": a charged capacitor (edge
    on) with a slab between its plates, induced charges on the slab's faces and a weaker field inside."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    labels = labels or []
    x0, x1, yb, yt = 1.3, w - 0.6, 0.5, h - 0.7
    ym = (yb + yt) / 2
    if mode not in ("dielectric", "polarized"):
        _battery_v(cv, x0, ym, battery)
        _wire(cv, [(x0, ym + 0.09), (x0, yt)])
        _wire(cv, [(x0, ym - 0.09), (x0, yb), (x1, yb)])
    if mode == "series":
        n = len(labels)
        xs = [x0 + (x1 - x0) * (i + 1) / (n + 1) for i in range(n)]
        stops = [x0] + [v for x in xs for v in (x - 0.09, x + 0.09)] + [x1]
        for a, b in zip(stops[::2], stops[1::2]):
            _wire(cv, [(a, yt), (b, yt)])
        _wire(cv, [(x1, yt), (x1, yb)])
        for x, text in zip(xs, labels):
            _cap_h(cv, x, yt, text, below=True)
    elif mode == "parallel":
        n = len(labels)
        xs = [x0 + (x1 - x0) * (i + 1) / n for i in range(n)]
        _wire(cv, [(x0, yt), (xs[-1], yt)])
        for x, text in zip(xs, labels):
            _wire(cv, [(x, yt), (x, ym + 0.09)])
            _wire(cv, [(x, ym - 0.09), (x, yb)])
            _cap_v(cv, x, ym, text)
    elif mode == "network":
        xa = x0 + (x1 - x0) * 0.33
        xn, xr = x0 + (x1 - x0) * 0.62, x1
        _wire(cv, [(x0, yt), (xa - 0.09, yt)])
        _wire(cv, [(xa + 0.09, yt), (xr, yt)])
        _cap_h(cv, xa, yt, labels[0] if labels else "", below=True)
        for x, text in zip((xn, xr), labels[1:3]):
            _wire(cv, [(x, yt), (x, ym + 0.09)])
            _wire(cv, [(x, ym - 0.09), (x, yb)])
            _cap_v(cv, x, ym, text)
        for x in (xn,):
            cv.ax.add_patch(Circle((x, yt), 0.05, color=c(d.INK), zorder=6))
            cv.ax.add_patch(Circle((x, yb), 0.05, color=c(d.INK), zorder=6))
    elif mode == "dielectric":
        xl, xr2, y0, y1 = w / 2 - 1.7, w / 2 + 1.7, 0.6, h - 0.8
        for x, sign in ((xl, "+"), (xr2, "-")):
            cv.ax.add_patch(Rectangle((x - 0.08, y0), 0.16, y1 - y0, facecolor=c(_sign_colour(sign)),
                                      edgecolor="none", zorder=3))
            _signs(cv, [(x + (-0.3 if sign == "+" else 0.3), y0 + 0.3 + i * (y1 - y0 - 0.6) / 4) for i in range(5)],
                   sign)
        sl, sr = xl + 0.55, xr2 - 0.55
        cv.ax.add_patch(Rectangle((sl, y0 + 0.1), sr - sl, y1 - y0 - 0.2, facecolor=c(d.MIST), edgecolor=c(d.INK),
                                  lw=1.2, zorder=2))
        _signs(cv, [(sl + 0.18, y0 + 0.4 + i * (y1 - y0 - 0.8) / 3) for i in range(4)], "-")
        _signs(cv, [(sr - 0.18, y0 + 0.4 + i * (y1 - y0 - 0.8) / 3) for i in range(4)], "+")
        for i in range(3):
            y = y0 + 0.55 + i * (y1 - y0 - 1.1) / 2
            _arrow(cv, (sl + 0.45, y), (sr - 0.45, y), d.GRAPHITE, 1.3)
        cv.label((w / 2, y1 + 0.35), labels[0] if labels else "dielectric", SMALL, d.GRAPHITE)
    elif mode == "polarized":
        xl, xr2, y0, y1 = w / 2 - 1.9, w / 2 + 1.9, 0.6, h - 0.8
        for x, sign in ((xl, "+"), (xr2, "-")):
            cv.ax.add_patch(Rectangle((x - 0.08, y0), 0.16, y1 - y0, facecolor=c(_sign_colour(sign)),
                                      edgecolor="none", zorder=3))
            _signs(cv, [(x + (-0.3 if sign == "+" else 0.3), y0 + 0.3 + i * (y1 - y0 - 0.6) / 4) for i in range(5)],
                   sign)
        sl, sr = xl + 0.95, xr2 - 0.95
        cv.ax.add_patch(Rectangle((sl, y0 + 0.1), sr - sl, y1 - y0 - 0.2, facecolor=c(d.MIST), edgecolor=c(d.INK),
                                  lw=1.2, zorder=2))
        rows = [y0 + 0.55 + i * (y1 - y0 - 1.5) / 3 for i in range(4)]
        for y in rows[1:]:
            for x in (sl + 0.6, sr - 0.6):
                cv.ax.add_patch(Ellipse((x, y), 0.5, 0.26, facecolor="white", edgecolor=c(d.INK), lw=1.0, zorder=4))
                for dx, sign in ((-0.13, "-"), (0.13, "+")):
                    cv.ax.text(x + dx, y, sign.replace("-", MINUS), fontsize=SMALL * 0.8, color=c(_sign_colour(sign)),
                               ha="center", va="center", zorder=5, fontweight="bold")
        _arrow(cv, (sl + 0.35, rows[0]), (sr - 0.35, rows[0]), d.INK, 1.3)
        if len(labels) > 2:
            cv.label((w / 2, rows[0] + 0.28), labels[2], SMALL)
        for gx in ((xl + sl) / 2, (sr + xr2) / 2):
            _arrow(cv, (gx - 0.3, (y0 + y1) / 2), (gx + 0.3, (y0 + y1) / 2), d.INK, 1.3)
        if len(labels) > 1:
            cv.label(((xl + sl) / 2, (y0 + y1) / 2 + 0.3), labels[1], SMALL)
        cv.label((w / 2, y1 + 0.35), labels[0] if labels else "dielectric", SMALL, d.GRAPHITE)
    return cv.save(stem)


def _res_v(cv: Canvas, x: float, y: float, label: str = "") -> None:
    """A resistor (zigzag) on a vertical wire at (x, y); the wire must stop at y -/+ 0.45."""
    ys = np.linspace(y + 0.45, y - 0.45, 9)
    xs = [x] + [x + (0.18 if i % 2 else -0.18) for i in range(1, 8)] + [x]
    for a, b in zip(zip(xs, ys), list(zip(xs, ys))[1:]):
        cv.line(a, b, d.INK, 1.8)
    if label:
        cv.label((x + 0.35, y), label, SMALL, ha="left")


def _res_h(cv: Canvas, x: float, y: float, label: str = "", hl: float = 0.45) -> None:
    """A resistor (zigzag) on a horizontal wire at (x, y); the wire must stop at x -/+ hl; label above."""
    xs = np.linspace(x - hl, x + hl, 9)
    ys = [y] + [y + (0.18 if i % 2 else -0.18) for i in range(1, 8)] + [y]
    for a, b in zip(zip(xs, ys), list(zip(xs, ys))[1:]):
        cv.line(a, b, d.INK, 1.8)
    if label:
        cv.label((x, y + 0.42), label, SMALL)


def _switch(cv: Canvas, x: float, y: float, label: str = "") -> None:
    """An open switch on a horizontal wire at (x, y); the wire must stop at x -/+ 0.3."""
    for dx in (-0.3, 0.3):
        cv.ax.add_patch(Circle((x + dx, y), 0.05, color=c(d.INK), zorder=6))
    cv.line((x - 0.3, y), (x + 0.25, y + 0.3), d.INK, 1.8)
    if label:
        cv.label((x, y + 0.55), label, SMALL)


def circuit(box: d.Box, stem: Path, mode: str = "resistor", labels: list | None = None,
            battery: str = "", current: str = "", element: str = "R") -> tuple[Path, Path]:
    """mode "resistor": a battery on the left and one resistor on the right, with the conventional current I
    (cardinal arrow) running clockwise along the top wire; labels = [resistor label, current label].
    mode "wire": a length of wire drawn as a cylinder, with its length L, end area A, the current I (cardinal)
    and drifting electrons moving the other way (blue); labels = [L label, A label, I label, drift label]."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    labels = labels or []
    if mode == "resistor":
        # labels[2], when given, draws the internal resistance r below the cell inside a dashed battery box.
        x0, x1, yb, yt = 1.3, w - 1.4, 0.5, h - 0.7
        ym = (yb + yt) / 2
        _wire(cv, [(x0, yt), (x1, yt), (x1, ym + 0.45)])
        _wire(cv, [(x1, ym - 0.45), (x1, yb), (x0, yb)])
        _res_v(cv, x1, ym, labels[0] if labels else "")
        if len(labels) > 2 and labels[2]:
            yc, yr = ym + 0.7, ym - 0.6
            _battery_v(cv, x0, yc, battery)
            _wire(cv, [(x0, yc + 0.09), (x0, yt)])
            _wire(cv, [(x0, yc - 0.09), (x0, yr + 0.45)])
            _wire(cv, [(x0, yr - 0.45), (x0, yb)])
            _res_v(cv, x0, yr, labels[2])
            yt_box, yb_box = yc + 0.55, yr - 0.7
            cv.ax.add_patch(Rectangle((x0 - 0.9, yb_box), 1.75, yt_box - yb_box, fill=False, edgecolor=c(d.GRAPHITE),
                                      lw=1.0, ls=(0, (4, 3)), zorder=2))
            for y in (yt_box, yb_box):
                cv.ax.add_patch(Circle((x0, y), 0.07, facecolor="white", edgecolor=c(d.INK), lw=1.4, zorder=6))
        else:
            _battery_v(cv, x0, ym, battery)
            _wire(cv, [(x0, ym + 0.09), (x0, yt)])
            _wire(cv, [(x0, ym - 0.09), (x0, yb)])
        xa = (x0 + x1) / 2
        _arrow(cv, (xa - 0.5, yt + 0.25), (xa + 0.5, yt + 0.25), d.CARDINAL, 2.0)
        if len(labels) > 1:
            cv.label((xa, yt + 0.52), labels[1], SMALL, d.CARDINAL)
    elif mode in ("chain", "bank", "combo"):
        # "chain": resistors in a row on the top wire; "bank": one resistor per vertical branch; "combo": the first
        # resistor on the top wire, the other two in parallel branches.
        x0, x1, yb, yt = 1.3, w - 0.9, 0.5, h - 0.7
        ym = (yb + yt) / 2
        _battery_v(cv, x0, ym, battery)
        _wire(cv, [(x0, ym + 0.09), (x0, yt)])
        _wire(cv, [(x0, ym - 0.09), (x0, yb)])
        if mode == "chain":
            n = len(labels)
            xs = [x0 + (x1 - x0) * (i + 1) / (n + 1) for i in range(n)]
            hl = min(0.45, 0.3 * (x1 - x0) / (n + 1))
            stops = [x0] + [v for x in xs for v in (x - hl, x + hl)] + [x1]
            for a, b in zip(stops[::2], stops[1::2]):
                _wire(cv, [(a, yt), (b, yt)])
            _wire(cv, [(x1, yt), (x1, yb), (x0, yb)])
            for x, text in zip(xs, labels):
                _res_h(cv, x, yt, text, hl)
            if current:
                xa = (x0 + x1) / 2
                _arrow(cv, (xa + 0.5, yb + 0.3), (xa - 0.5, yb + 0.3), d.CARDINAL, 2.0)
                cv.label((xa, yb + 0.58), current, SMALL, d.CARDINAL)
        else:
            branch = labels if mode == "bank" else labels[1:3]
            n = len(branch)
            xa = x0 + (x1 - x0) * 0.3
            xs = ([x0 + (x1 - x0) * (i + 1) / n for i in range(n)] if mode == "bank"
                  else [x0 + (x1 - x0) * 0.62, x1])
            if mode == "combo":
                _wire(cv, [(x0, yt), (xa - 0.45, yt)])
                _wire(cv, [(xa + 0.45, yt), (xs[-1], yt)])
                _res_h(cv, xa, yt, labels[0] if labels else "")
            else:
                _wire(cv, [(x0, yt), (xs[-1], yt)])
            _wire(cv, [(x0, yb), (xs[-1], yb)])
            for x, text in zip(xs, branch):
                _wire(cv, [(x, yt), (x, ym + 0.45)])
                _wire(cv, [(x, ym - 0.45), (x, yb)])
                _res_v(cv, x, ym, text)
            for x in xs[:-1]:
                cv.ax.add_patch(Circle((x, yt), 0.05, color=c(d.INK), zorder=6))
                cv.ax.add_patch(Circle((x, yb), 0.05, color=c(d.INK), zorder=6))
    elif mode == "twoloop":
        # labels = [eps1, R1, R3, R2, eps2, I1, I3, I2]; batteries on the outer verticals, R1 and R2 on the top wire,
        # R3 in the middle branch; the currents are drawn upward in the outer branches and downward in the middle.
        lb = (labels + [""] * 8)[:8]
        x0, xm, x1, yb, yt = 1.2, w / 2, w - 1.2, 0.5, h - 0.7
        ym = (yb + yt) / 2
        _battery_v(cv, x0, ym, lb[0])
        _battery_v(cv, x1, ym, "")
        cv.label((x1 + 0.4, ym), lb[4], SMALL, ha="left")
        for x in (x0, x1):
            _wire(cv, [(x, ym + 0.09), (x, yt)])
            _wire(cv, [(x, ym - 0.09), (x, yb)])
        _wire(cv, [(x0, yb), (x1, yb)])
        for xa, xb, text in ((x0, xm, lb[1]), (xm, x1, lb[3])):
            xc = (xa + xb) / 2
            _wire(cv, [(xa, yt), (xc - 0.45, yt)])
            _wire(cv, [(xc + 0.45, yt), (xb, yt)])
            xs = np.linspace(xc - 0.45, xc + 0.45, 9)
            ys = [yt] + [yt + (0.18 if i % 2 else -0.18) for i in range(1, 8)] + [yt]
            for a, b in zip(zip(xs, ys), list(zip(xs, ys))[1:]):
                cv.line(a, b, d.INK, 1.8)
            cv.label((xc, yt + 0.42), text, SMALL)
        _wire(cv, [(xm, yt), (xm, ym + 0.45)])
        _wire(cv, [(xm, ym - 0.45), (xm, yb)])
        _res_v(cv, xm, ym, lb[2])
        for x in (xm,):
            cv.ax.add_patch(Circle((x, yt), 0.05, color=c(d.INK), zorder=6))
            cv.ax.add_patch(Circle((x, yb), 0.05, color=c(d.INK), zorder=6))
        for x, up, text in ((x0 + 0.35, True, lb[5]), (xm - 0.35, False, lb[6]), (x1 - 0.35, True, lb[7])):
            y_a, y_b = (ym - 1.0, ym - 0.4) if up else (ym - 0.4, ym - 1.0)
            _arrow(cv, (x, y_a), (x, y_b), d.CARDINAL, 1.8)
            cv.label((x, ym - 1.25), text, SMALL, d.CARDINAL)
    elif mode == "oneloop":
        # labels = [eps2, R1, eps1, R2, R3, I]: eps2 on the left, R1 on top, eps1 on the right (+ on top), R2 and R3
        # on the bottom; the current I runs clockwise.
        lb = (labels + [""] * 6)[:6]
        x0, x1, yb, yt = 1.3, w - 1.3, 0.7, h - 0.7
        ym = (yb + yt) / 2
        _battery_v(cv, x0, ym, lb[0])
        _battery_v(cv, x1, ym, "")
        cv.label((x1 + 0.6, ym), lb[2], SMALL, ha="left")
        xm = (x0 + x1) / 2
        xa, xb = x0 + (x1 - x0) / 3, x0 + 2 * (x1 - x0) / 3
        _wire(cv, [(x0, ym + 0.09), (x0, yt), (xm - 0.45, yt)])
        _wire(cv, [(xm + 0.45, yt), (x1, yt), (x1, ym + 0.09)])
        _wire(cv, [(x1, ym - 0.09), (x1, yb), (xb + 0.45, yb)])
        _wire(cv, [(xb - 0.45, yb), (xa + 0.45, yb)])
        _wire(cv, [(xa - 0.45, yb), (x0, yb), (x0, ym - 0.09)])
        _res_h(cv, xm, yt, lb[1])
        for x, text in ((xb, lb[3]), (xa, lb[4])):
            _res_h(cv, x, yb, "")
            cv.label((x, yb - 0.42), text, SMALL)
        cv.ax.add_patch(FancyArrowPatch((xm - 0.9, ym + 0.5), (xm + 0.9, ym + 0.5), connectionstyle="arc3,rad=-0.5",
                                        arrowstyle=HEAD, mutation_scale=1, color=c(d.CARDINAL), lw=2.0, zorder=5))
        cv.label((xm, ym - 0.1), lb[5], SMALL, d.CARDINAL)
    elif mode in ("rl", "lc", "rlc"):
        # "rl": a battery, an open switch S and R on the top wire, L on the right; labels = [S, R, L]. "lc": a
        # charged C on the left, the switch on the top wire, L on the right; labels = [S, C, L]. "rlc": as "lc" with R
        # on the top wire; labels = [S, R, C, L].
        lb = (labels + [""] * 4)[:4]
        x0, x1, yb, yt = 1.3, w - 1.6, 0.6, h - 0.8
        ym = (yb + yt) / 2
        xs, xr = x0 + (x1 - x0) * 0.3, x0 + (x1 - x0) * 0.68
        if mode == "lc":
            _wire(cv, [(x0, yt), (xs - 0.3, yt)])
            _wire(cv, [(xs + 0.3, yt), (x1, yt)])
        else:
            _wire(cv, [(x0, yt), (xs - 0.3, yt)])
            _wire(cv, [(xs + 0.3, yt), (xr - 0.45, yt)])
            _wire(cv, [(xr + 0.45, yt), (x1, yt)])
            _res_h(cv, xr, yt, lb[1])
        _switch(cv, xs, yt, lb[0])
        _ind_v(cv, x1, ym, lb[2] if mode == "rl" else lb[3] if mode == "rlc" else lb[2])
        _wire(cv, [(x1, yt), (x1, ym + 0.45)])
        _wire(cv, [(x1, ym - 0.45), (x1, yb), (x0, yb)])
        if mode == "rl":
            _battery_v(cv, x0, ym, battery)
            _wire(cv, [(x0, ym + 0.09), (x0, yt)])
            _wire(cv, [(x0, ym - 0.09), (x0, yb)])
        else:
            _cap_v(cv, x0, ym, "")
            cv.label((x0 - 0.38, ym), lb[2] if mode == "rlc" else lb[1], SMALL, ha="right")
            cv.ax.text(x0 + 0.42, ym + 0.25, "+", fontsize=SMALL, color=c(d.INK), ha="center", va="center")
            cv.ax.text(x0 + 0.42, ym - 0.25, MINUS, fontsize=SMALL, color=c(d.INK), ha="center", va="center")
            _wire(cv, [(x0, ym + 0.09), (x0, yt)])
            _wire(cv, [(x0, ym - 0.09), (x0, yb)])
    elif mode in ("ac1", "acrlc"):
        # "ac1": an ac source (label = battery) on the left and one element on the right, element "R", "C" or "L";
        # labels = [element label]. "acrlc": the source, then R and C on the top wire and L on the right;
        # labels = [R, C, L].
        lb = (labels + [""] * 3)[:3]
        x0, x1, yb, yt = 1.3, w - 1.6, 0.6, h - 0.8
        ym = (yb + yt) / 2
        _ac_v(cv, x0, ym, battery)
        _wire(cv, [(x0, ym + 0.35), (x0, yt)])
        _wire(cv, [(x0, ym - 0.35), (x0, yb), (x1, yb)])
        kind = element if mode == "ac1" else "L"
        right = lb[0] if mode == "ac1" else lb[2]
        gap = {"R": 0.45, "L": 0.45, "C": 0.09}[kind]
        _wire(cv, [(x1, yb), (x1, ym - gap)])
        if mode == "ac1":
            _wire(cv, [(x0, yt), (x1, yt), (x1, ym + gap)])
        else:
            xr, xc = x0 + (x1 - x0) * 0.35, x0 + (x1 - x0) * 0.72
            _wire(cv, [(x0, yt), (xr - 0.45, yt)])
            _wire(cv, [(xr + 0.45, yt), (xc - 0.09, yt)])
            _wire(cv, [(xc + 0.09, yt), (x1, yt), (x1, ym + gap)])
            _res_h(cv, xr, yt, lb[0])
            _cap_h(cv, xc, yt, lb[1])
        if kind == "R":
            _res_v(cv, x1, ym, right)
        elif kind == "C":
            _cap_v(cv, x1, ym, right)
        else:
            _ind_v(cv, x1, ym, right)
    elif mode in ("rc", "rcdis"):
        # "rc": a battery, an open switch S and R on the top wire, C on the right. "rcdis": a charged C on the left,
        # the switch and R on the top wire, nothing else; labels = [S, R, C].
        lb = (labels + [""] * 3)[:3]
        x0, x1, yb, yt = 1.3, w - 1.6, 0.6, h - 0.8
        ym = (yb + yt) / 2
        xs, xr = x0 + (x1 - x0) * 0.3, x0 + (x1 - x0) * 0.68
        _wire(cv, [(x0, yt), (xs - 0.3, yt)])
        _wire(cv, [(xs + 0.3, yt), (xr - 0.45, yt)])
        _wire(cv, [(xr + 0.45, yt), (x1, yt)])
        _switch(cv, xs, yt, lb[0])
        _res_h(cv, xr, yt, lb[1])
        if mode == "rc":
            _battery_v(cv, x0, ym, battery)
            _wire(cv, [(x0, ym + 0.09), (x0, yt)])
            _wire(cv, [(x0, ym - 0.09), (x0, yb)])
            _cap_v(cv, x1, ym, lb[2])
            _wire(cv, [(x1, yt), (x1, ym + 0.09)])
            _wire(cv, [(x1, ym - 0.09), (x1, yb), (x0, yb)])
        else:
            _cap_v(cv, x0, ym, "")
            cv.label((x0 - 0.38, ym), lb[2], SMALL, ha="right")
            cv.ax.text(x0 + 0.42, ym + 0.25, "+", fontsize=SMALL, color=c(d.INK), ha="center", va="center")
            cv.ax.text(x0 + 0.42, ym - 0.25, MINUS, fontsize=SMALL, color=c(d.INK), ha="center", va="center")
            _wire(cv, [(x0, ym + 0.09), (x0, yt)])
            _wire(cv, [(x0, ym - 0.09), (x0, yb), (x1, yb), (x1, yt)])
    elif mode == "divider":
        # A battery and two resistors in series on the right, with a voltmeter V across the lower one;
        # labels = [upper R, lower R].
        lb = (labels + [""] * 2)[:2]
        x0, x1, yb, yt = 1.3, w - 2.2, 0.5, h - 0.7
        ym = (yb + yt) / 2
        yu, yl = ym + 0.9, ym - 0.9
        _battery_v(cv, x0, ym, battery)
        _wire(cv, [(x0, ym + 0.09), (x0, yt), (x1, yt), (x1, yu + 0.45)])
        _wire(cv, [(x1, yu - 0.45), (x1, yl + 0.45)])
        _wire(cv, [(x1, yl - 0.45), (x1, yb), (x0, yb), (x0, ym - 0.09)])
        _res_v(cv, x1, yu, "")
        _res_v(cv, x1, yl, "")
        cv.label((x1 - 0.35, yu), lb[0], SMALL, ha="right")
        cv.label((x1 - 0.35, yl), lb[1], SMALL, ha="right")
        xv = x1 + 1.1
        _wire(cv, [(x1, ym), (xv, ym), (xv, yl + 0.3)])
        _wire(cv, [(xv, yl - 0.3), (xv, yl - 0.75), (x1, yl - 0.75)])
        cv.ax.add_patch(Circle((xv, yl), 0.3, facecolor="white", edgecolor=c(d.INK), lw=1.5, zorder=5))
        cv.ax.text(xv, yl, "V", fontsize=LABEL_PT, color=c(d.INK), ha="center", va="center", zorder=6)
        for y in (ym, yl - 0.75):
            cv.ax.add_patch(Circle((x1, y), 0.05, color=c(d.INK), zorder=6))
    elif mode == "meters":
        # A battery, an ammeter A in series on the top wire and a voltmeter V across the resistor (labels[0]).
        x0, x1, yb, yt = 1.3, w - 2.2, 0.5, h - 0.7
        ym = (yb + yt) / 2
        xa = (x0 + x1) / 2
        _battery_v(cv, x0, ym, battery)
        _wire(cv, [(x0, ym + 0.09), (x0, yt), (xa - 0.3, yt)])
        _wire(cv, [(xa + 0.3, yt), (x1, yt), (x1, ym + 0.45)])
        _wire(cv, [(x1, ym - 0.45), (x1, yb), (x0, yb), (x0, ym - 0.09)])
        _res_v(cv, x1, ym, "")
        cv.label((x1 - 0.35, ym), labels[0] if labels else "", SMALL, ha="right")
        xv = x1 + 1.1
        _wire(cv, [(x1, ym + 0.9), (xv, ym + 0.9), (xv, ym + 0.3)])
        _wire(cv, [(xv, ym - 0.3), (xv, ym - 0.9), (x1, ym - 0.9)])
        for (x, y), text in (((xa, yt), "A"), ((xv, ym), "V")):
            cv.ax.add_patch(Circle((x, y), 0.3, facecolor="white", edgecolor=c(d.INK), lw=1.5, zorder=5))
            cv.ax.text(x, y, text, fontsize=LABEL_PT, color=c(d.INK), ha="center", va="center", zorder=6)
        for y in (ym + 0.9, ym - 0.9):
            cv.ax.add_patch(Circle((x1, y), 0.05, color=c(d.INK), zorder=6))
    elif mode == "wire":
        xl, xr, yc, r = 1.0, w - 1.0, h / 2 - 0.1, 0.7
        cv.ax.add_patch(Rectangle((xl, yc - r), xr - xl, 2 * r, facecolor=c(d.MIST), edgecolor="none", zorder=2))
        cv.line((xl, yc + r), (xr, yc + r), d.INK, 1.5)
        cv.line((xl, yc - r), (xr, yc - r), d.INK, 1.5)
        cv.ax.add_patch(Ellipse((xl, yc), 0.5, 2 * r, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
        cv.ax.add_patch(Ellipse((xr, yc), 0.5, 2 * r, facecolor="white", edgecolor=c(d.INK), lw=1.5, zorder=3))
        for i, x in enumerate(np.linspace(xl + 0.9, xr - 1.1, 4)):
            y = yc + (0.3 if i % 2 else -0.3)
            cv.ax.add_patch(Circle((x, y), 0.1, color=c(d.BLUE), zorder=5))
            _arrow(cv, (x - 0.15, y), (x - 0.65, y), d.BLUE, 1.3)
        _arrow(cv, (xr - 1.6, yc + r + 0.35), (xr - 0.6, yc + r + 0.35), d.CARDINAL, 2.0)
        if len(labels) > 2:
            cv.label((xr - 1.1, yc + r + 0.62), labels[2], SMALL, d.CARDINAL)
        if len(labels) > 3:
            cv.label((xl + 1.4, yc - r - 0.3), labels[3], SMALL, d.BLUE)
        if labels and labels[0]:
            _arrow(cv, (xl, yc - r - 0.7), (xr, yc - r - 0.7), d.INK, 1.0, BOTH)
            cv.label(((xl + xr) / 2, yc - r - 0.95), labels[0], SMALL)
        if len(labels) > 1:
            cv.label((xr + 0.4, yc), labels[1], SMALL, ha="left")
    return cv.save(stem)


def _cross(cv: Canvas, x: float, y: float, s: float = 0.09, colour: str = d.STEEL, lw: float = 1.1) -> None:
    """A field-into-the-page mark (x)."""
    cv.line((x - s, y - s), (x + s, y + s), colour, lw, z=1)
    cv.line((x - s, y + s), (x + s, y - s), colour, lw, z=1)


def _xgrid(cv: Canvas, x0: float, x1: float, y0: float, y1: float, step: float = 0.6) -> None:
    for x in np.arange(x0, x1 + 1e-6, step):
        for y in np.arange(y0, y1 + 1e-6, step):
            _cross(cv, x, y)


def _in_out(cv: Canvas, x: float, y: float, out: bool, r: float = 0.16) -> None:
    """A current or vector out of the page (dot in a circle) or into it (cross in a circle)."""
    cv.ax.add_patch(Circle((x, y), r, facecolor="white", edgecolor=c(d.INK), lw=1.5, zorder=6))
    if out:
        cv.ax.add_patch(Circle((x, y), r * 0.3, color=c(d.INK), zorder=7))
    else:
        s = r * 0.62
        cv.line((x - s, y - s), (x + s, y + s), d.INK, 1.5, z=7)
        cv.line((x - s, y + s), (x + s, y - s), d.INK, 1.5, z=7)


def magnet(box: d.Box, stem: Path, mode: str = "bar", labels: list | None = None) -> tuple[Path, Path]:
    """Magnetic-field pictures (chapter 11). "bar": a bar magnet (N right) and its field lines, traced as the field of
    two poles at its ends. "rhr": v along x and B at an angle, with F out of the page; labels = [v, B, angle, F].
    "circle": a positive charge on a circle in a field into the page; labels = [B, v, F, r]. "wire": a wire with
    current I to the right in a field into the page and the force up; labels = [B, I, F]. "loop": a current loop
    seen edge-on in a field to the right, its moment at an angle and the forces on its two sides; labels = [B, mu,
    angle, F]. "hall": a strip carrying I to the right in a field into the page, electrons pushed to the top edge;
    labels = [B, I, v_d, V_H]. "spectro": two ions entering a field into the page and landing at different radii;
    labels = [B, v, m1, m2]. "cyclotron": two dees, a gap and the spiral path; labels = [B, dee]."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    lb = (labels or []) + [""] * 6
    if mode == "bar":
        cx, cy, half, thick = w / 2, h / 2, 1.1, 0.32
        qs = [[cx + half - 0.2, cy, 1.0], [cx - half + 0.2, cy, -1.0]]
        lim = [0.15, w - 0.15, 0.15, h - 0.15]
        for a in np.radians([-150, -120, -95, -70, -40, -15, 15, 40, 70, 95, 120, 150, 0]):
            p0 = np.array([qs[0][0] + 0.12 * math.cos(a), qs[0][1] + 0.12 * math.sin(a)])
            path = _trace(p0, qs, 1.0, lim, 0.12)
            cv.ax.plot(path[:, 0], path[:, 1], color=c(d.GRAPHITE), lw=1.3, zorder=3)
            outside = [i for i, (px, py) in enumerate(path) if abs(px - cx) > half + 0.25 or abs(py - cy) > thick + 0.25]
            if len(outside) > 10:
                seg = path[outside[0]:outside[-1] + 1]
                lens = np.cumsum(np.r_[0, np.hypot(*np.diff(seg, axis=0).T)])
                j = int(np.searchsorted(lens, lens[-1] / 2))
                j = min(max(j, 1), len(seg) - 1)
                _arrow(cv, tuple(seg[j - 1]), tuple(seg[j]), d.GRAPHITE, 1.3, "-|>,head_length=8,head_width=3.2", 4)
        for a in np.radians([180, 160, 200]):
            p0 = np.array([qs[1][0] + 0.12 * math.cos(a), qs[1][1] + 0.12 * math.sin(a)])
            path = _trace(p0, qs, -1.0, lim, 0.12)
            cv.ax.plot(path[:, 0], path[:, 1], color=c(d.GRAPHITE), lw=1.3, zorder=3)
            j = min(len(path) - 1, 40)
            if j > 1:
                _arrow(cv, tuple(path[j]), tuple(path[j - 1]), d.GRAPHITE, 1.3, "-|>,head_length=8,head_width=3.2", 4)
        cv.ax.add_patch(Rectangle((cx, cy - thick), half, 2 * thick, facecolor=c(d.CARDINAL), edgecolor=c(d.INK),
                                  lw=1.5, zorder=6))
        cv.ax.add_patch(Rectangle((cx - half, cy - thick), half, 2 * thick, facecolor=c(d.MIST), edgecolor=c(d.INK),
                                  lw=1.5, zorder=6))
        cv.ax.text(cx + half / 2, cy, "N", fontsize=LABEL_PT, color="white", ha="center", va="center", zorder=7)
        cv.ax.text(cx - half / 2, cy, "S", fontsize=LABEL_PT, color=c(d.INK), ha="center", va="center", zorder=7)
    elif mode == "rhr":
        x0, y0, L, ang = 1.4, 1.2, 3.0, 40.0
        cv.ax.add_patch(Circle((x0, y0), 0.12, color=c(d.CARDINAL), zorder=7))
        _arrow(cv, (x0, y0), (x0 + L, y0), d.INK, 2.4)
        cv.label((x0 + L + 0.2, y0), lb[0], LABEL_PT, ha="left")
        bx, by = x0 + L * math.cos(math.radians(ang)), y0 + L * math.sin(math.radians(ang))
        _arrow(cv, (x0, y0), (bx, by), d.BLUE, 2.4)
        cv.label((bx + 0.15, by + 0.15), lb[1], LABEL_PT, d.BLUE, ha="left")
        cv.angle((x0, y0), 0, ang, lb[2])
        _in_out(cv, x0, y0 + 1.9, True, 0.2)
        cv.label((x0 + 0.35, y0 + 1.9), lb[3], LABEL_PT, d.CARDINAL, ha="left")
    elif mode == "circle":
        _xgrid(cv, 0.4, w - 0.4, 0.4, h - 0.4)
        cx, cy, r = w / 2, h / 2 - 0.1, min(w, h) / 2 - 0.9
        cv.ax.add_patch(Circle((cx, cy), r, fill=False, edgecolor=c(d.GRAPHITE), lw=1.5, ls=(0, (4, 3)), zorder=3))
        px, py = cx, cy + r
        cv.ax.add_patch(Circle((px, py), 0.13, color=c(d.CARDINAL), zorder=7))
        cv.ax.text(px, py, "+", fontsize=SMALL, color="white", ha="center", va="center", zorder=8)
        _arrow(cv, (px - 0.2, py), (px - 1.3, py), d.INK, 2.2)
        cv.label((px - 1.5, py + 0.25), lb[1], LABEL_PT, ha="right")
        _arrow(cv, (px, py - 0.2), (px, py - 1.1), d.CARDINAL, 2.2)
        cv.label((px + 0.2, py - 0.8), lb[2], LABEL_PT, d.CARDINAL, ha="left")
        cv.line((cx, cy), (cx + r * math.cos(math.radians(-30)), cy + r * math.sin(math.radians(-30))), d.INK, 1.2)
        cv.label((cx + 0.55 * r, cy - 0.05 * r), lb[3], LABEL_PT, ha="left")
        cv.label((0.45, h - 0.2), lb[0], LABEL_PT, d.BLUE, ha="left", va="top")
    elif mode == "wire":
        _xgrid(cv, 0.4, w - 0.4, 0.4, h - 0.4)
        y = h / 2 - 0.3
        cv.line((0.2, y), (w - 0.2, y), d.INK, 4.0, z=5)
        _arrow(cv, (w / 2 + 0.6, y - 0.4), (w / 2 + 1.8, y - 0.4), d.INK, 2.2)
        cv.label((w / 2 + 1.2, y - 0.7), lb[1], LABEL_PT)
        _arrow(cv, (w / 2, y + 0.1), (w / 2, y + 1.5), d.CARDINAL, 2.6)
        cv.label((w / 2 + 0.2, y + 1.3), lb[2], LABEL_PT, d.CARDINAL, ha="left")
        cv.label((0.45, h - 0.2), lb[0], LABEL_PT, d.BLUE, ha="left", va="top")
    elif mode == "loop":
        for yy in np.linspace(0.5, h - 0.5, 5):
            _arrow(cv, (0.3, yy), (w - 0.3, yy), d.STEEL, 1.0, z=1)
        cv.label((w - 0.35, h - 0.25), lb[0], LABEL_PT, d.BLUE, ha="right", va="top")
        cx, cy, a, th = w / 2, h / 2, 2.4, 35.0
        t = math.radians(th)
        u = (-math.sin(t), math.cos(t))
        e1 = (cx + a / 2 * u[0], cy + a / 2 * u[1])
        e2 = (cx - a / 2 * u[0], cy - a / 2 * u[1])
        cv.line(e1, e2, d.INK, 3.0, z=5)
        _in_out(cv, *e1, True)
        _in_out(cv, *e2, False)
        mx, my = cx + 1.6 * math.cos(t), cy + 1.6 * math.sin(t)
        _arrow(cv, (cx, cy), (mx, my), d.BLUE, 2.4, z=6)
        cv.label((mx + 0.15, my + 0.1), lb[1], LABEL_PT, d.BLUE, ha="left")
        cv.line((cx, cy), (cx + 1.3, cy), d.GRAPHITE, 1.0, dashed=True, z=4)
        cv.angle((cx, cy), 0, th, lb[2])
        _arrow(cv, (e1[0], e1[1] + 0.2), (e1[0], e1[1] + 1.0), d.CARDINAL, 2.4, z=6)
        cv.label((e1[0] - 0.2, e1[1] + 0.8), lb[3], LABEL_PT, d.CARDINAL, ha="right")
        _arrow(cv, (e2[0], e2[1] - 0.2), (e2[0], e2[1] - 1.0), d.CARDINAL, 2.4, z=6)
        cv.label((e2[0] + 0.2, e2[1] - 0.8), lb[3], LABEL_PT, d.CARDINAL, ha="left")
    elif mode == "hall":
        _xgrid(cv, 0.4, w - 0.4, 0.4, h - 0.4)
        x0, x1, y0, y1 = 0.8, w - 1.3, h / 2 - 0.8, h / 2 + 0.8
        cv.ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5,
                                  zorder=3))
        _arrow(cv, (x0 + 0.3, y1 + 0.35), (x0 + 1.5, y1 + 0.35), d.CARDINAL, 2.2)
        cv.label((x0 + 1.7, y1 + 0.35), lb[1], LABEL_PT, d.CARDINAL, ha="left")
        for i, x in enumerate(np.linspace(x0 + 0.7, x1 - 0.7, 3)):
            yy = (y0 + y1) / 2 - 0.15
            cv.ax.add_patch(Circle((x, yy), 0.1, color=c(d.BLUE), zorder=5))
            cv.ax.add_patch(FancyArrowPatch((x - 0.15, yy), (x - 0.8, yy + 0.45), connectionstyle="arc3,rad=-0.3",
                                            arrowstyle="-|>,head_length=7,head_width=2.5", mutation_scale=1,
                                            color=c(d.BLUE), lw=1.3, zorder=5))
        cv.label((x0 + 0.5, y0 + 0.3), lb[2], SMALL, d.BLUE, ha="left")
        for x in np.linspace(x0 + 0.4, x1 - 0.4, 6):
            cv.ax.text(x, y1 - 0.18, MINUS, fontsize=LABEL_PT, color=c(d.BLUE), ha="center", va="center", zorder=6)
            cv.ax.text(x, y0 + 0.02, "+", fontsize=SMALL, color=c(d.CARDINAL), ha="center", va="bottom", zorder=6)
        _arrow(cv, (x1 + 0.4, y0), (x1 + 0.4, y1), d.INK, 1.2, BOTH)
        cv.label((x1 + 0.6, (y0 + y1) / 2), lb[3], LABEL_PT, ha="left")
        cv.label((0.45, h - 0.2), lb[0], LABEL_PT, d.BLUE, ha="left", va="top")
    elif mode == "spectro":
        yb = 0.9
        cv.ax.add_patch(Rectangle((0.3, yb), w - 0.6, h - yb - 0.3, facecolor="none", edgecolor=c(d.STEEL), lw=1.0,
                                  zorder=1))
        _xgrid(cv, 0.6, w - 0.6, yb + 0.35, h - 0.6)
        cv.line((0.3, yb), (w - 0.3, yb), d.INK, 3.0, z=5)
        xin = w - 0.9
        _arrow(cv, (xin, 0.1), (xin, yb + 0.05), d.INK, 2.2)
        cv.label((xin + 0.15, 0.35), lb[1], LABEL_PT, ha="left")
        for r, colour, text in ((1.4, d.CARDINAL, lb[2]), (1.9, d.BLUE, lb[3])):
            r = min(r, (h - yb - 0.6))
            th = np.linspace(0, math.pi, 80)
            xs, ys = xin - r + r * np.cos(th), yb + r * np.sin(th)
            cv.ax.plot(xs, ys, color=c(colour), lw=2.0, zorder=4)
            cv.ax.add_patch(Circle((xin - 2 * r, yb), 0.08, color=c(colour), zorder=6))
            cv.label((xin - 2 * r, yb - 0.3), text, LABEL_PT, colour)
        cv.label((0.5, h - 0.4), lb[0], LABEL_PT, d.BLUE, ha="left", va="top")
    elif mode == "cyclotron":
        cx, cy, R, g = w / 2, h / 2, min(w, h) / 2 - 0.45, 0.3
        for side in (1, -1):
            th = np.linspace(-math.pi / 2, math.pi / 2, 60) if side > 0 else np.linspace(math.pi / 2, 1.5 * math.pi, 60)
            xs = cx + side * g / 2 + R * np.cos(th)
            ys = cy + R * np.sin(th)
            cv.ax.add_patch(plt_polygon(np.c_[xs, ys]))
        yc, r, side, pts = cy, 0.25, 1, []
        for k in range(7):
            th = np.linspace(math.pi / 2, -math.pi / 2, 40) if side > 0 else np.linspace(-math.pi / 2, -1.5 * math.pi, 40)
            xs = cx + side * g / 2 + r * np.cos(th)
            ys = yc + r * np.sin(th)
            pts += list(zip(xs, ys))
            r_next = r * 1.32
            end_y = ys[-1]
            yc = end_y + r_next if side > 0 else end_y - r_next
            r, side = r_next, -side
            if r > R - 0.2:
                break
        arr = np.array(pts)
        cv.ax.plot(arr[:, 0], arr[:, 1], color=c(d.CARDINAL), lw=1.6, zorder=4)
        _arrow(cv, tuple(arr[-2]), tuple(arr[-1]), d.CARDINAL, 1.6)
        cv.label((cx + g / 2 + R * 0.55, cy + R * 0.75), lb[1], SMALL, d.GRAPHITE)
        cv.label((cx - g / 2 - R * 0.55, cy + R * 0.75), lb[1], SMALL, d.GRAPHITE)
        cv.label((0.3, h - 0.2), lb[0], LABEL_PT, d.BLUE, ha="left", va="top")
    if mode in ("circle", "wire", "hall", "spectro"):
        for t in cv.ax.texts:
            if t.get_text() not in ("+", MINUS):
                t.set_bbox({"facecolor": "white", "edgecolor": "none", "pad": 1.0})
    return cv.save(stem)


def plt_polygon(xy: np.ndarray):
    from matplotlib.patches import Polygon
    return Polygon(xy, closed=True, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=2)


def _circ_arrow(cv: Canvas, cx: float, cy: float, r: float, deg: float, ccw: bool, colour: str = d.GRAPHITE) -> None:
    """A small arrowhead on a circle of radius r at angle deg, pointing counter-clockwise (ccw) or clockwise."""
    a = math.radians(deg)
    s = 0.12 / r * (1 if ccw else -1)
    p0 = (cx + r * math.cos(a - s), cy + r * math.sin(a - s))
    p1 = (cx + r * math.cos(a + s), cy + r * math.sin(a + s))
    _arrow(cv, p0, p1, colour, 1.4, "-|>,head_length=8,head_width=3.2", 4)


def _turn(cv: Canvas, x: float, y: float, wd: float, ht: float, lw: float) -> None:
    """One turn of a coil seen at a slant: the near (left) half solid, the far (right) half thin and dashed."""
    cv.ax.add_patch(Arc((x, y), wd, ht, theta1=90, theta2=270, color=c(d.INK), lw=lw, zorder=4))
    cv.ax.add_patch(Arc((x, y), wd, ht, theta1=-90, theta2=90, color=c(d.GRAPHITE), lw=lw * 0.6, ls=(0, (3, 2)),
                        zorder=3))


def sources(box: d.Box, stem: Path, mode: str = "wirefield", labels: list | None = None) -> tuple[Path, Path]:
    """Fields made by currents (chapter 12). "segment": a short current element and a point P, with r-hat and the
    angle theta; labels = [I dl, r, theta, P]. "wirefield": a wire carrying I out of the page, circular field lines
    (counter-clockwise) and B tangent at distance R; labels = [I, B, R]. "amperian": the same wire with a dashed
    circular path and dl along it; labels = [I, r, dl]. "pair": two parallel wires with currents in the same
    direction, the field of wire 1 at wire 2 and the attracting forces; labels = [I1, I2, r, F]. "ring": a loop seen
    in perspective, its axis and B at a point a distance y along it; labels = [I, R, y, B]. "solenoid": a row of
    turns with the uniform field inside; labels = [B, I]. "toroid": a ring-shaped coil with the field circling
    inside it; labels = [B, r]."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    lb = (labels or []) + [""] * 6
    if mode == "segment":
        x0, y0 = 1.3, h / 2 - 0.6
        cv.line((x0, y0 - 0.5), (x0, y0 + 0.5), d.CARDINAL, 5.0, z=5)
        _arrow(cv, (x0, y0 + 0.3), (x0, y0 + 0.9), d.CARDINAL, 2.2)
        cv.label((x0 - 0.2, y0 + 0.6), lb[0], LABEL_PT, d.CARDINAL, ha="right")
        px, py = w - 1.1, y0 + 1.6
        cv.line((x0, y0 - 1.6), (x0, y0 + 2.2), d.GRAPHITE, 1.0, dashed=True, z=2)
        cv.line((x0, y0), (px, py), d.INK, 1.3, z=3)
        cv.ax.add_patch(Circle((px, py), 0.08, color=c(d.INK), zorder=6))
        cv.label((px + 0.2, py), lb[3], LABEL_PT, ha="left")
        cv.label(((x0 + px) / 2 + 0.1, (y0 + py) / 2 - 0.25), lb[1], LABEL_PT, ha="left")
        ang = math.degrees(math.atan2(py - y0, px - x0))
        cv.angle((x0, y0), ang, 90, lb[2])
    elif mode in ("wirefield", "amperian"):
        cx, cy = w / 2 - 0.3, h / 2
        _in_out(cv, cx, cy, True, 0.2)
        cv.label((cx - 0.3, cy - 0.35), lb[0], LABEL_PT, ha="right")
        if mode == "wirefield":
            for r in (0.8, 1.4, 2.0):
                cv.ax.add_patch(Circle((cx, cy), r, fill=False, edgecolor=c(d.GRAPHITE), lw=1.3, zorder=3))
                _circ_arrow(cv, cx, cy, r, 135, True)
            r = 1.4
            cv.line((cx, cy), (cx + r, cy), d.INK, 1.0, dashed=True)
            cv.label((cx + r / 2, cy - 0.22), lb[2], LABEL_PT)
            _arrow(cv, (cx + r, cy), (cx + r, cy + 1.0), d.BLUE, 2.4, z=6)
            cv.label((cx + r + 0.2, cy + 0.8), lb[1], LABEL_PT, d.BLUE, ha="left")
        else:
            r = 1.6
            cv.ax.add_patch(Circle((cx, cy), r, fill=False, edgecolor=c(d.GRAPHITE), lw=1.5, ls=(0, (5, 3)),
                                   zorder=3))
            cv.line((cx, cy), (cx + r * 0.71, cy - r * 0.71), d.INK, 1.0)
            cv.label((cx + r * 0.45, cy - r * 0.2), lb[1], LABEL_PT, ha="left")
            _arrow(cv, (cx + r, cy - 0.1), (cx + r, cy + 0.9), d.BLUE, 2.4, z=6)
            cv.label((cx + r + 0.2, cy + 0.5), lb[2], LABEL_PT, d.BLUE, ha="left")
    elif mode == "pair":
        x1, x2, yb, yt = w / 2 - 1.0, w / 2 + 1.0, 0.4, h - 0.4
        for x, text in ((x1, lb[0]), (x2, lb[1])):
            cv.line((x, yb), (x, yt), d.INK, 3.5, z=5)
            _arrow(cv, (x, yt - 1.2), (x, yt - 0.4), d.CARDINAL, 2.2, z=6)
            cv.label((x - 0.2, yt - 0.7), text, LABEL_PT, d.CARDINAL, ha="right")
        for y in np.linspace(yb + 0.5, yt - 1.6, 4):
            _cross(cv, x2 + 0.35, y, 0.09, d.BLUE, 1.3)
        cv.label((x2 + 0.6, yb + 0.6), "$\\vec{B}_1$", LABEL_PT, d.BLUE, ha="left")
        ym = (yb + yt) / 2 - 0.4
        _arrow(cv, (x2, ym), (x2 - 0.8, ym), d.CARDINAL, 2.4, z=6)
        _arrow(cv, (x1, ym), (x1 + 0.8, ym), d.CARDINAL, 2.4, z=6)
        cv.label((w / 2, ym + 0.3), lb[3], LABEL_PT, d.CARDINAL)
        _arrow(cv, (x1, yb + 0.2), (x2, yb + 0.2), d.INK, 1.0, BOTH)
        cv.label((w / 2, yb + 0.45), lb[2], LABEL_PT)
    elif mode == "ring":
        cx, cy, R = 1.6, h / 2, 1.5
        cv.line((0.3, cy), (w - 0.3, cy), d.GRAPHITE, 1.0, dashed=True)
        _turn(cv, cx, cy, 0.9, 2 * R, 2.4)
        _arrow(cv, (cx - 0.35, cy + 0.75), (cx - 0.42, cy + 0.35), d.CARDINAL, 2.0, z=6)
        cv.label((cx - 0.6, cy + 0.65), lb[0], LABEL_PT, d.CARDINAL, ha="right")
        cv.line((cx, cy), (cx, cy + R), d.INK, 1.0)
        cv.label((cx + 0.15, cy + R / 2), lb[1], LABEL_PT, ha="left")
        px = w - 1.6
        cv.ax.add_patch(Circle((px, cy), 0.07, color=c(d.INK), zorder=6))
        _arrow(cv, (cx, cy - 0.45), (px, cy - 0.45), d.INK, 1.0, BOTH)
        cv.label(((cx + px) / 2, cy - 0.7), lb[2], LABEL_PT)
        _arrow(cv, (px, cy), (px + 1.0, cy), d.BLUE, 2.4, z=6)
        cv.label((px + 0.6, cy + 0.3), lb[3], LABEL_PT, d.BLUE)
    elif mode == "solenoid":
        x0, x1, cy, R = 0.9, w - 0.9, h / 2, 1.1
        for x in np.linspace(x0, x1, 11):
            _turn(cv, x, cy, 0.35, 2 * R, 1.6)
        for y in (cy - 0.5, cy, cy + 0.5):
            _arrow(cv, (x0 - 0.3, y), (x1 + 0.4, y), d.BLUE, 1.6, z=5)
        cv.label((x1 + 0.2, cy + 0.85), lb[0], LABEL_PT, d.BLUE, ha="left")
        # the near side of each turn carries the current downward when B points right (right-hand rule)
        _arrow(cv, (x0 - 0.17, cy + 0.9), (x0 - 0.17, cy + 0.2), d.CARDINAL, 2.2, z=6)
        cv.label((x0 - 0.35, cy + 0.6), lb[1], LABEL_PT, d.CARDINAL, ha="right")
    elif mode == "square":
        # Wires 1 (top left), 2 (bottom left) and 3 (bottom right) carry current into the page; P is the top-right
        # corner, with the field of each wire there (each circles its wire clockwise); labels = [a, P].
        x0, y0, a = 1.0, 0.9, min(w - 2.6, h - 1.8)
        corners = {"1": (x0, y0 + a), "2": (x0, y0), "3": (x0 + a, y0)}
        for name, (x, y) in corners.items():
            _in_out(cv, x, y, False, 0.2)
            cv.label((x - 0.3, y - 0.3), name, LABEL_PT, ha="right")
        px, py = x0 + a, y0 + a
        cv.ax.add_patch(Circle((px, py), 0.08, color=c(d.INK), zorder=6))
        cv.label((px + 0.2, py + 0.25), lb[1], LABEL_PT, ha="left")
        for p_, q_ in (((x0, y0), (x0 + a, y0)), ((x0, y0), (x0, y0 + a)), ((x0, y0 + a), (px, py)),
                       ((x0 + a, y0), (px, py))):
            cv.line(p_, q_, d.STEEL, 1.0, dashed=True, z=1)
        cv.label((x0 + a / 2, y0 - 0.3), lb[0], LABEL_PT)
        L = 1.0
        for (dx, dy), text in (((0, -1), "$\\vec{B}_1$"), ((1, 0), "$\\vec{B}_3$"),
                               ((0.7071, -0.7071), "$\\vec{B}_2$")):
            k = 0.75 if text.endswith("2}$") else 1.0
            _arrow(cv, (px, py), (px + L * k * dx, py + L * k * dy), d.BLUE, 2.2, z=6)
            cv.label((px + (L * k + 0.3) * dx, py + (L * k + 0.3) * dy), text, LABEL_PT, d.BLUE)
    elif mode == "toroid":
        cx, cy, ro, ri = w / 2, h / 2, min(w, h) / 2 - 0.3, min(w, h) / 2 - 1.1
        cv.ax.add_patch(Circle((cx, cy), ro, fill=False, edgecolor=c(d.INK), lw=1.5, zorder=3))
        cv.ax.add_patch(Circle((cx, cy), ri, fill=False, edgecolor=c(d.INK), lw=1.5, zorder=3))
        for k in range(24):
            a = 2 * math.pi * k / 24
            cv.line((cx + ri * math.cos(a), cy + ri * math.sin(a)), (cx + ro * math.cos(a), cy + ro * math.sin(a)),
                    d.STEEL, 1.2, z=2)
        rm = (ro + ri) / 2
        cv.ax.add_patch(Circle((cx, cy), rm, fill=False, edgecolor=c(d.BLUE), lw=1.6, ls=(0, (5, 3)), zorder=4))
        for deg in (45, 165, 285):
            _circ_arrow(cv, cx, cy, rm, deg, True, d.BLUE)
        cv.label((cx + rm * 0.75, cy + rm * 0.75), lb[0], LABEL_PT, d.BLUE, ha="left")
        # windings: current out of the page on the inner edge, into it on the outer edge (B counter-clockwise)
        for deg in (20, 200):
            a = math.radians(deg)
            _in_out(cv, cx + (ri - 0.05) * math.cos(a), cy + (ri - 0.05) * math.sin(a), True, 0.13)
            _in_out(cv, cx + (ro + 0.05) * math.cos(a), cy + (ro + 0.05) * math.sin(a), False, 0.13)
        cv.line((cx, cy), (cx - rm * 0.71, cy - rm * 0.71), d.INK, 1.0)
        cv.label((cx - rm * 0.25, cy - rm * 0.5), lb[1], LABEL_PT)
    return cv.save(stem)


def inductions(box: d.Box, stem: Path, mode: str = "rails", labels: list | None = None,
               away: bool = False) -> tuple[Path, Path]:
    """Induction pictures (chapter 13). "rails": a rod sliding right on two rails joined by a resistor, in a field
    into the page; the induced current runs up the rod (counter-clockwise); labels = [B, v, l, R, I]. "lenz": a bar
    magnet, N pole first, moving toward a loop, with the magnet's field B through the loop; the induced current
    makes a field pointing back at the magnet; labels = [v, I, B_ind, B] (empty I and B_ind leave them out, for a
    question). away=True: the magnet moves away and the induced current and field reverse. "generator": a rectangular coil between N and S pole faces, turning about a vertical
    axis; labels = [B, omega, coil]."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    lb = (labels or []) + [""] * 6
    if mode == "rails":
        x0, x1, yb, yt = 0.7, w - 0.4, 0.8, h - 0.8
        xr = x0 + 0.62 * (x1 - x0)
        # crosses fill the field, round the rod too (the emf arises there); a clear strip by the resistor and rod
        ym = (yb + yt) / 2
        clear = [(xr + 0.6, ym + 0.9), (xr + 0.6, ym + 0.6), (xr - 0.4, ym - 0.1), (xr + 0.5, ym - 0.6),
                 (xr - 0.25, ym - 0.4), (xr - 0.25, ym + 0.2)]  # labels and the I arrow stay readable
        for gx in np.arange(x0 + 0.55, x1 - 0.1 + 1e-6, 0.5):
            if abs(gx - xr) > 0.15 and abs(gx - xr - 0.35) > 0.12:
                for gy in np.arange(yb + 0.3, yt - 0.3 + 1e-6, 0.5):
                    if all(abs(gx - cx) > 0.3 or abs(gy - cy) > 0.3 for cx, cy in clear):
                        _cross(cv, gx, gy)
        cv.label((x1 - 0.1, yt + 0.35), lb[0] + " into page", LABEL_PT, d.BLUE, ha="right")
        cv.line((x0, yb), (x1, yb), d.INK, 2.6, z=4)
        cv.line((x0, yt), (x1, yt), d.INK, 2.6, z=4)
        ym = (yb + yt) / 2
        cv.line((x0, yb), (x0, ym - 0.45), d.INK, 2.0, z=4)
        cv.line((x0, ym + 0.45), (x0, yt), d.INK, 2.0, z=4)
        ys = np.linspace(ym + 0.45, ym - 0.45, 9)
        xs = [x0] + [x0 + (0.18 if i % 2 else -0.18) for i in range(1, 8)] + [x0]
        for a, b in zip(zip(xs, ys), list(zip(xs, ys))[1:]):
            cv.line(a, b, d.INK, 1.8, z=5)
        cv.label((x0 - 0.3, ym), lb[3], LABEL_PT, ha="right")
        cv.line((xr, yb - 0.15), (xr, yt + 0.15), d.CARDINAL, 4.5, z=6)
        _arrow(cv, (xr + 0.1, ym + 0.6), (xr + 1.0, ym + 0.6), d.INK, 2.4, z=7)
        cv.label((xr + 0.6, ym + 0.9), lb[1], LABEL_PT)
        _arrow(cv, (xr - 0.25, ym - 0.5), (xr - 0.25, ym + 0.3), d.CARDINAL, 2.2, z=7)
        cv.label((xr - 0.4, ym - 0.1), lb[4], LABEL_PT, d.CARDINAL, ha="right")
        _arrow(cv, (xr + 0.35, yb), (xr + 0.35, yt), d.INK, 1.0, BOTH, z=7)
        cv.label((xr + 0.5, ym - 0.6), lb[2], LABEL_PT, ha="left")
        for t in cv.ax.texts:
            t.set_bbox({"facecolor": "white", "edgecolor": "none", "pad": 1.0})
    elif mode == "lenz":
        cy = h / 2
        mx, half, thick = 1.5, 0.9, 0.3
        cv.ax.add_patch(Rectangle((mx - half, cy - thick), half, 2 * thick, facecolor=c(d.MIST), edgecolor=c(d.INK),
                                  lw=1.5, zorder=6))
        cv.ax.add_patch(Rectangle((mx, cy - thick), half, 2 * thick, facecolor=c(d.CARDINAL), edgecolor=c(d.INK),
                                  lw=1.5, zorder=6))
        cv.label((mx - half / 2, cy), "S", LABEL_PT)
        cv.label((mx + half / 2, cy), "N", LABEL_PT, d.MIST)
        va, vb = (mx + 0.6, mx - 0.4) if away else (mx - 0.4, mx + 0.6)
        _arrow(cv, (va, cy + 0.65), (vb, cy + 0.65), d.INK, 2.4)
        cv.label((mx + 0.1, cy + 0.95), lb[0], LABEL_PT)
        lx, R = w - 1.8, 1.3
        # the magnet's field leaves the N pole and passes through the loop (to the right)
        _arrow(cv, (mx + half + 0.05, cy), (lx + 0.8, cy), d.BLUE, 1.6, z=2)
        cv.label((lx + 0.9, cy + 0.05), lb[3], LABEL_PT, d.BLUE, ha="left")
        _turn(cv, lx, cy, 0.8, 2 * R, 2.4)
        if lb[1]:
            # approaching: induced field points left (back at the N pole), so the near (left, solid) half carries
            # the current up and the far (right, dashed) half carries it down; moving away reverses both
            up = -1 if away else 1
            _arrow(cv, (lx - 0.4, cy - 0.25 * up), (lx - 0.4, cy + 0.25 * up), d.CARDINAL, 2.2, z=6)
            _arrow(cv, (lx + 0.4, cy + 0.25 * up), (lx + 0.4, cy - 0.25 * up), d.CARDINAL, 1.6, z=6)
            cv.label((lx - 0.6, cy + 0.6), lb[1], LABEL_PT, d.CARDINAL, ha="right")
        if lb[2]:
            ba, bb = (lx - 0.1, lx + 0.9) if away else (lx + 0.9, lx - 0.1)
            _arrow(cv, (ba, cy - 0.5), (bb, cy - 0.5), d.CARDINAL, 2.2, z=6)
            cv.label((lx + 1.0, cy - 0.5), lb[2], LABEL_PT, d.CARDINAL, ha="left")
    elif mode == "generator":
        cy, pw = h / 2, 0.8
        cv.ax.add_patch(Rectangle((0.3, cy - 1.3), pw, 2.6, facecolor=c(d.CARDINAL), edgecolor=c(d.INK), lw=1.5,
                                  zorder=3))
        cv.ax.add_patch(Rectangle((w - 0.3 - pw, cy - 1.3), pw, 2.6, facecolor=c(d.MIST), edgecolor=c(d.INK),
                                  lw=1.5, zorder=3))
        cv.label((0.3 + pw / 2, cy), "N", LABEL_PT, d.MIST)
        cv.label((w - 0.3 - pw / 2, cy), "S", LABEL_PT)
        for y in (cy - 0.9, cy + 0.9):
            _arrow(cv, (0.3 + pw + 0.05, y), (w - 0.35 - pw, y), d.BLUE, 1.3, z=2)
        cv.label((w / 2 + 1.2, cy + 1.15), lb[0], LABEL_PT, d.BLUE)
        cx = w / 2
        cv.line((cx, cy - 1.7), (cx, cy + 1.7), d.GRAPHITE, 1.0, dashed=True, z=4)
        pts = np.array([[cx - 0.7, cy - 0.8], [cx + 0.5, cy - 1.05], [cx + 0.5, cy + 0.75], [cx - 0.7, cy + 1.0],
                        [cx - 0.7, cy - 0.8]])
        cv.ax.plot(pts[:, 0], pts[:, 1], color=c(d.INK), lw=2.6, zorder=5)
        cv.label((cx - 0.9, cy + 0.2), lb[2], LABEL_PT, ha="right")
        cv.ax.add_patch(Ellipse((cx, cy + 1.45), 0.9, 0.28, fill=False, edgecolor=c(d.CARDINAL), lw=1.4, zorder=6))
        _arrow(cv, (cx + 0.1, cy + 1.31), (cx + 0.3, cy + 1.33), d.CARDINAL, 1.6, z=7)
        cv.label((cx + 0.6, cy + 1.55), lb[1], LABEL_PT, d.CARDINAL, ha="left")
    return cv.save(stem)


def phasors(box: d.Box, stem: Path, vr: float = 1.0, vl: float = 1.0, vc: float = 0.5,
            labels: list | None = None) -> tuple[Path, Path]:
    """A series RLC phasor diagram at one instant: the current phasor I and V_R along the horizontal axis, V_L up,
    V_C down, and their sum V_0 at the phase angle phi above the axis (below it when V_C > V_L). vr, vl and vc are
    the phasor lengths in any one unit; labels = [I, V_R, V_L, V_C, V_0, phi]."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    lb = (labels or []) + [""] * 6
    big = max(vr, vl, vc, math.hypot(vr, vl - vc))
    k = min((w - 2.0) / vr if vr else 9.0, (h / 2 - 0.5) / max(vl, vc, 1e-9), (w - 2.0) / big)
    ox, oy = 0.8, h / 2
    cv.line((ox - 0.3, oy), (w - 0.3, oy), d.GRAPHITE, 0.8, z=1)
    _arrow(cv, (ox, oy), (ox + k * vr, oy), d.INK, 2.4, z=5)
    cv.label((ox + k * vr - 0.2, oy - 0.3), lb[1], SMALL)
    _arrow(cv, (ox, oy + 0.12), (ox + 0.6 * k * vr, oy + 0.12), d.CARDINAL, 1.4, z=6)
    cv.label((ox + 0.3 * k * vr, oy - 0.3), lb[0], SMALL, d.CARDINAL)
    _arrow(cv, (ox, oy), (ox, oy + k * vl), d.BLUE, 2.2, z=5)
    cv.label((ox - 0.15, oy + k * vl), lb[2], SMALL, d.BLUE, ha="right")
    _arrow(cv, (ox, oy), (ox, oy - k * vc), d.BLUE, 2.2, z=5)
    cv.label((ox - 0.15, oy - k * vc), lb[3], SMALL, d.BLUE, ha="right")
    tip = (ox + k * vr, oy + k * (vl - vc))
    cv.line((ox + k * vr, oy), tip, d.GRAPHITE, 1.0, dashed=True, z=2)
    _arrow(cv, (ox, oy), tip, d.INK, 2.6, z=6)
    cv.label((tip[0] + 0.15, tip[1]), lb[4], SMALL, ha="left")
    phi = math.degrees(math.atan2(vl - vc, vr))
    cv.ax.add_patch(Arc((ox, oy), 1.4, 1.4, theta1=min(0, phi), theta2=max(0, phi), color=c(d.INK), lw=1.2, zorder=4))
    mid = math.radians(phi / 2)
    cv.label((ox + 0.95 * math.cos(mid), oy + 0.95 * math.sin(mid)), lb[5], SMALL)
    return cv.save(stem)


def em_wave(box: d.Box, stem: Path, waves: float = 1.0, labels: list | None = None) -> tuple[Path, Path]:
    """A plane electromagnetic wave travelling along x, drawn in an oblique view: E (red) swings up and down, B (blue)
    swings along the slanted z axis, in phase with E. Thin stems join each curve to the axis; a dashed line joins the two
    peaks to show they come together. labels = [E, B, x, y, z]."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    lb = (labels or []) + [""] * 5
    ox, oy, length = 0.7, h / 2 + 0.15, w - 1.2
    zx, zy = -math.cos(math.radians(35)), -math.sin(math.radians(35))  # the z axis, drawn down to the left
    ae = h / 2 - 0.45
    ab = min(0.6 * ae, 0.9 * length / (2 * math.pi * waves * -zx))  # small enough that the B curve never loops
    cv.line((ox, oy - ae - 0.1), (ox, oy), d.GRAPHITE, 0.8, z=1)
    _arrow(cv, (ox, oy), (ox, oy + ae + 0.25), d.GRAPHITE, 1.0, z=1)
    cv.label((ox - 0.15, oy + ae + 0.2), lb[3], SMALL, ha="right")
    cv.line((ox - 0.5 * zx * ab, oy - 0.5 * zy * ab), (ox, oy), d.GRAPHITE, 0.8, z=1)
    _arrow(cv, (ox, oy), (ox + zx * ab * 1.35, oy + zy * ab * 1.35), d.GRAPHITE, 1.0, z=1)
    cv.label((ox + zx * ab * 1.35 - 0.1, oy + zy * ab * 1.35 - 0.1), lb[4], SMALL, ha="right")
    _arrow(cv, (ox, oy), (ox + length + 0.45, oy), d.GRAPHITE, 1.2, z=3)
    cv.label((ox + length + 0.45, oy + 0.22), lb[2], SMALL, ha="right")
    xs = np.linspace(0.0, length, 241)
    s = np.sin(2 * math.pi * waves * xs / length)
    cv.ax.plot(ox + xs, oy + ae * s, color=c(d.CARDINAL), lw=2.0, zorder=5)
    cv.ax.plot(ox + xs + zx * ab * s, oy + zy * ab * s, color=c(d.BLUE), lw=2.0, zorder=4)
    for x in np.linspace(0.0, length, int(16 * waves) + 1)[1:-1]:
        v = math.sin(2 * math.pi * waves * x / length)
        cv.line((ox + x, oy), (ox + x, oy + ae * v), d.CARDINAL, 0.6, z=3)
        cv.line((ox + x, oy), (ox + x + zx * ab * v, oy + zy * ab * v), d.BLUE, 0.6, z=2)
    q = length / (4 * waves)
    cv.line((ox + q, oy + ae), (ox + q + zx * ab, oy + zy * ab), d.INK, 0.9, dashed=True, z=6)  # peaks together
    cv.label((ox + q, oy + ae + 0.2), lb[0], SMALL, d.CARDINAL)
    cv.label((ox + q + zx * ab + 0.12, oy + zy * ab - 0.22), lb[1], SMALL, d.BLUE, ha="left")
    return cv.save(stem)


DRAWERS = {"e_charges": charges, "e_field_lines": field_lines, "e_induction": induction,
           "e_distribution": distribution, "e_plates": plates, "e_dipole": dipole, "e_flux": flux,
           "e_gauss": gauss, "e_equip": equip, "e_caps": caps, "e_circuit": circuit,
           "m_field": magnet, "m_source": sources, "m_induct": inductions, "e_phasor": phasors,
           "e_wave": em_wave}
