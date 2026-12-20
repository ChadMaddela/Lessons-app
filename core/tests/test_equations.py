"""Equation conversion (engine.omml): unit powers must not swallow the braces around them."""

from django.test import SimpleTestCase

from engine import omml


def text(latex: str) -> str:
    return "".join(omml.latex_to_omath(latex).itertext()).replace(" ", " ").replace("\xa0", "")


class UnitPowerTests(SimpleTestCase):
    def test_power_inside_fraction_keeps_fraction_closed(self):
        out = omml.prepare_latex(r"\frac{\mathrm{g}}{\mathrm{cm^3}} \times 2")
        self.assertIn(r"\text{cm}^{3}} \times 2", out)

    def test_two_units_with_powers(self):
        self.assertEqual(text(r"1\;\mathrm{m^3} = (100\;\mathrm{cm})^3"), "1 m3=(100 cm)3")

    def test_braced_and_middle_powers(self):
        self.assertEqual(text(r"Q = 3\;\mathrm{m^{3}/s}"), "Q=3 m3/s")
        self.assertEqual(text(r"a = 2\;\mathrm{m/s^2}"), "a=2 m/s2")
