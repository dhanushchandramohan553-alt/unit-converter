import unittest
from unittest.mock import patch

import converter


class TestConverter(unittest.TestCase):
    def test_length(self):
        self.assertAlmostEqual(converter.convert_length(1, "km", "m"), 1000)
        self.assertAlmostEqual(converter.convert_length(1, "inch", "cm"), 2.54)

    def test_weight(self):
        self.assertAlmostEqual(converter.convert_weight(1, "lb", "g"), 453.59237)

    def test_100_c_is_212_f(self):
        self.assertAlmostEqual(converter.convert_temperature(100, "C", "F"), 212)

    def test_absolute_zero_is_allowed(self):
        for value, unit in [(-273.15, "C"), (-459.67, "F"), (0, "K")]:
            self.assertAlmostEqual(converter.convert_temperature(value, unit, "K"), 0)

    def test_below_absolute_zero_is_rejected(self):
        for value, unit in [(-273.16, "C"), (-459.68, "F"), (-0.01, "K")]:
            with self.assertRaises(ValueError):
                converter.convert_temperature(value, unit, "K")

    def test_unknown_unit(self):
        with self.assertRaises(ValueError):
            converter.convert_length(1, "mile", "m")

    def test_bad_value_asks_again(self):
        with patch("builtins.input", side_effect=["abc", "nan", "5"]), \
                patch("builtins.print") as fake_print:
            self.assertEqual(converter.ask_value(), 5)
        self.assertEqual(fake_print.call_count, 2)


if __name__ == "__main__":
    unittest.main()
