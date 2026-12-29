"""Fictional three-month decisions. Run from any directory with Python 3.10+."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/financial-measurement"))
from model import calculate

RAMP = (30, 60, 80)
# Assisted share (%), extra orders, monthly sign-off limit, monthly cash charges.
CASES = {
    "growth": (RAMP, (4, 12, 20), 20, (100, 100, 100)),
    "slow": ((20, 20, 30), (4, 12, 20), 20, (100, 100, 100)),
    "review": (RAMP, (4, 12, 20), 6, (100, 100, 100)),
    "price": (RAMP, (4, 12, 20), 20, (100, 400, 400)),
    "service": (RAMP, (0, 0, 0), 20, (100, 100, 100)),
}


def inputs(name):
    shares, orders, limit, charges = CASES[name]
    months = []
    for share, demand, charge in zip(shares, orders, charges):
        # One hour per order. Only whole, staffed hours can be scheduled.
        assisted_outputs = 600 * share // 100
        released_minutes = assisted_outputs * 6 - 6 * 60
        slots = max(0, released_minutes // 120)
        sold = min(slots, demand, limit)
        months.append(dict(
            accepted_output=600, assisted_share=share / 100,
            extra_operating_hours=6, usable_share=0.5,
            redeployed_hours=slots if name == "service" else sold,
            avoidable_spend_hours=0, avoidable_cost_per_hour=0,
            incremental_contribution=30 * sold, verified_benefit=0,
            verification_reference="", recurring_cash=charge, recurring_internal_cost=60))
    return dict(name=name, setup_cash=300, setup_internal_cost=240, months=months,
                manual=dict(production_minutes=11, review_minutes=3, rework_minutes=2, acceptance=1),
                assisted=dict(production_minutes=4, review_minutes=4, rework_minutes=2, acceptance=1))


if __name__ == "__main__":
    for case in CASES:
        result = calculate(inputs(case))
        print(case, [m["cumulative_forecast_cash"] for m in result["months"]],
              result["net_of_cash_and_internal_cost"], result["first_forecast_cash_break_even_month"])
