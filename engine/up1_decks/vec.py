"""Vector arithmetic and LaTeX formatting for the section decks (plain tuples, so every step is easy to check)."""

from __future__ import annotations

import math

from engine.up1_decks.common import sf

UNITS = ("\\hat{i}", "\\hat{j}", "\\hat{k}")


def polar(mag: float, deg: float) -> tuple[float, float]:
    """Components of a vector of size mag at deg counterclockwise from +x."""
    return mag * math.cos(math.radians(deg)), mag * math.sin(math.radians(deg))


def add(*vs) -> tuple:
    return tuple(sum(x) for x in zip(*vs))


def sub(a, b) -> tuple:
    return tuple(x - y for x, y in zip(a, b))


def mul(k: float, v) -> tuple:
    return tuple(k * x for x in v)


def mag(v) -> float:
    return math.sqrt(sum(x * x for x in v))


def angle(v) -> float:
    """Direction in degrees counterclockwise from +x, in (-180, 180]."""
    return math.degrees(math.atan2(v[1], v[0]))


def dot(a, b) -> float:
    return sum(x * y for x, y in zip(a, b))


def cross(a, b) -> tuple[float, float, float]:
    ax, ay, az = a
    bx, by, bz = b
    return ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx


def between(a, b) -> float:
    """Angle between two vectors, in degrees (0 to 180)."""
    return math.degrees(math.acos(dot(a, b) / (mag(a) * mag(b))))


def num(x: float, digits: int = 3, dp: int | None = None) -> str:
    """A component: fixed decimal places when dp is given, else significant figures."""
    s = f"{x:.{dp}f}" if dp is not None else sf(x, digits)
    return s.lstrip("-") if float(s) == 0 else s


def vtex(v, digits: int = 3, dp: int | None = None, unit: str = "") -> str:
    """(a\\hat{i} + b\\hat{j} - c\\hat{k}) unit, skipping zero components."""
    terms = []
    for x, u in zip(v, UNITS):
        s = num(x, digits, dp)
        if float(s) == 0:
            continue
        sign = "-" if s.startswith("-") else "+"
        terms.append((sign, s.lstrip("-") + u))
    if not terms:
        return "0"
    body = ("-" if terms[0][0] == "-" else "") + terms[0][1] + "".join(f" {sg} {t}" for sg, t in terms[1:])
    return f"\\left({body}\\right)\\;\\mathrm{{{unit}}}" if unit else body
