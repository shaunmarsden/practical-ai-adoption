import unittest
from scenarios import calculate, inputs


class Ledger(unittest.TestCase):
    def test_hand_ledgers(self):
        for name, hours, cash, economic, payback in [
            ("growth", [4, 12, 20], [-280, -20, 480], 60, 3),
            ("slow", [3, 3, 6], [-310, -320, -240], -660, None),
            ("review", [4, 6, 6], [-280, -200, -120], -540, None),
            ("price", [4, 12, 20], [-280, -320, -120], -540, None),
            ("service", [6, 15, 21], [-400, -500, -600], -1020, None),
        ]:
            with self.subTest(case=name):
                result = calculate(inputs(name))
                rows = result["months"]
                self.assertEqual([r["redeployed_hours"] for r in rows], hours)
                self.assertEqual([r["cumulative_forecast_cash"] for r in rows], cash)
                self.assertEqual(result["net_of_cash_and_internal_cost"], economic)
                self.assertEqual(result["first_forecast_cash_break_even_month"], payback)
                self.assertEqual(result["verified_benefit"], 0)

    def test_cannot_also_remove_the_same_hours(self):
        case = inputs("service")
        case["months"][0]["avoidable_spend_hours"] = 1
        with self.assertRaises(ValueError):
            calculate(case)
