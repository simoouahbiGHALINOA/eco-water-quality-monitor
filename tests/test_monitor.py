import unittest

from eco_water_quality_monitor import Range, Reading, evaluate

LIMITS = {
    "ph": Range(6.5, 8.5),
    "turbidity_ntu": Range(0, 5),
    "conductivity_us_cm": Range(0, 1000),
}


class MonitorTests(unittest.TestCase):
    def test_accepts_inclusive_limits(self) -> None:
        result = evaluate(Reading(6.5, 5, 1000), LIMITS)
        self.assertTrue(result.acceptable)
        self.assertEqual(result.out_of_range, ())

    def test_reports_outliers_and_rejects_invalid_limits(self) -> None:
        result = evaluate(Reading(9, 1, 400), LIMITS)
        self.assertEqual(result.out_of_range, ("ph",))
        with self.assertRaises(ValueError):
            evaluate(Reading(7, 1, 400), {"ph": Range(8, 6)})


if __name__ == "__main__":
    unittest.main()
