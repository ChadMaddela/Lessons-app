"""14.06 Archimedes' Principle and Buoyancy (OpenStax 14.4). Our own words and drawings. Book values come from
assets/up1/data/ch14.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.06"
TITLE = "Archimedes' Principle and Buoyancy"


def floating_person() -> dict:
    """The book's Example 14.4: a 60.0 kg woman floats with 97.0% of her volume under fresh water."""
    d = data(14)
    f, rw = d["floating_woman"]["fraction_submerged"], d["density_kg_m3"]["water"]
    rho = f * rw
    return {"m": f"{d['floating_woman']['mass_kg']:.1f}", "pct": f"{100 * f:.1f}", "f": f"{f:.3f}",
            "rho": sf(rho, 3), "rw": sci(rw, 3)}


def iceberg() -> dict:
    """Our Example 2: the fraction of an iceberg under sea water."""
    rho = data(14)["density_kg_m3"]
    f = rho["ice"] / rho["sea_water"]
    return {"ice": sci(rho["ice"], 3), "sea": sci(rho["sea_water"], 3), "f": sf(f, 3), "under": sf(100 * f, 3),
            "above": sf(100 * (1 - f), 3), "frac": f}


def which_metal() -> dict:
    """Our Example 3: a block weighs 4.90 N in air and 3.09 N hanging in water. Its density, from the weight of
    water it pushes aside."""
    d = data(14)
    rho, g = d["density_kg_m3"], d["g"]
    w_air, w_water = 4.90, 3.09
    fb = w_air - w_water
    v = fb / (rho["water"] * g)
    r = (w_air / g) / v
    assert abs(r - w_air / fb * rho["water"]) < 1e-9 * r
    best = min(("aluminum", "brass", "copper", "iron", "lead"), key=lambda k: abs(rho[k] - r))
    assert abs(rho[best] - r) / r < 0.01
    return {"w": f"{w_air:.2f}", "w2": f"{w_water:.2f}", "fb": f"{fb:.2f}", "V": sci(v, 3), "rho": sci(r, 3),
            "metal": "aluminium" if best == "aluminum" else best, "table": sci(rho[best], 3)}


def pine() -> dict:
    """Your turn: the fraction of a pine block under fresh water."""
    rho = data(14)["density_kg_m3"]
    f = rho["pine"] / rho["water"]
    return {"pine": sci(rho["pine"], 3), "pct": sf(100 * f, 3), "frac": f}


def spec() -> dict:
    p, ice, mt, pn = floating_person(), iceberg(), which_metal(), pine()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a steel ship floats, but a steel nail sinks.",
              "why? (It is about the water each one pushes aside.)", "water pushes up on anything in it."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one upward force explains floating and sinking.", "do you feel lighter in a pool? (Yes.)",
               "the buoyant force and what decides float or sink."),
              [T("Explain where the buoyant force comes from."), T("Use Archimedes’ principle."),
               T("Find how much of a floating object is under water.")]),

        slide("k01", "concepts", "The buoyant force", 4,
              ("pressure grows with depth, so the bottom of a block is pushed harder than its top.",
               "do the side pushes matter? (No: they cancel.)", "deeper bottom, bigger push up."),
              [T("Water pushes on every side of a submerged object.", "c_fb"),
               T("The bottom is deeper, so it is pushed harder than the top.", "c_fb"),
               T("Net result: an upward force, the buoyant force $F_B$.", "c_fb")], diagram="d_buoy"),
        slide("k02", "concepts", "Archimedes’ principle", 4,
              ("imagine the object replaced by water: that water would just float in place, held up by F_B.",
               "does F_B depend on what the object is made of? (No: only on the water pushed aside.)",
               "push up = weight of water pushed aside."),
              [T("The buoyant force equals the weight of the fluid pushed aside:", "c_arch"),
               EQ("F_B = w_{fl} = \\rho_{fl}\\, V_{sub}\\, g"),
               T("$V_{sub}$: the volume below the surface.", level=1)]),
        slide("k03", "concepts", "Sink or float?", 3,
              ("compare the average density of the whole object with the fluid's.",
               "why does a steel ship float? (Its hull holds a lot of air, so its average density is low.)",
               "denser than the fluid sinks; less dense floats."),
              [T("Average density more than the fluid’s: it sinks.", "c_sink"),
               T("Less than the fluid’s: it floats.", "c_sink"),
               T("A steel ship floats because its hull holds so much air.", "c_sink")]),
        slide("k04", "concepts", "How much is under?", 3,
              ("a floating object sinks just until the water it pushes aside weighs as much as it does.",
               "ice in water: mostly under or mostly above? (Mostly under.)", "fraction under = density ratio."),
              [T("A floating object sinks until $F_B = w$:", "c_frac"),
               EQ("\\frac{V_{sub}}{V} = \\frac{\\rho_{obj}}{\\rho_{fl}}"),
               T("$V$: the whole volume of the object.", level=1)], diagram="d_ice"),
        slide("k05", "concepts", "Measuring density", 3,
              ("the weight lost in water is the weight of water pushed aside, which gives the volume.",
               "why weigh it twice? (Air gives the mass, water gives the volume.)", "weigh in air, then in water."),
              [T("Weigh it in air ($w$), then hanging in water ($w'$).", "c_measure"),
               T("The loss $w - w'$ is the weight of water pushed aside:", "c_measure"),
               EQ("\\rho_{obj} = \\frac{w}{w - w'}\\,\\rho_{water}")]),

        slide("e1a", "example", "Example 1: a floating person", 1,
              ("the book's Example 14.4.", "do we need her mass? (Guess, then see.)",
               "fraction under = density ratio."),
              [T(f"A {p['m']} kg woman floats in fresh water with {p['pct']}% of her volume under the surface."),
               T("Find her average density.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              (f"water is {p['rw']} kg/m³.", "what happens when she breathes out? (Density rises; she sinks "
               "lower.)", "her mass is not needed."),
              [EQ(f"\\rho = \\frac{{V_{{sub}}}}{{V}}\\,\\rho_{{water}} = ({p['f']})\\,\\rho_{{water}} = {p['rho']}"
                  "\\;\\mathrm{kg/m^3}", answer=True),
               T("Her mass is not needed: only the fraction under.")]),
        slide("e2a", "example", "Example 2: an iceberg", 1,
              ("our own example, with the book's densities.", "guess: what fraction hides under water?",
               "same rule, sea water this time."),
              [T(f"Ice: ${ice['ice']}$ kg/m³. Sea water: ${ice['sea']}$ kg/m³."),
               T("What fraction of an iceberg is under the surface?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("this is why icebergs are dangerous to ships.", "would it float higher in fresh water? (No: "
               "lower, fresh water is less dense.)", "most of an iceberg is hidden."),
              [EQ(f"\\frac{{V_{{sub}}}}{{V}} = \\frac{{\\rho_{{ice}}}}{{\\rho_{{sea}}}} = {ice['f']}", answer=True),
               T(f"About {ice['under']}% is hidden; only {ice['above']}% shows.")], diagram="d_ice"),
        slide("e3a", "example", "Example 3: what metal is it?", 1,
              ("our own example of the weigh-twice method.", "why does it weigh less in water? (F_B helps hold "
               "it up.)", "the loss of weight is the buoyant force."),
              [T(f"A metal block weighs {mt['w']} N in air and {mt['w2']} N hanging in water."),
               T("Find its density and name the metal.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"F_B = {mt['fb']} N, so the block's volume is {mt['V']} m³.", "is the answer exactly the table "
               "value? (Close: the weights have only 3 figures.)", "lost weight gives volume, then density."),
              [T(f"Buoyant force: $F_B = w - w' = {mt['fb']}$ N."),
               EQ(f"\\rho = \\frac{{w}}{{w - w'}}\\,\\rho_{{water}} = {mt['rho']}\\;\\mathrm{{kg/m^3}}",
                  answer=True),
               T(f"Closest in the table: {mt['metal']} (${mt['table']}$ kg/m³).")]),

        slide("y01", "example", "Your turn: a pine block", 2,
              ("same rule as the iceberg.", "more or less than half under? (Less.)", "density ratio."),
              [T(f"Pine has density ${pn['pine']}$ kg/m³."),
               T("What percentage of a floating pine block is under fresh water?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("pine is light wood.", "what would a block of oak do? (Float lower.)", "fraction under = ratio."),
              [EQ(f"\\frac{{V_{{sub}}}}{{V}} = \\frac{{\\rho_{{pine}}}}{{\\rho_{{water}}}} \\to {pn['pct']}\\%",
                  answer=True)], diagram="d_pine"),

        slide("z01", "close", "Summary", 2,
              ("next, section 14.7: fluids in motion.", "what decides sink or float? (Average density.)",
               "push up = weight of fluid pushed aside."),
              [T("$F_B$ = weight of the fluid pushed aside."), T("Denser than the fluid: sinks; less dense: floats."),
               T("Floating: fraction under $= \\rho_{obj}/\\rho_{fl}$."),
               T("Weighing in water gives an object’s volume.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book's "
               "Example 14.4.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain where the buoyant force comes from.", "Use Archimedes' principle.",
                   "Find how much of a floating object is under water."],
                  slides,
                  [claim("c_fb", "The buoyant force arises because pressure increases with depth: the upward push "
                                 "on the bottom exceeds the downward push on the top."),
                   claim("c_arch", "Archimedes' principle: F_B equals the weight of the fluid displaced."),
                   claim("c_sink", "An object sinks if its average density exceeds the fluid's and floats if it is "
                                   "less."),
                   claim("c_frac", "For a floating object V_sub/V_obj = rho_obj/rho_fl."),
                   claim("c_measure", "The apparent loss of weight in a fluid equals the weight of fluid "
                                      "displaced; this gives density.")],
                  [drawing("d_buoy", "buoyancy", "Pressure pushes harder on the bottom of a submerged block."),
                   drawing("d_ice", "floating", "Ice floating in sea water.", fraction=ice["frac"]),
                   drawing("d_pine", "floating", "A pine block floating in water.", fraction=pn["frac"])])
