"""9.7 Superconductors (University Physics Vol. 2, 9.7). Our own words; the critical temperatures are the book's
table values, the liquid-nitrogen comparison is ours (77 K, a standard value), with values in
assets/up2/data/ch09.json, and every number on a slide is computed below. The resistance graph is schematic."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "09.07"
TITLE = "Superconductors"

NAMES = {"mercury": "mercury", "lead": "lead", "niobium-titanium": "niobium-titanium", "niobium-tin": "niobium-tin",
         "YBa2Cu3O7": "YBa₂Cu₃O₇", "HgBa2CaCu2O8": "HgBa₂CaCu₂O₈"}


def tcs() -> dict:
    """The book's critical temperatures, and which are above liquid nitrogen's boiling point."""
    tc, ln2 = data(9)["tc_K"], data(9)["own"]["LN2_K"]
    rows = [(NAMES[k], sf(v, 3)) for k, v in tc.items()]
    above = [NAMES[k] for k, v in tc.items() if v > ln2]
    return {"rows": rows, "above": above, "ln2": sf(ln2, 2), "hg": sf(tc["mercury"], 3)}


def graph() -> dict:
    """Schematic resistance of mercury against temperature: drops to zero at Tc."""
    tc = data(9)["tc_K"]["mercury"]
    xs = [0.0, tc, tc, tc + 0.6, tc + 2.0]
    ys = [0.0, 0.0, 0.40, 0.44, 0.52]
    return {"curve": [["", xs, ys, "red"]], "xt": [[tc, "$T_c$"]]}


def turn() -> dict:
    """Our exercise: two Tc values in degrees Celsius, and the margin above liquid nitrogen."""
    tc, ln2, k0 = data(9)["tc_K"], data(9)["own"]["LN2_K"], data(9)["const"]["K0"]
    y, h = tc["YBa2Cu3O7"], tc["HgBa2CaCu2O8"]
    return {"y": sf(y, 3), "h": sf(h, 3), "k0": f"{k0:.2f}", "yc": sf(y - k0, 3), "hc": sf(h - k0, 3), "ln2": sf(ln2, 2),
            "my": sf(y - ln2, 2), "mh": sf(h - ln2, 2), "Y": NAMES["YBa2Cu3O7"], "H": NAMES["HgBa2CaCu2O8"]}


def spec() -> dict:
    tc, gr, ty = tcs(), graph(), turn()
    r = tc["rows"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("cool some materials enough and their resistance vanishes completely.",
              "what would zero resistance mean for power lines? (No heating loss.)", "zero resistance when cold."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("what superconductors do, and where we use them.", "name one use. (MRI scanners.)",
               "zero R, and uses."),
              [T("Describe superconductivity."),
               T("List applications of superconductivity.")]),

        slide("k01", "concepts", "Zero resistance", 3,
              ("below a critical temperature the resistance drops suddenly to zero.", "will a current keep flowing "
               "with no battery? (Yes, in a loop.)", "below T_c, R is zero."),
              [T("Below its critical temperature $T_c$, a superconductor has zero resistance.", "zero"),
               T(f"Mercury was the first found: $T_c$ ≈ {tc['hg']} K.", "zero")], diagram="d_rt"),
        slide("k02", "concepts", "Meissner effect", 2,
              ("a superconductor pushes magnetic field out of itself, so a magnet floats above it.", "what do "
               "you see in the demo? (A floating magnet.)", "field pushed out."),
              [T("Below $T_c$ a superconductor expels magnetic field from its inside.", "meissner"),
               T("A small magnet floats above it.", "meissner")]),
        slide("k03", "concepts", "How it works", 2,
              ("electrons pair up through the vibrating lattice and move without scattering.", "who explained it? "
               "(Bardeen, Cooper and Schrieffer.)", "electron pairs."),
              [T("Bardeen–Cooper–Schrieffer (BCS) theory: electrons form Cooper pairs that move without "
                 "losing energy.", "bcs"),
               T("BCS explains type I (pure metals, low field limit).", "bcs"),
               T("Type II (alloys, ceramics) take strong fields; the high-$T_c$ ceramics are not fully explained.",
                 "bcs")]),
        slide("k04", "concepts", "Uses", 2,
              ("strong magnets with no heating loss.", "where have you seen one? (Hospital MRI.)",
               "strong magnets."),
              [T("MRI scanners: strong superconducting magnets.", "uses"),
               T("Maglev trains: magnetic levitation.", "uses"),
               T("SQUIDs: very sensitive magnetic-field detectors.", "uses")]),

        slide("e1a", "example", "Example: liquid nitrogen", 1,
              ("liquid nitrogen is cheap; can it cool these below their T_c?", "what must be true? (T_c above "
               "nitrogen's boiling point.)", "compare with the boiling point."),
              [T(f"Book $T_c$ (K): {r[0][0]} {r[0][1]}, {r[1][0]} {r[1][1]}, {r[2][0]} {r[2][1]}, "
                 f"{r[3][0]} {r[3][1]}."),
               T(f"{r[4][0]} {r[4][1]}, {r[5][0]} {r[5][1]}."),
               T(f"Liquid nitrogen boils at {tc['ln2']} K. Which become superconducting in it?")]),
        slide("e1b", "example", "Example: answer", 2,
              ("only the ceramics have T_c above it.", "why does that matter? (Cheap cooling.)",
               "T_c must be higher."),
              [T(f"Only {tc['above'][0]} and {tc['above'][1]} have $T_c$ above {tc['ln2']} K.", "bcs"),
               T("The metals need liquid helium, which is far colder and costly.", "helium")]),

        slide("y01", "example", "Your turn: in Celsius", 2,
              ("our own exercise.", "how do you turn kelvin into Celsius? (Subtract the offset.)",
               "kelvin minus offset."),
              [T(f"{ty['Y']}: $T_c$ = {ty['y']} K. {ty['H']}: $T_c$ = {ty['h']} K."),
               T(f"Give each in °C, and how far each is above {ty['ln2']} K.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("still very cold, but warmer than liquid nitrogen.", "which gives more room? (The mercury "
               "compound.)", "T minus offset."),
              [T(f"°C = K − {ty['k0']}: {ty['Y']} {ty['yc'].replace('-', '−')} °C; {ty['H']} "
                 f"{ty['hc'].replace('-', '−')} °C.", "zero"),
               T(f"Above liquid nitrogen: {ty['my']} K and {ty['mh']} K.", "zero")]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 9; next: direct-current circuits.", "what happens below T_c? (R is zero, field is "
               "pushed out.)", "zero R when cold."),
              [T("Below $T_c$: zero resistance and the Meissner effect."),
               T("BCS: Cooper pairs explain type I; ceramics have the highest $T_c$."),
               T("Uses: MRI, maglev, SQUIDs.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the critical temperatures are the book's; "
               "the exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the phenomenon of superconductivity.", "List applications of superconductivity."],
                  slides,
                  [claim("zero", "Below its critical temperature a superconductor has zero resistance; mercury was "
                                 "the first known."),
                   claim("meissner", "Below the critical temperature a superconductor expels magnetic field from its "
                                     "interior (Meissner effect), so a magnet can levitate above it."),
                   claim("bcs", "BCS theory explains type I superconductors by Cooper pairs; type II ceramics have the "
                                "highest critical temperatures, some above that of liquid nitrogen."),
                   claim("helium", "Superconductors with critical temperatures below that of liquid nitrogen "
                                   "must be cooled with liquid helium, which is colder and more costly."),
                   claim("uses", "Superconducting magnets are used in MRI, maglev trains and SQUID magnetometers.")],
                  [drawing("d_rt", "graph", "Resistance of mercury against temperature (schematic).",
                           curves=gr["curve"], xlabel="$T$", ylabel="$R$", xticks=gr["xt"], yticks=[])])
