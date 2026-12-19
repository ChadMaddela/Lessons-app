"""13.07 Tidal Forces (OpenStax 13.6). Our own words and drawings. Constants come from the book
(assets/up1/data/ch13.json); every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.07"
TITLE = "Tidal Forces"


TEST_MASS = 1.0  # kg, the book's test mass on each side of Earth


def pulls(mass: float, r: float, m: float = TEST_MASS) -> tuple[float, float, float]:
    """Pull on m at Earth's near side, centre and far side, from a body of `mass` at centre distance r."""
    d = data(13)
    re = d["earth"]["radius_m"]
    return tuple(d["G"] * mass * m / x ** 2 for x in (r - re, r, r + re))


def compare() -> dict:
    """The book's Example 13.7.1: the Moon's and the Sun's pulls on 1.0 kg at Earth's near and far sides."""
    d = data(13)
    mn, mc, mf = pulls(d["moon"]["mass_kg"], d["moon"]["orbit_m"])
    sn, sc, sfar = pulls(d["sun"]["mass_kg"], d["sun"]["earth_orbit_m"])
    dm, ds = mn - mf, sn - sfar
    assert mn > mc > mf and sn > sc > sfar
    return {"Mm": sci(d["moon"]["mass_kg"], 3), "rm": sci(d["moon"]["orbit_m"], 3),
            "Ms": sci(d["sun"]["mass_kg"], 3), "rs": sci(d["sun"]["earth_orbit_m"], 3),
            "R": sci(d["earth"]["radius_m"], 3),
            "mn": sci(mn, 3), "mf": sci(mf, 3), "dm": sci(dm, 3), "m": f"{TEST_MASS:.1f}", "sn": sci(sn, 6), "sf": sci(sfar, 6),
            "ds": sci(ds, 3), "pull_ratio": f"{sc / mc:.0f}", "tide_ratio": sf(ds / dm, 2)}


def farther() -> dict:
    """Your turn: the Moon's tidal difference if it were twice as far away."""
    d = data(13)
    n1, _, f1 = pulls(d["moon"]["mass_kg"], d["moon"]["orbit_m"])
    n2, _, f2 = pulls(d["moon"]["mass_kg"], 2 * d["moon"]["orbit_m"])
    ratio = (n2 - f2) / (n1 - f1)
    return {"d1": sci(n1 - f1, 3), "d2": sci(n2 - f2, 3), "ratio": sf(ratio, 3), "inv": f"{1 / ratio:.0f}"}


def spec() -> dict:
    c, y = compare(), farther()
    slides = [
        slide("s01", "intro", TITLE, 2, ("the sea rises and falls about twice a day. Why twice?",
              "have you seen the tide come in at the beach?", "tides come from differences in pull."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one idea: a body is pulled harder on its near side than on its far side.",
               "which pulls harder on Earth, the Sun or the Moon? (The Sun.)",
               "why tides happen and why they change size."),
              [T("Explain why there are two high tides a day."), T("Explain spring and neap tides."),
               T("Compare the Moon’s and the Sun’s tidal effects.")]),

        slide("k01", "concepts", "Two bulges, two tides", 4,
              ("the near side is pulled more than the centre, the centre more than the far side. "
               "The ocean is stretched both ways.",
               "why is there a high tide on the side away from the Moon? (That water is pulled least.)",
               "stretched along the Earth–Moon line."),
              [T("The Moon pulls the near side of Earth hardest and the far side least.", "c_bulge"),
               T("This stretches the oceans into two bulges: toward and away from the Moon.", "c_bulge"),
               T("Earth turns under both bulges: two high tides a day.", "c_two")], diagram="d_moon"),
        slide("k02", "concepts", "The tidal force", 3,
              ("the tidal force is a difference, so it shrinks with distance much faster than the pull itself.",
               "does a closer body make bigger tides? (Yes, much bigger.)",
               "tides depend on how fast the pull changes across Earth."),
              [T("Tidal force: the difference in pull between the near and far sides.", "c_tidal"),
               EQ("F_{tidal} = \\frac{G M m}{r_{near}^2} - \\frac{G M m}{r_{far}^2}"),
               T("It falls off with distance faster than the pull itself.", "c_tidal")]),
        slide("k03", "concepts", "Spring tides", 3,
              ("at new moon and full moon the Sun and Moon line up and their bulges add.",
               "at which moon phases are the tides biggest? (New and full.)",
               "in line: extra high tides."),
              [T("At new and full moon, Sun, Earth and Moon line up.", "c_spring"),
               T("The two bulges add: the biggest tides, called spring tides.", "c_spring")], diagram="d_spring"),
        slide("k04", "concepts", "Neap tides", 3,
              ("at half moon the Sun’s bulge sits at right angles to the Moon’s and partly cancels it.",
               "what do we see in the sky at neap tide? (A half moon.)",
               "at right angles: smaller tides."),
              [T("At half moon, the Sun and Moon pull at right angles.", "c_neap"),
               T("The bulges partly cancel: the smallest tides, called neap tides.", "c_neap")],
              diagram="d_neap"),
        slide("k05", "concepts", "Tides beyond the oceans", 3,
              ("tides act on any body: rock, moons and stars.",
               "why do we always see the same face of the Moon? (Tides slowed its spin.)",
               "tides stretch, heat and even tear things apart."),
              [T("Tides slowed the Moon’s spin: it always shows us the same face.", "c_locked"),
               T("Tides heat Jupiter’s moon Io, driving its volcanoes.", "c_io"),
               T("Near a black hole, tides can tear a star apart.", "c_bh")]),

        slide("e1a", "example", "Example 1: the Moon’s tidal pull", 4,
              ("the book’s Example 13.7.1, first part. A 1.0 kg mass at each side of Earth.",
               "which side is pulled more? (The near side.)",
               "same formula, distances r − R and r + R."),
              [T(f"Moon: $M = {c['Mm']}$ kg at $r = {c['rm']}$ m. Earth’s radius $R = {c['R']}$ m."),
               T(f"Test mass $m = {c['m']}$ kg on Earth’s near side ($r - R$) and far side ($r + R$)."),
               EQ(f"F_{{near}} = \\frac{{G M m}}{{(r - R)^2}} = {c['mn']}\\;\\mathrm{{N}}"),
               EQ(f"F_{{far}} = \\frac{{G M m}}{{(r + R)^2}} = {c['mf']}\\;\\mathrm{{N}}"),
               EQ(f"\\Delta F = {c['dm']}\\;\\mathrm{{N}}", answer=True)]),
        slide("e1b", "example", "Example 1: and the Sun?", 4,
              ("the book’s Example 13.7.1, second part. The Sun’s pull is far larger, but nearly the same on "
               "both sides.", "so who makes the bigger tides? (The Moon.)",
               "big pull, small difference."),
              [T(f"Sun: $M = {c['Ms']}$ kg at $r = {c['rs']}$ m; same $m = {c['m']}$ kg."),
               EQ(f"F_{{near}} = {c['sn']}\\;\\mathrm{{N}}, \\quad F_{{far}} = {c['sf']}\\;\\mathrm{{N}}"),
               EQ(f"\\Delta F = {c['ds']}\\;\\mathrm{{N}}", answer=True),
               T(f"The Sun pulls about {c['pull_ratio']} times harder, yet its tide is only "
                 f"{c['tide_ratio']} of the Moon’s.")]),

        slide("y01", "example", "Your turn: a farther Moon", 3,
              ("use the same method with the distance doubled.",
               "will the tide be half as big? (Guess, then compute.)",
               "compute the difference again at 2r."),
              [T("Suppose the Moon were twice as far away."),
               T(f"Find the new difference in pull on {c['m']} kg across Earth, and compare.")]),
        slide("y02", "example", "Your turn: answer", 3,
              (f"the pull drops to a quarter, but the tide drops to about 1/{y['inv']}.",
               "why more than a quarter? (The tide is a difference: it falls faster.)",
               f"twice as far, about 1/{y['inv']} of the tide."),
              [EQ(f"\\Delta F_{{2r}} = {y['d2']}\\;\\mathrm{{N}}", answer=True),
               T(f"That is {y['ratio']} of today’s ${y['d1']}$ N: about 1/{y['inv']}.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 13.8: Einstein’s view of gravity.",
               "why does the Moon win over the Sun for tides? (It is much closer.)",
               "tides: differences in pull across a body."),
              [T("Tides come from the difference in pull across Earth."), T("Two bulges: two high tides a day."),
               T("Spring tides when in line; neap tides at right angles."),
               T("The Moon’s tides beat the Sun’s because it is close.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book’s "
               "Example 13.7.1.", "where can you read more? (The section page listed here.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain why there are two high tides a day.", "Explain spring and neap tides.",
                   "Compare the Moon's and the Sun's tidal effects."],
                  slides,
                  [claim("c_bulge", "The Moon pulls Earth's near side more than its far side, raising two ocean "
                                    "bulges."),
                   claim("c_two", "Earth's rotation under the two bulges gives two high tides a day."),
                   claim("c_tidal", "The tidal force is the difference in gravitational force across a body."),
                   claim("c_spring", "Spring tides occur when the Sun, Earth and Moon are aligned."),
                   claim("c_neap", "Neap tides occur when the Sun and Moon are at right angles."),
                   claim("c_locked", "Tidal forces have locked the Moon so that it always shows one face."),
                   claim("c_io", "Tidal heating from Jupiter drives volcanism on Io."),
                   claim("c_bh", "Tidal forces near a black hole can tear a star apart.")],
                  [drawing("d_moon", "tides", "Earth's oceans stretched into two bulges along the Earth-Moon "
                                              "line (not to scale)."),
                   drawing("d_spring", "tides", "Spring tides: Sun, Earth and Moon in line (not to scale).",
                           mode="spring"),
                   drawing("d_neap", "tides", "Neap tides: Sun and Moon at right angles (not to scale).",
                           mode="neap")])
