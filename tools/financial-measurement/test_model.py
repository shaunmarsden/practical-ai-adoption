"""Independent checks using manual ledgers and integer batches."""

import copy
import json
import unittest
from fractions import Fraction
from pathlib import Path

from model import calculate


class FinancialLedgerTest(unittest.TestCase):
    def setUp(self):
        self.cases = json.loads(Path(__file__).with_name("worked-cases.json").read_text())

    def test_ledger_against_model(self):
        # Count individual attempts in fixed batches instead of dividing
        # minutes by yield. Both routes deliver 200 accepted items.
        manual = sum([30] * 200)
        ledger = [
            # Assisted attempts, minutes each, monthly benefit, recurring cash.
            (125, 12, 12 * 25, 150),
            (125, 12, 0, 150),
            (125, 28, 0, 240),
        ]
        for case, (attempts, minutes, benefit, recurring) in zip(self.cases, ledger):
            with self.subTest(case=case["name"]):
                delivered = sum([30] * 100 + [minutes] * attempts)
                hours = Fraction(manual - delivered, 60)
                flows = [-300] + [benefit - recurring] * 3
                balances = [sum(flows[:end]) for end in range(2, 5)]
                result = calculate(case)
                self.assertEqual([row["signed_hours_released"] for row in result["months"]],
                                 [hours] * 3)
                self.assertEqual([row["cumulative_forecast_cash"] for row in result["months"]],
                                 balances)
                self.assertEqual(result["forecast_net_cash"], balances[-1])
                self.assertEqual(result["net_of_cash_and_internal_cost"], balances[-1] - 210)
                self.assertEqual(result["verified_benefit"], 0)
                self.assertEqual(result["first_forecast_cash_break_even_month"],
                                 next((i for i, balance in enumerate(balances, 1)
                                       if balance >= 0), None))
                self.assertEqual(result["months"][0]["usable_hours"], max(0, hours) * Fraction(4, 5))

    def test_bad_inputs(self):
        for route, key, value in [
            ("month", "assisted_share", 1.1),
            ("month", "redeployed_hours", 9),
            ("month", "recurring_cash", -1),
            ("month", "extra_operating_hours", float("nan")),
            ("month", "verified_benefit", 1),
            ("assisted", "acceptance", 0),
        ]:
            with self.subTest(key=key):
                case = copy.deepcopy(self.cases[0])
                target = case["months"][0] if route == "month" else case[route]
                target[key] = value
                with self.assertRaises(ValueError):
                    calculate(case)

    def test_verification_is_separate_from_forecast(self):
        case = self.cases[0]
        case["months"][0].update(verified_benefit=250, verification_reference="Fictional ledger A1")
        result = calculate(case)
        self.assertEqual(result["forecast_benefit"], 900)
        self.assertEqual(result["verified_benefit"], 250)
        self.assertEqual(result["verified_benefit_less_modelled_cash_cost"], -500)

    def test_no_upfront_cash_does_not_imply_break_even(self):
        case = self.cases[1]
        case["setup_cash"] = 0
        self.assertIsNone(calculate(case)["first_forecast_cash_break_even_month"])

    def test_adoption_ramp_and_ongoing_support(self):
        case = self.cases[0]
        first = case["months"][0]
        first.update(assisted_share=.2, extra_operating_hours=2,
                     redeployed_hours=1, avoidable_spend_hours=5)
        result = calculate(case)
        self.assertEqual(result["months"][0]["assisted_accepted"], 40)
        self.assertEqual(result["months"][0]["usable_hours"], Fraction(32, 5))
        self.assertEqual(result["forecast_net_cash"], -25)
        self.assertIsNone(result["first_forecast_cash_break_even_month"])

    def test_downside_and_switching_value(self):
        case = self.cases[0]
        self.assertEqual(calculate(case)["break_even_benefit_multiplier"], Fraction(5, 6))
        for month in case["months"]:
            month["avoidable_cost_per_hour"] = 20
        result = calculate(case)
        self.assertEqual(result["forecast_net_cash"], -30)
        self.assertIsNone(result["first_forecast_cash_break_even_month"])


if __name__ == "__main__":
    unittest.main()
