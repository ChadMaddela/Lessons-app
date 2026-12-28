"""Phase 7: the table of specifications is filled by code, and every total is exact."""

from __future__ import annotations

import random

from django.test import SimpleTestCase

from engine.tos import LEVELS, Topic, fill, largest_remainder


class TosTests(SimpleTestCase):
    def test_classic_example(self):
        topics = [Topic("1", "Force vectors", 6), Topic("2", "Particle equilibrium", 9), Topic("3", "Moments", 9),
                  Topic("4", "Rigid-body equilibrium", 12), Topic("5", "Friction", 6)]
        t = fill(topics, 50, {"easy": 30, "average": 50, "difficult": 20}, total_points=100)
        self.assertEqual([r.items for r in t["rows"]], [7, 11, 11, 14, 7])  # 50 x 6/42 = 7.14 ...
        self.assertEqual(t["columns"], {"easy": 15, "average": 25, "difficult": 10})
        self.assertEqual(t["points_each"], 2.0)
        numbers = [n for r in t["rows"] for lv in LEVELS for n in r.numbers[lv]]
        self.assertEqual(numbers, list(range(1, 51)))  # every item number once, in order

    def test_rows_and_columns_always_add_up(self):
        rng = random.Random(4)
        for _ in range(500):
            topics = [Topic(str(i), f"T{i}", rng.choice([0.5, 1, 1.5, 2, 3, 4.5, 6, 7])) for i in
                      range(rng.randint(1, 9))]
            total = rng.randint(1, 80)
            split = {lv: rng.choice([0, 5, 10, 20, 25, 30, 40, 50, 60]) for lv in LEVELS}
            if not sum(split.values()):
                continue
            t = fill(topics, total, split)
            rows = t["rows"]
            self.assertEqual(sum(r.items for r in rows), total)
            for r in rows:
                self.assertEqual(sum(r.cells.values()), r.items)
                self.assertTrue(all(v >= 0 for v in r.cells.values()))
            for lv in LEVELS:
                self.assertEqual(sum(r.cells[lv] for r in rows), t["columns"][lv])
                if split[lv] == 0:
                    self.assertEqual(t["columns"][lv], 0)

    def test_largest_remainder_and_bad_input(self):
        self.assertEqual(largest_remainder(10, [1, 1, 1]), [4, 3, 3])
        with self.assertRaises(ValueError):
            fill([], 10)
        with self.assertRaises(ValueError):
            fill([Topic("1", "x", 0)], 10)
        with self.assertRaises(ValueError):
            fill([Topic("1", "x", 1)], 10, {"easy": 0, "average": 0, "difficult": 0})
