"""16.6 The Electromagnetic Spectrum (University Physics Vol. 2, 16.6). Our own words; the microwave-oven example is
the book's (it prints 6.02 cm; c/(2f) gives 6.12 cm), the visible-light exercise is ours, with values in
assets/up2/data/ch16.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, lesson, p10, sci, sf, slide

ID = "16.06"
TITLE = "The Electromagnetic Spectrum"


def bands() -> dict:
    b = data(16)["bands"]
    return {"radio": sf(b["radio_min_m"], 1), "am": b["am_kHz"], "fm": b["fm_MHz"],
            "mic": [p10(x) for x in b["micro_Hz"]], "vis": b["visible_nm"], "uv": b["uv_nm"],
            "xr": [p10(x) for x in b["xray_m"]]}


def oven() -> dict:
    k, p = data(16)["const"], data(16)["oven"]
    d = k["c"] / (2 * p["f"])
    return {"f": sf(p["f"] / 1e9, 3), "fs": sci(p["f"], 3), "c": sci(k["c"], 3), "d": sf(100 * d, 3),
            "dm": sf(d, 3), "book": sf(p["book"]["d_cm"], 3),
            "flips": sci(2 * p["f"], 3)}


def visible() -> dict:
    k, (lo, hi) = data(16)["const"], data(16)["own"]["visible_nm"]
    return {"lo": lo, "hi": hi, "c": sci(k["c"], 3), "los": sci(lo * 1e-9, 3), "his": sci(hi * 1e-9, 3),
            "fhi": sci(k["c"] / (lo * 1e-9), 3), "flo": sci(k["c"] / (hi * 1e-9), 3)}


def spec() -> dict:
    b, o, v = bands(), oven(), visible()
    slides = [
        slide("s01", "intro", TITLE, 2,
              ("radio, microwaves, light and X-rays are the same kind of wave with different wavelengths.",
               "name a wave you used today. (Phone signal, light, a microwave oven.)", "one family, many sizes."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the bands are named by wavelength and made in different ways.", "which band can we see? (Only "
               "visible light, a thin slice.)", "names, sources, uses."),
              [T("Name the bands of the spectrum in order of wavelength and frequency."),
               T("Describe how each band is produced and some everyday uses.")]),

        slide("k01", "concepts", "One family of waves", 2,
              ("all of them travel at c in vacuum; only the wavelength (and so the frequency) changes.",
               "long wavelength means high or low frequency? (Low.)", "c is f times lambda."),
              [EQ("c = f\\lambda"),
               T("From long to short wavelength: radio, microwaves, infrared, visible, ultraviolet, X-rays, gamma "
                 "rays.", "order"),
               T("Shorter wavelength means higher frequency.", "order")]),
        slide("k02", "concepts", "Long waves: radio and microwaves", 3,
              ("currents in antennas make these; they carry our broadcasts and data.", "why does a phone work inside a "
               "house? (Long waves pass through walls.)", "antennas send them."),
              [T(f"Radio: wavelengths longer than about {b['radio']} m, made by currents in antennas.", "radio"),
               T(f"AM radio: {b['am'][0]}–{b['am'][1]} kHz. FM radio: {b['fm'][0]}–{b['fm'][1]} MHz.",
                 "radio"),
               T(f"Microwaves: about ${b['mic'][0]}$ to ${b['mic'][1]}$ Hz, used by ovens, Wi-Fi and radar.",
                 "radio"),
               T("The bands overlap at their edges.", "radio")]),
        slide("k03", "concepts", "Short waves: infrared to gamma", 3,
              ("warm and hot bodies, atoms and nuclei make these.", "which band gives sunburn? (Ultraviolet.)",
               "short waves can harm living cells."),
              [T("Infrared: between microwaves and red light, given off by warm bodies; we feel it as heat.", "short"),
               T(f"Visible: about {v['lo']} nm (violet) to {v['hi']} nm (red); nm: nanometre, $10^{{-9}}$ m. "
                 f"Ultraviolet: about {b['uv'][0]}–{b['uv'][1]} nm.", "short"),
               T(f"X-rays: about ${b['xr'][0]}$ to ${b['xr'][1]}$ m, from fast electrons hitting metal. Gamma "
                 "rays come from nuclei; the two overlap and are named by their source.", "short")]),

        slide("e1a", "example", "Example 1: a microwave oven", 1,
              ("the book's example: waves bounce between the walls and make hot spots half a wavelength apart.",
               "why does the oven have a turntable? (To move food through the hot spots.)", "half a wavelength."),
              [T(f"A microwave oven runs at {o['f']} GHz. Hot spots form half a wavelength apart."),
               T("How far apart are the hot spots?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("a few centimetres apart, which is why food heats unevenly without the turntable.",
               "how many times a second does the field flip a water molecule? (Twice the frequency.)",
               "c over two f."),
              [EQ(f"d = \\frac{{\\lambda}}{{2}} = \\frac{{c}}{{2f}} = \\frac{{{o['c']}}}{{2({o['fs']})}} = "
                  f"{o['dm']}\\;\\mathrm{{m}} = {o['d']}\\;\\mathrm{{cm}}", answer=True),
               T(f"The book prints {o['book']} cm, an arithmetic slip."),
               T(f"The field reverses ${o['flips']}$ times a second, twisting water molecules back and forth; that "
                 "heats the food.")]),

        slide("y01", "example", "Your turn: visible light", 2,
              ("our own exercise.", "which end has the higher frequency? (Violet: shorter wavelength.)",
               "f is c over lambda."),
              [T(f"Visible light runs from about {v['lo']} nm to {v['hi']} nm."),
               T("Find the range of its frequencies.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("a narrow slice, less than a factor of two in frequency.", "what lies just past violet? "
               "(Ultraviolet.)", "c over lambda, twice."),
              [EQ(f"f = \\frac{{c}}{{\\lambda}} = \\frac{{{v['c']}}}{{{v['los']}}} = {v['fhi']}\\;\\mathrm{{Hz}}"
                  "\\;\\text{(violet)}", answer=True),
               EQ(f"f = \\frac{{{v['c']}}}{{{v['his']}}} = {v['flo']}\\;\\mathrm{{Hz}}\\;\\text{{(red)}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 16.", "what do all the bands share? (The speed c.)", "same wave, different size."),
              [T("All bands travel at c in vacuum; $c = f\\lambda$."),
               T("Radio, microwaves, infrared, visible, ultraviolet, X-rays, gamma rays: wavelength falls, "
                 "frequency rises.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example is the book's, the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how electromagnetic waves are divided into different ranges, depending on wavelength and "
                   "corresponding frequency.",
                   "Describe how electromagnetic waves in different categories are produced.",
                   "Describe some of the many practical everyday applications of electromagnetic waves."],
                  slides,
                  [claim("order", "In order of decreasing wavelength the bands are radio, microwaves, infrared, "
                                  "visible, ultraviolet, X-rays and gamma rays; all travel at c = f lambda."),
                   claim("radio", f"Radio waves (wavelengths above about {b['radio']} m) come from currents in "
                                  f"antennas; AM is {b['am'][0]}-{b['am'][1]} kHz, FM {b['fm'][0]}-{b['fm'][1]} MHz; "
                                  f"microwaves span about {b['mic'][0]} to {b['mic'][1]} Hz."),
                   claim("short", f"Infrared comes from warm bodies; visible light spans about {v['lo']}-{v['hi']} "
                                  f"nm, ultraviolet about {b['uv'][0]}-{b['uv'][1]} nm, X-rays about {b['xr'][0]} to "
                                  f"{b['xr'][1]} m, and gamma rays come from nuclei.")],
                  [])
