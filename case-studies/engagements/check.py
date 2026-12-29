"""Reconcile the fictional packs with the existing model. Run from any directory."""

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE.parents[1] / "tools/financial-measurement/model.py"


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: got {actual}, expected {expected}")


def main():
    # Separate calculations from the narrative assumptions, in GBP and hours.
    expected = {
        "B1": (30 * 8 / 60 - 2, -210, -210 - 8 * 35, 0),
        "B2": (-30 * 2 / 60 - 2, -210, -210 - 8 * 35, 0),
        "K1": (300 * 6 / 60 - 6, 4 * 4 * 25 - 280, 120 - 18 * 25, 16),
        "K2": (300 * 6 / 60 - 6, -280, -280 - 18 * 25, 0),
        "M1": (600 * 4 / 60 - 10, -2900, -2900 - 70 * 40, 0),
        "M2": (-600 * 3 / 60 - 10, -2900, -2900 - 70 * 40, 0),
    }
    results = json.loads(subprocess.check_output(
        [sys.executable, MODEL, HERE / "scenarios.json"]
    ))
    check(len(results), len(expected), "scenario count")
    for result in results:
        key = result["name"].split()[0]
        month, = result["months"]
        check((month["signed_hours_released"], result["forecast_net_cash"],
               result["net_of_cash_and_internal_cost"], month["spend_reduction_hours"]),
              expected.pop(key), key)
        check(result["verified_benefit"], 0, key)
        check(result["first_forecast_cash_break_even_month"],
              1 if key == "K1" else None, key)
    check(42 + 10 + 5 + 3, 60, "Bramble holds")
    check(480 + 70 + 30 + 20, 600, "Kestrel returns")
    check([blocks * 100 - 280 for blocks in range(5)],
          [-280, -180, -80, 20, 120], "whole blocks")
    check((48 + 1092, 48 / 80, 1092 / 1120), (1140, .6, .975), "Mere groups")
    count = 0
    for path in HERE.glob("*.md"):
        text = path.read_text(encoding="ascii")
        for target in re.findall(r"\]\((?!https:)([^)]+)\)", text):
            check((HERE / target).is_file(), True, target)
            count += 1
    print(f"Passed: six forecasts, four arithmetic checks, {count} local links")


if __name__ == "__main__":
    main()
