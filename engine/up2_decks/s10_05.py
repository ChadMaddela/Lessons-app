"""10.5 Electrical Measuring Instruments (University Physics Vol. 2, 10.5). Our own words; the meter resistances are
the book's, the section has no worked examples, so the examples and the exercise are ours, with values in
assets/up2/data/ch10.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "10.05"
TITLE = "Electrical Measuring Instruments"


def meters() -> dict:
    m = data(10)["meters"]
    lo, hi = m["voltmeter_R"]
    return {"lo": sf(lo / 1e6, 2), "hi": sf(hi / 1e9, 2)}


def ammeter() -> dict:
    """Our example: an ammeter with a small resistance in series lowers the current a little."""
    o = data(10)["own"]
    v, r, ra = o["am_V"], o["am_R"], o["am_r"]
    i0, i1 = v / r, v / (r + ra)
    return {"V": sf(v, 3), "R": sf(r, 3), "r": sf(ra, 3), "I0": sf(i0, 3), "I1": sf(i1, 3),
            "pc": sf(100 * (i0 - i1) / i0, 1)}


def voltmeter() -> dict:
    """Our example: a voltmeter across one of two equal large resistors changes the reading."""
    o = data(10)["own"]
    v, r, rm = o["vm_V"], o["vm_R_M"], o["vm_Rm_M"]
    rp = 1 / (1 / r + 1 / rm)
    return {"V": sf(v, 3), "R": sf(r, 3), "Rm": sf(rm, 3), "true": sf(v / 2, 3), "Rp": sf(rp, 3),
            "read": sf(v * rp / (rp + r), 3)}


def turn() -> dict:
    o = data(10)["own"]
    return {"V": sf(o["ohm_V"], 3), "I": sf(o["ohm_I_mA"], 3), "R": sf(o["ohm_V"] / (o["ohm_I_mA"] / 1000), 3)}


def spec() -> dict:
    mt, am, vm, ty = meters(), ammeter(), voltmeter(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("to measure a circuit we must connect a meter without changing it much.",
              "have you used a multimeter? (Most have.)", "measure without disturbing."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("current meters go in the path; voltage meters go across.", "which meter is in series? (The "
               "ammeter.)", "series or across."),
              [T("Connect an ammeter to measure current."),
               T("Connect a voltmeter to measure voltage."),
               T("Describe how an ohmmeter is used.")]),

        slide("k01", "concepts", "Ammeter", 3,
              ("the current must pass through the meter, so it goes in series.", "why must its resistance be "
               "tiny? (Not to cut the current.)", "in series, tiny R."),
              [T("An ammeter measures current; connect it in series.", "ammeter"),
               T("Its resistance is very small (a fraction of a milliohm), so it barely changes $I$.", "ammeter"),
               T("Ammeters usually contain a fuse.", "ammeter")], diagram="d_meters"),
        slide("k02", "concepts", "Voltmeter", 3,
              ("a voltmeter compares two points, so it goes across the part.", "why must its resistance be huge? "
               "(So it draws almost no current.)", "across, huge R."),
              [T("A voltmeter measures voltage; connect it in parallel, across the part.", "voltmeter"),
               T(f"Its resistance is very large: about {mt['lo']} MΩ (cheap) to {mt['hi']} GΩ (precise).",
                 "voltmeter")], diagram="d_meters"),
        slide("k03", "concepts", "Ohmmeter", 2,
              ("the ohmmeter drives its own small current and uses R = V over I.", "why never on a live circuit? "
               "(The circuit's current spoils the reading and can damage it.)", "isolate the part first."),
              [T("An ohmmeter finds $R = V/I$ using its own battery.", "ohmmeter"),
               T("Take the part out of the circuit; never use it on a live circuit.", "ohmmeter")]),

        slide("e1a", "example", "Example 1: ammeter effect", 1,
              ("our own example, with a cheap meter; good meters are far smaller.", "will the reading be a little high or a little low? (Low.)",
               "meter adds a little R."),
              [T(f"A {am['V']} V battery drives a {am['R']} Ω resistor."),
               T(f"A cheap ammeter of {am['r']} Ω is put in series. Compare the current with and without it.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the meter's resistance adds in series.", "is the error worth worrying about? (Usually not.)",
               "V over total R."),
              [EQ(f"I_0 = \\frac{{{am['V']}}}{{{am['R']}}} = {am['I0']}\\;\\mathrm{{A}}, \\quad I = \\frac{{{am['V']}}}"
                  f"{{{am['R']} + {am['r']}}} = {am['I1']}\\;\\mathrm{{A}}", answer=True),
               T(f"The reading is about {am['pc']} % low.", "ammeter")]),
        slide("e2a", "example", "Example 2: voltmeter effect", 1,
              ("our own example: a voltmeter on very large resistors.", "will it read the true half? (No, a bit "
               "less.)", "meter in parallel."),
              [T(f"Two {vm['R']} MΩ resistors in series across {vm['V']} V."),
               T(f"A {vm['Rm']} MΩ voltmeter is put across one. What does it read?")], diagram="d_div"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the meter in parallel lowers that part's resistance.", "how could you fix it? (Use a meter with "
               "far larger R.)", "parallel, then divide."),
              [EQ(f"R_P = \\left(\\frac{{1}}{{{vm['R']}}} + \\frac{{1}}{{{vm['Rm']}}}\\right)^{{-1}} = {vm['Rp']}"
                  "\\;\\mathrm{M}\\Omega"),
               EQ(f"V = {vm['V']}\\cdot\\frac{{{vm['Rp']}}}{{{vm['Rp']} + {vm['R']}}} = {vm['read']}\\;\\mathrm{{V}}"
                  f"\\quad (\\text{{true: }} {vm['true']}\\;\\mathrm{{V}})", answer=True)]),

        slide("y01", "example", "Your turn: ohmmeter", 2,
              ("our own exercise.", "which formula? (R = V over I.)", "V over I."),
              [T(f"An ohmmeter applies {ty['V']} V and measures {ty['I']} mA."),
               T("Find the resistance.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("milliamperes into amperes first.", "check the unit: volts per ampere? (Ohms.)", "V over I."),
              [EQ(f"R = \\frac{{{ty['V']}}}{{{ty['I']}\\times 10^{{-3}}}} = {ty['R']}\\;\\Omega", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: circuits with a resistor and a capacitor.", "ammeter: series or parallel? (Series.)",
               "ammeter series; voltmeter across."),
              [T("Ammeter: in series, very small resistance."),
               T("Voltmeter: in parallel, very large resistance."),
               T("Ohmmeter: $R = V/I$, part removed from the circuit.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the meter resistances are the book's; the "
               "examples and exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe how to connect a voltmeter in a circuit to measure voltage.",
                   "Describe how to connect an ammeter in a circuit to measure current.",
                   "Describe the use of an ohmmeter."],
                  slides,
                  [claim("ammeter", "An ammeter is connected in series and has a very small resistance so that it "
                                    "barely changes the current; it usually contains a fuse."),
                   claim("voltmeter", "A voltmeter is connected in parallel and has a very large resistance, from "
                                      "megaohms for inexpensive meters to gigaohms for precise ones."),
                   claim("ohmmeter", "An ohmmeter measures R = V/I with its own source; the component must be removed "
                                     "from the circuit and never measured live.")],
                  [drawing("d_meters", "e_circuit", "An ammeter in series and a voltmeter across the resistor.",
                           mode="meters", labels=["$R$"], battery="$V$"),
                   drawing("d_div", "e_circuit", "Two equal resistors in series, a voltmeter across the lower one.",
                           mode="divider", labels=["$R$", "$R$"], battery="$V$")])
