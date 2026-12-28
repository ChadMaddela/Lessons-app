"""Phase 7: code decides whether an AI rewording of a problem keeps every number, unit, label and given."""

from __future__ import annotations

from django.test import SimpleTestCase

from engine.problems import REGISTRY
from engine.problems.reword import check_reword

CABLE = ("A 550 N weight hangs from ring A. Cable AB pulls the ring up and to the left at 65° above the horizontal. "
         "Cable AC pulls it up and to the right at 60° above the horizontal. The ring is in equilibrium.")
LADDER = ("A uniform ladder AB is 4.5 m long and weighs 550 N. Its foot A rests on a rough floor and its top B "
          "leans on a smooth vertical wall. The ladder makes 70° with the floor and is just about to slip.")


class RewordTests(SimpleTestCase):
    def test_a_faithful_rewording_is_accepted(self):
        good = ("A 550 N sign is held at ring A. Cable AB tugs the ring up and to the left at 65° above the "
                "horizontal. Cable AC tugs it up and to the right at 60 degrees above the horizontal. The ring is "
                "in equilibrium.")
        self.assertEqual(check_reword(CABLE, good), [])
        ladder = ("A uniform ladder AB, 4.5 m long, weighs 550 N. Its foot A stands on a rough floor and its top B "
                  "rests against a smooth vertical wall. The ladder is at 70° to the floor and is just about to slip.")
        self.assertEqual(check_reword(LADDER, ladder), [])

    def test_changes_are_rejected(self):
        bad = {
            "number changed": CABLE.replace("550 N", "500 N"),
            "unit changed": CABLE.replace("550 N", "550 kN"),
            "number added": CABLE.replace("The ring", "The 2 kg ring"),
            "angle dropped": CABLE.replace(" at 60° above the horizontal", " above the horizontal"),
            "angles swapped": CABLE.replace("65°", "XX").replace("60°", "65°").replace("XX", "60°"),
            "directions swapped": CABLE.replace("the left", "XX").replace("the right", "the left").replace(
                "XX", "the right"),
            "label changed":CABLE.replace("Cable AC", "Cable AD"),
            "smooth became rough": LADDER.replace("smooth", "rough"),
            "given dropped": LADDER.replace("rough floor", "floor"),
            "given added": LADDER.replace("Its foot A rests", "Its pinned foot A rests"),
            "solved it": LADDER + " The friction is 57.7 N.",
            "empty": "",
            "much longer": LADDER * 3,
        }
        for name, text in bad.items():
            with self.subTest(name):
                self.assertNotEqual(check_reword(LADDER if "ladder" in text.lower() or not text else CABLE, text),
                                    [], name)

    def test_every_template_text_accepts_itself(self):
        for t in REGISTRY.values():
            for seed in range(5):
                text = t.generate(seed).text
                self.assertEqual(check_reword(text, text), [], t.id)
