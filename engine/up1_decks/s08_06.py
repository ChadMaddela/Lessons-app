"""8.06 Sources of Energy (OpenStax 8.5). Our own words. Book values come from assets/up1/data/ch08.json
(shares of world energy use; energies from the book's Table 8.1); every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "8.06"
TITLE = "Sources of Energy"


def car_vs_fuel() -> dict:
    """A 1000 kg car at 90 km/h (Table 8.1 lists 3.1 x 10^5 J) against one gallon of gasoline (1.2 x 10^8 J)."""
    e = data(8)["energies"]
    v = e["car_kmh"] / 3.6
    K = 0.5 * e["car_m"] * v * v
    return {"m": g(e["car_m"]), "kmh": g(e["car_kmh"]), "v": g(v), "K": sci(K, 2), "fuel": sci(e["gasoline_gal"], 2),
            "ratio": sf(e["gasoline_gal"] / float(f"{K:.2g}"), 2), "book": sci(e["book_car"], 2)}


def food() -> dict:
    """A day's food energy (Table 8.1: 1.2 x 10^7 J) as height for a person of assumed mass 70 kg: h = E / (m g)."""
    e, m = data(8)["energies"], data(8)["person_assumed"]["m"]
    G = data(8)["g"]
    w = m * G
    return {"E": sci(e["food_day"], 2), "m": g(m), "g": g(G), "w": g(w), "h": sci(e["food_day"] / w, 2),
            "hkm": sf(e["food_day"] / w / 1000, 2)}


def spec() -> dict:
    cf, fd = car_vs_fuel(), food()
    s = data(8)["shares"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("all the energy we use comes from a few sources and changes form.",
              "where does the energy in your breakfast come from? (The Sun, through plants.)",
              "energy changes form."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("name the forms and follow the changes.", "is coal renewable? (No.)", "forms and sources."),
              [T("Describe how energy changes from one form to another."),
               T("Tell renewable from non-renewable sources.")]),

        slide("k01", "concepts", "Forms of energy", 3,
              ("the same energy, many names.", "what form is stored in a battery? (Chemical.)",
               "many forms, one quantity."),
              [T("Thermal: random motion of atoms; heat when it flows.", "c_forms"),
               T("Chemical: stored in molecules, as in fuel and food.", "c_forms"),
               T("Electrical and radiant (light and other waves).", "c_forms"),
               T("Nuclear: released when some mass turns into energy.", "c_forms")]),
        slide("k02", "concepts", "Energy changes form", 3,
              ("follow the chain; at every step some becomes waste heat.", "a power station burns coal: name the "
               "steps. (Chemical, thermal, mechanical, electrical.)", "a chain of changes."),
              [T("Food to thermal energy and work in your body.", "c_change"),
               T("Sunlight to chemical energy in plants.", "c_change"),
               T("Coal to heat, to a turning turbine, to electricity.", "c_change"),
               T("The total stays the same; some always becomes waste heat.", "c_change")]),
        slide("k03", "concepts", "Renewable or not", 3,
              ("renewable: nature refills it quickly compared with our lifetime.", "is wind renewable? (Yes.)",
               "refilled quickly or used up."),
              [T("Non-renewable: fossil fuels (coal, oil, gas) and nuclear fuel.", "c_renew"),
               T("Renewable: hydro, wind, solar, biomass; geothermal lasts for ages.", "c_renew"),
               T("Burning fossil fuels releases CO₂, which warms the climate.", "c_renew")]),
        slide("k04", "concepts", f"World energy use, {s['year']}", 2,
              ("most of our energy still comes from fossil fuels.", "which share is smallest? (Nuclear.)",
               "mostly fossil fuels."),
              [T(f"Fossil fuels: {g(s['fossil'])}%.", "c_share"),
               T(f"Renewables: {g(s['renewable'])}%.", "c_share"),
               T(f"Nuclear: {g(s['nuclear'])}%.", "c_share")]),

        slide("e1a", "example", "Example 1: a car's energy", 2,
              ("compare kinetic energy with fuel energy.", "guess: how many times bigger is a gallon of fuel? "
               "(Hundreds.)", "½mv², then divide."),
              [T(f"A {cf['m']} kg car moves at {cf['kmh']} km/h."),
               T(f"One gallon (about {sf(data(8)['energies']['gal_L'], 2)} L) of gasoline holds about ${cf['fuel']}$ J."),
               T("How many times the car's kinetic energy is that?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              (f"the book's table lists ${cf['book']}$ J for this car.", "so why do cars need so much fuel? (Most "
               "goes to heat, drag and friction.)", "½mv² then divide."),
              [EQ(f"v = \\frac{{{cf['kmh']}}}{{3.6}} = {cf['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"K = \\tfrac{{1}}{{2}}({cf['m']})({cf['v']})^2 = {cf['K']}\\;\\mathrm{{J}}"),
               EQ(f"\\frac{{{cf['fuel']}}}{{{cf['K']}}} \\approx {cf['ratio']}", answer=True)]),

        slide("y01", "example", "Your turn: a day of food", 2,
              (f"the mass {fd['m']} kg is our own choice.", "could you really climb that high? (No: the body wastes "
               "most of it as heat.)", "h = E/mg."),
              [T(f"A day's food holds about ${fd['E']}$ J."),
               T(f"If all of it lifted a {fd['m']} kg person, how high would they rise?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("set mgh equal to the food energy.", "higher than a mountain? (Yes.)", "h = E/mg."),
              [EQ(f"h = \\frac{{E_{{\\mathrm{{food}}}}}}{{mg}} =\\frac{{{fd['E']}}}{{({fd['m']})({fd['g']})}} = {fd['h']}\\;\\mathrm{{m}}",
                  answer=True),
               T(f"About {fd['hkm']} km.")]),

        slide("z01", "close", "Summary", 2,
              ("next chapter: momentum and collisions.", "name two renewable sources. (Wind, solar.)",
               "energy changes form; the total stays."),
              [T("Energy takes many forms and changes between them."),
               T("The total is conserved; some always ends as waste heat."),
               T("Fossil fuels supply most of our energy; renewables are growing.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the shares are the book's world energy chart, "
               "and the energies come from its Table 8.1.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe energy transformations and conversions in general terms.",
                   "Explain what it means for an energy source to be renewable or nonrenewable."],
                  slides,
                  [claim("c_forms", "Energy appears as thermal, chemical, electrical, radiant and nuclear energy, "
                                    "among others."),
                   claim("c_change", "Energy is converted between forms with the total conserved; most final "
                                     "transformations produce waste heat."),
                   claim("c_renew", "Renewable sources are replenished on short time scales; fossil fuels and nuclear "
                                    "fuel are non-renewable; burning fossil fuels releases CO2."),
                   claim("c_share", "In 2010 fossil fuels supplied 80.6%, renewables 16.7% and nuclear 2.7% of world "
                                    "energy use (book figure).")],
                  [])
