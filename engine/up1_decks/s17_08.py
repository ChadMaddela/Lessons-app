"""17.8 The Doppler Effect (OpenStax 17.8). Our own words and drawings. Book values come from
assets/up1/data/ch17.json; every number on a slide is computed below. The book rounds the approaching shift to
17.0 Hz; unrounded it is 17.2 Hz."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "17.08"
TITLE = "The Doppler Effect"


def train() -> dict:
    """The book's example: a train horn of f_s moving at v_s past a listener at rest, sound speed v.
    Approaching f = f_s v / (v - v_s); receding f = f_s v / (v + v_s). The engineer, moving with the horn, hears f_s."""
    dp = data(17)["doppler"]
    fs, vs, v = dp["fs"], dp["vs"], dp["v"]
    up, down = fs * v / (v - vs), fs * v / (v + vs)
    return {"fs": g(fs), "vs": sf(vs, 3), "v": g(v), "vm": sf(v - vs, 3), "vp": sf(v + vs, 3),
            "up": sf(up, 3), "down": sf(down, 3), "dup": sf(up - fs, 3), "ddown": sf(fs - down, 3)}


def driver() -> dict:
    """Our exercise: a listener driving at v_o toward a siren at rest: f = f_s (v + v_o) / v."""
    o, a = data(17)["own"], data(17)["speakers"]
    fs, vo, v = o["amb_fs"], o["amb_vo"], a["v"]
    return {"fs": g(fs), "vo": sf(vo, 3), "v": sf(v, 3), "vp": sf(v + vo, 3), "f": sf(fs * (v + vo) / v, 3)}


def spec() -> dict:
    tr, dr = train(), driver()
    slides = [
        slide("s01", "intro", TITLE, 2, ("an ambulance passes: its siren drops in pitch the moment it goes by.",
              "does the siren itself change its note? (No: only what you hear.)", "motion changes the heard pitch."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("why the pitch shifts, and one formula for every case.", "toward you: higher or lower? (Higher.)",
               "toward = higher, away = lower."),
              [T("Explain why a moving source or listener changes the heard frequency."),
               T("Find the observed frequency for a moving source and a moving observer.")]),

        slide("k01", "concepts", "A moving source", 3,
              ("each crest starts from where the source was when it sent it; the source chases its own crests.",
               "in front of the source, are crests closer or farther apart? (Closer.)", "bunched ahead, spread "
               "behind."),
              [T("Crests bunch up ahead of a moving source: shorter λ, higher $f$.", "c_source"),
               T("Behind it they spread out: longer λ, lower $f$.", "c_source"),
               T("The sound still moves at $v$ through the air.", "c_source")], diagram="d_dop"),
        slide("k02", "concepts", "A moving observer", 2,
              ("a listener moving toward the source meets the crests more often.", "running away from a speaker: "
               "do you meet crests more or less often? (Less.)", "meet crests faster = higher f."),
              [T("Toward the source: crests arrive more often, higher $f$.", "c_observer"),
               T("Away from it: less often, lower $f$.", "c_observer"),
               T("Here λ is unchanged; only the rate of meeting crests changes.", "c_observer")]),
        slide("k03", "concepts", "One formula", 3,
              ("pick the top and bottom signs separately: each motion toward the other raises the frequency.", "source moving toward you: "
               "which sign in the bottom? (Minus: a smaller bottom, a bigger f.)", "observer toward: + on top; source toward: − below."),
              [EQ("f_o = f_s\\,\\frac{v \\pm v_o}{v \\mp v_s}"),
               T("$v$: speed of sound; $v_o$: observer; $v_s$: source.", "c_formula"),
               T("On top: + if the observer moves toward the source, − if away.", "c_formula"),
               T("Below: − if the source moves toward the observer, + if away.", "c_formula")]),

        slide("e1a", "example", "Example: a train horn", 2,
              ("the book's example.", "who hears the horn's own frequency? (The engineer, who moves with it.)",
               "source moves, observer at rest."),
              [T(f"A train sounds a {tr['fs']} Hz horn while moving at {tr['vs']} m/s."),
               T(f"Sound travels at {tr['v']} m/s."),
               T("What does a listener at rest hear as the train comes, and as it goes?")]),
        slide("e1b", "example", "Example: solution", 3,
              (f"a rise of {tr['dup']} Hz and a drop of {tr['ddown']} Hz: not symmetric. The book rounds the rise "
               "a little.", "what does the engineer hear? (The horn's own frequency.)", "minus coming, plus going."),
              [EQ(f"f_{{\\mathrm{{in}}}} = {tr['fs']}\\,\\frac{{{tr['v']}}}{{{tr['v']} - {tr['vs']}}} = "
                  f"{tr['up']}\\;\\mathrm{{Hz}}", answer=True),
               EQ(f"f_{{\\mathrm{{out}}}} = {tr['fs']}\\,\\frac{{{tr['v']}}}{{{tr['v']} + {tr['vs']}}} = "
                  f"{tr['down']}\\;\\mathrm{{Hz}}", answer=True),
               T(f"The engineer, riding with the horn, hears {tr['fs']} Hz.", "c_formula")]),

        slide("y01", "example", "Your turn: driving to the siren", 2,
              ("our own exercise: now the observer moves and the source is still.", "which sign on top? (Plus: "
               "moving toward.)", "v_s = 0."),
              [T(f"A siren at rest sounds at {dr['fs']} Hz."),
               T(f"You drive toward it at {dr['vo']} m/s; sound travels at {dr['v']} m/s."),
               T("What frequency do you hear?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the bottom is just v, since the source is still.", "and after you pass it? (v − v_o on top: "
               "lower.)", "f = f_s(v + v_o)/v."),
              [EQ(f"f_o = {dr['fs']}\\,\\frac{{{dr['v']} + {dr['vo']}}}{{{dr['v']}}} = {dr['f']}\\;\\mathrm{{Hz}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: sources faster than sound.", "both still: any shift? (No.)", "each motion toward the other raises f."),
              [T("Motion toward the other: higher $f$. Away: lower $f$."),
               T("$f_o = f_s(v \\pm v_o)/(v \\mp v_s)$; upper signs for motion toward."),
               T("A moving source changes λ; a moving observer changes the rate of meeting crests.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              (f"text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's; "
               f"the exercise is ours. The book rounds the rise to a slightly smaller value; we give {tr['dup']} Hz.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the change in observed frequency as a moving source of sound approaches or departs from "
                   "a stationary observer.",
                   "Explain the change in observed frequency as an observer moves toward or away from a stationary "
                   "source of sound."],
                  slides,
                  [claim("c_source", "A source moving through the medium bunches its wave crests ahead of it and "
                                     "spreads them behind, so observers ahead hear a higher frequency."),
                   claim("c_observer", "An observer moving toward a source meets crests more often and hears a "
                                       "higher frequency; moving away, a lower one."),
                   claim("c_formula", "The observed frequency is f_o = f_s (v +- v_o)/(v -+ v_s), with the upper sign "
                                      "for motion toward each other.")],
                  [drawing("d_dop", "doppler", "Crests from a source moving right: bunched ahead, spread behind.",
                           ratio=0.5)])
