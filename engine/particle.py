"""Equilibrium of particles in two dimensions: model, solver, and equation text.

A problem is a set of particles, each with forces. A force has a known or unknown magnitude and a known or
unknown direction. SymPy solves sum(Fx) = 0 and sum(Fy) = 0 for every particle, and the solution is
substituted back as a check. Code computes every number; nothing is typed by hand.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal
from dataclasses import dataclass, field

import sympy as sp

RESIDUAL_TOL = 1e-6


@dataclass
class Force:
    key: str                       # symbol name: "T_AB", "W", "P"
    label: str                     # LaTeX label: "T_{AB}"
    kind: str                      # cable | spring | pulley | weight | applied | normal | link
    direction: float | None = None  # degrees CCW from +x, of the force ON the particle; None if unknown
    magnitude: float | None = None  # newtons if known; None if unknown
    ref: str = "h"                 # axis the angle is measured from, for display: "h" or "v"
    angle_key: str | None = None   # unknown angle symbol when direction is None
    angle_label: str = r"\theta"
    quadrant: tuple[int, int] = (1, 1)  # signs of (x, y) for an unknown-angle force
    anchor: str | None = None      # support point name, for the space diagram
    target: str | None = None      # for a link: the particle at the other end


@dataclass
class Particle:
    name: str
    forces: list[Force]
    pos: tuple[float, float] = (0.0, 0.0)
    kind: str = "ring"  # ring | crate
    noun: str = "ring"


@dataclass
class Answer:
    key: str
    latex: str
    unit: str          # "N", "mm", "°"
    fmt: str = "sig"  # "sig" = engineering significant figures (see sig); otherwise a format spec
    scale: float = 1.0  # multiply the solved value (e.g. 1000 for m -> mm)


@dataclass
class Model:
    particles: list[Particle]
    answers: list[Answer]
    relations: list[tuple[str, Callable[[dict], sp.Expr]]] = field(default_factory=list)  # (LaTeX, expr builder)
    extra_unknowns: list[str] = field(default_factory=list)
    post: Callable[[dict], dict] | None = None  # derived values after solving
    stage3: Callable[[dict], list[dict]] | None = None  # custom solve-and-check items
    check: Callable[[dict], list[dict]] | None = None  # independent check by another method (verified in code)
    incline_deg: float | None = None


def _deg_rad(x):
    return x * sp.pi / 180


def symbols_of(model: Model) -> dict[str, sp.Symbol]:
    names: list[str] = []
    for p in model.particles:
        for f in p.forces:
            if f.magnitude is None:
                names.append(f.key)
            if f.direction is None and f.angle_key:
                names.append(f.angle_key)
    names += model.extra_unknowns
    return {n: sp.Symbol(n, real=True) for n in dict.fromkeys(names)}


def components(f: Force, syms: dict) -> tuple[sp.Expr, sp.Expr]:
    mag = syms[f.key] if f.magnitude is None else sp.nsimplify(f.magnitude)
    if f.direction is not None:
        # Numeric cos/sin: exact trig of angles such as 25° or 89° makes SymPy very slow, and the
        # equations are linear in the unknown magnitudes anyway.
        a = math.radians(f.direction)
        return mag * sp.Float(math.cos(a)), mag * sp.Float(math.sin(a))
    th = _deg_rad(syms[f.angle_key])
    sx, sy = f.quadrant
    if f.ref == "h":
        return sx * mag * sp.cos(th), sy * mag * sp.sin(th)
    return sx * mag * sp.sin(th), sy * mag * sp.cos(th)


def equations(model: Model, syms: dict) -> list[sp.Expr]:
    eqs = []
    for p in model.particles:
        comps = [components(f, syms) for f in p.forces]
        eqs.append(sum(c[0] for c in comps))
        eqs.append(sum(c[1] for c in comps))
    eqs += [build(syms) for _, build in model.relations]
    return eqs


def solve_model(model: Model) -> dict[str, float]:
    syms = symbols_of(model)
    eqs = equations(model, syms)
    unknowns = list(syms.values())
    candidates = sp.solve(eqs, unknowns, dict=True)
    angle_keys = {f.angle_key for p in model.particles for f in p.forces if f.angle_key}
    good = []
    for sol in candidates:
        vals = {str(k): complex(sp.N(v)) for k, v in sol.items()}
        if any(abs(v.imag) > 1e-9 for v in vals.values()):
            continue
        real = {k: v.real for k, v in vals.items()}
        if all((0 < real[k] < 90) if k in angle_keys else real[k] > 0 for k in real):
            good.append(real)
    if len(good) != 1:
        raise ArithmeticError(f"expected one physical solution, found {len(good)}")
    values = good[0]
    subs = {syms[k]: v for k, v in values.items()}
    for eq in eqs:
        if abs(float(sp.N(eq.subs(subs)))) > RESIDUAL_TOL * max(1.0, *map(abs, values.values())):
            raise ArithmeticError("solution fails the equilibrium check")
    for p in model.particles:
        for f in p.forces:
            if f.magnitude is not None:
                values.setdefault(f.key, f.magnitude)
    if model.post:
        values.update(model.post(values))
    return values


# ---------- equation text ----------

def _num(x: float) -> str:
    return f"{x:.0f}" if abs(x - round(x)) < 1e-9 else f"{x:.1f}"


def _acute_from_h(direction: float) -> float:
    d = direction % 180
    return min(d, 180 - d)


def term(f: Force, axis: str) -> tuple[int, str] | None:
    """Sign and LaTeX body of one force's x or y component, or None if it is zero."""
    mag = f.label if f.magnitude is None else _num(f.magnitude)
    if f.direction is not None:
        d = f.direction % 360
        c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
        value = c if axis == "x" else s
        if abs(value) < 1e-12:
            return None
        sign = 1 if value > 0 else -1
        if abs(abs(value) - 1) < 1e-12:
            return sign, mag
        r_h = _acute_from_h(d)
        if f.ref == "h":
            fn, ang = ("\\cos" if axis == "x" else "\\sin"), r_h
        else:
            fn, ang = ("\\sin" if axis == "x" else "\\cos"), 90 - r_h
        return sign, f"{mag}\\{fn[1:]} {_num(ang)}^\\circ"
    sx, sy = f.quadrant
    sign = sx if axis == "x" else sy
    if f.ref == "h":
        fn = "\\cos" if axis == "x" else "\\sin"
    else:
        fn = "\\sin" if axis == "x" else "\\cos"
    return sign, f"{mag}{fn} {f.angle_label}"


def equation_latex(p: Particle, axis: str) -> str:
    parts = [t for t in (term(f, axis) for f in p.forces) if t]
    out = ""
    for i, (sign, body) in enumerate(parts):
        if i == 0:
            out += ("-" if sign < 0 else "") + body
        else:
            out += (" - " if sign < 0 else " + ") + body
    return f"\\sum F_{axis} = 0:\\quad {out or '0'} = 0"


def numeric_x_check(p: Particle, values: dict) -> str:
    """The x equation of a particle with every term evaluated, e.g. -317.0 + 317.0 = 0."""
    terms = []
    for f in p.forces:
        mag = values[f.key]
        if f.direction is not None:
            fx = mag * math.cos(math.radians(f.direction))
        else:
            th = math.radians(values[f.angle_key])
            fx = f.quadrant[0] * mag * (math.cos(th) if f.ref == "h" else math.sin(th))
        if abs(fx) > 1e-9:
            terms.append(fx)
    out = ""
    for i, v in enumerate(terms):
        s = sig(abs(v))
        out += ("-" if v < 0 else "") + s if i == 0 else (" - " if v < 0 else " + ") + s
    return f"{out} = 0"


class CheckFailed(AssertionError):
    pass


def agree(what: str, independent: float, solved: float, rel: float = 1e-6) -> float:
    """The independent check must reproduce the solved value, or the build stops."""
    if abs(independent - solved) > rel * max(1.0, abs(solved)):
        raise CheckFailed(f"{what}: independent check gives {independent}, solver gives {solved}")
    return independent


def sig(x: float, down: bool = False) -> str:
    """Three significant figures, or four when the first digit is 1 (common engineering practice).
    down=True rounds toward zero, for a safe limit such as a largest allowed load."""
    if x == 0:
        return "0"
    first = int(f"{abs(x):e}"[0])
    digits = 4 if first == 1 else 3
    exp = math.floor(math.log10(abs(x)))
    decimals = max(0, digits - 1 - exp)
    # Decimal on the shortest repr: 32.25 -> 32.3 (half up, as taught), not 32.2 (Python's half-even on binary floats).
    step = Decimal(1).scaleb(exp - digits + 1)
    r = Decimal(repr(abs(x))).quantize(step, rounding=ROUND_DOWN if down else ROUND_HALF_UP)
    return f"{'-' if x < 0 else ''}{r:.{decimals}f}"


def fmt_value(x: float, fmt: str) -> str:
    return sig(x) if fmt == "sig" else format(x, fmt)


def answer_latex(model: Model, values: dict) -> str:
    parts = []
    for a in model.answers:
        v = fmt_value(values[a.key] * a.scale, a.fmt)
        unit = "^\\circ" if a.unit == "°" else f"\\;\\mathrm{{{a.unit}}}"
        parts.append(f"{a.latex} = {v}{unit}")
    return " \\qquad ".join(parts)
