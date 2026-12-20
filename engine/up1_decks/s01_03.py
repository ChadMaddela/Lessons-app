"""1.03 Units and Standards (OpenStax 1.2). Our own words. Book values come from assets/up1/data/ch01.json; every
number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "1.03"
TITLE = "Units and Standards"


def with_prefix(grams: float) -> tuple[str, str, int]:
    """Pick the metric prefix that puts the number between 1 and 1000 (no doubled prefixes: start from grams)."""
    exp = math.floor(math.log10(grams))
    for name, sym, p in data(1)["prefixes"]:
        if p <= exp and p % 3 == 0:
            v = grams / 10 ** p
            assert 1 <= v < 1000
            return sf(v, 3), sym, p
    raise ValueError(grams)


def mass_example(kg: float) -> dict:
    g = kg * 1e3
    v, sym, p = with_prefix(g)
    name = {s: n for n, s, _ in data(1)["prefixes"]}[sym]
    return {"kg": sci(kg, 3), "g": sci(g, 3), "v": v, "sym": sym, "p": p, "name": name}


def cap(text: str) -> str:
    return text[:1].upper() + text[1:]


def spec() -> dict:
    dt = data(1)
    base = dt["base_units"]
    pre = {n: (s, p) for n, s, p in dt["prefixes"] if n}
    cs, lf = dt["cesium_cycles"], dt["light_fraction"]
    e, y = mass_example(dt["prefix_mass_kg"]), mass_example(dt["prefix_mass_turn_kg"])
    show = ["giga", "mega", "kilo", "centi", "milli", "micro", "nano"]
    big = ", ".join(f"{n} ({pre[n][0]}) $10^{{{pre[n][1]}}}$" for n in show[:3])
    small = ", ".join(f"{n} (${pre[n][0]}$) $10^{{{pre[n][1]}}}$" if n == "micro"
                      else f"{n} ({pre[n][0]}) $10^{{{pre[n][1]}}}$" for n in show[3:])
    slides = [
        slide("s01", "intro", TITLE, 2, ("someone tells you a town is \"3\" away. Three what?",
              "why is a number alone useless? (No unit.)", "a measurement = number + unit."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("units let everyone agree on a measurement.", "which units do you already use? (m, kg, s.)",
               "agree on units, then measure."),
              [T("Describe how the SI base units are defined."), T("Build derived units from base units."),
               T("Write quantities with metric prefixes.")]),

        slide("k01", "concepts", "Quantities and units", 3,
              ("a physical quantity is anything we can measure or calculate from measurements.",
               "is \"5\" a length? (Only with a unit: 5 m, 5 km...)", "number + unit."),
              [T("A physical quantity is defined by how we measure or calculate it.", "c_unit"),
               T("A unit is an agreed standard amount of that quantity.", "c_unit"),
               T("Two systems are common: SI (metric) and English (feet, pounds).", "c_unit")]),
        slide("k02", "concepts", "The SI base units", 4,
              (f"SI has {len(base)} base quantities; physics mostly uses the first three here.",
               "which three appear in almost every mechanics problem? (Metre, kilogram, second.)",
               "every unit is built from a few base units."),
              [T(cap("; ".join(f"{q}: {n} ({s})" for q, n, s in base[:3])) + ".", "c_base"),
               T(cap("; ".join(f"{q}: {n} ({s})" for q, n, s in base[3:5])) + ".", "c_base"),
               T(cap("; ".join(f"{q}: {n} ({s})" for q, n, s in base[5:])) + ".", "c_base")]),
        slide("k03", "concepts", "Derived units", 3,
              ("derived units are just base units multiplied or divided.",
               "what is the unit of speed? (m/s: distance over time.)", "build new units from old."),
              [T("Area: m². Volume: m³. Speed: m/s.", "c_derived"),
               T("Density: kg/m³. Force: newton, $1\\;\\mathrm{N} = 1\\;\\mathrm{kg}\\cdot\\mathrm{m/s^2}$.", "c_derived"),
               T("Some non-SI units stay in use: litre, °C, electron-volt.", "c_derived")]),
        slide("k04", "concepts", "How the standards are fixed", 4,
              ("the standards are tied to nature, so any lab in the world can reproduce them.",
               "why not use a metal bar for the metre? (It can change or be lost.)", "units come from nature."),
              [T(f"Second: the time for {cs:,} vibrations of a caesium atom.".replace(",", " "), "c_std"),
               T(f"Metre: the distance light travels in a vacuum in $1/{lf:,}$ s.".replace(",", "\\,"), "c_std"),
               T("Kilogram: fixed since 2019 through the Planck constant.", "c_std")]),
        slide("k05", "concepts", "Metric prefixes", 4,
              ("prefixes are short names for powers of ten.", "how many metres in a kilometre? "
               f"($10^{{{pre['kilo'][1]}}}$.)", "prefix = power of ten."),
              [T(f"Big: {big}.", "c_prefix"), T(f"Small: {small}.", "c_prefix"),
               T("Steps of $10^{3}$ are the ones used most.", "c_prefix")]),
        slide("k06", "concepts", "One prefix only", 3,
              ("the kilogram already has a prefix, so convert to grams before picking a new one.",
               f"what is $10^{{{pre['kilo'][1]}}}$ kg called? (1 Mg, a metric tonne.)", "never stack prefixes."),
              [T("Never use two prefixes together: no \"kkg\".", "c_double"),
               T(f"$10^{{{pre['kilo'][1]}}}$ kg $= 10^{{{pre['mega'][1]}}}$ g $= 1$ Mg.", "c_double"),
               T("Pick the prefix that puts the number between 1 and 1000.", "c_double")]),

        slide("e1a", "example", "Example 1: a metric prefix", 1,
              ("the book's Example 1.3.1.", "which prefix will we need? (Start from grams.)",
               "change kg to g, then choose a prefix."),
              [T(f"Write ${e['kg']}$ kg using a prefix so the number is between 1 and 1000.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"first change kilograms to grams: ${e['g']}$ g. Then the nearest power of three below is "
               f"$10^{{{e['p']}}}$, the prefix {e['name']}.", "why not kilo-kilo-...? (No stacked prefixes.)",
               "grams first, then prefix."),
              [EQ(f"{e['kg']}\\;\\mathrm{{kg}} = {e['g']}\\;\\mathrm{{g}}"),
               EQ(f"= {e['v']}\\;\\mathrm{{{e['sym']}g}}", answer=True),
               T(f"{e['sym']} = {e['name']} = $10^{{{e['p']}}}$.")]),

        slide("y01", "example", "Your turn: a metric prefix", 2,
              ("same steps as Example 1.", "first step? (Change to grams.)", "grams, then prefix."),
              [T(f"Write ${y['kg']}$ kg using a prefix so the number is between 1 and 1000.")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"in grams it is ${y['g']}$ g; the prefix {y['name']} is $10^{{{y['p']}}}$.",
               "what is another name for this? (Tonnes: one Mg is a tonne.)", "grams, then prefix."),
              [EQ(f"{y['kg']}\\;\\mathrm{{kg}} = {y['g']}\\;\\mathrm{{g}} = {y['v']}\\;\\mathrm{{{y['sym']}g}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 1.4: changing units.", "name the three base units of mechanics. (m, kg, s.)",
               "number + unit, always."),
              [T(f"SI has {len(base)} base units; mechanics uses m, kg and s."),
               T("Derived units combine base units."),
               T("The standards are fixed by nature (caesium atom, speed of light, Planck constant)."),
               T("Prefixes are powers of ten; never stack them.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book's Example 1.3.1.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe how SI base units are defined.", "Describe how derived units are created from base "
                   "units.", "Express quantities given in SI units using metric prefixes."],
                  slides,
                  [claim("c_unit", "A physical quantity is defined by a measurement or calculation; units are "
                                   "standardized values; SI and English systems are in use."),
                   claim("c_base", "The SI base quantities and units are listed in Table 1.1."),
                   claim("c_derived", "Derived units are algebraic combinations of base units."),
                   claim("c_std", "The second is defined by caesium vibrations, the metre by the speed of light, "
                                  "and the kilogram (since 2019) by the Planck constant."),
                   claim("c_prefix", "Metric prefixes denote powers of ten (Table 1.2)."),
                   claim("c_double", "Prefixes are not doubled: 10^3 kg is 1 Mg.")],
                  [])
