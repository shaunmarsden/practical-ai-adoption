"""Monthly comparison of manual and AI-assisted delivery for one work pool."""

import argparse
import json
from fractions import Fraction
from pathlib import Path


def number(record, key):
    value = record[key]
    if type(value) not in (int, float):
        raise ValueError(f"{key} must be a non-negative number")
    try:
        result = Fraction(str(value))
    except ValueError:
        raise ValueError(f"{key} must be finite") from None
    if result < 0:
        raise ValueError(f"{key} must be non-negative")
    return result


def rate(record, key):
    value = number(record, key)
    if value > 1:
        raise ValueError(f"{key} must be between 0 and 1")
    return value


def minutes_per_accepted(route):
    acceptance = rate(route, "acceptance")
    if acceptance == 0:
        raise ValueError("acceptance must be positive")
    minutes = sum(number(route, f"{stage}_minutes")
                  for stage in ("production", "review", "rework"))
    return minutes / acceptance


def calculate(case):
    baseline = minutes_per_accepted(case["manual"])
    assisted = minutes_per_accepted(case["assisted"])
    setup_cash = number(case, "setup_cash")
    setup_internal = number(case, "setup_internal_cost")
    running = -setup_cash
    recurring_total = verified_total = forecast_total = internal_total = 0
    payback = None
    rows = []
    if not isinstance(case["months"], list) or not case["months"]:
        raise ValueError("provide at least one month")

    for index, month in enumerate(case["months"], start=1):
        output = number(month, "accepted_output")
        adopted = output * rate(month, "assisted_share")
        manual_hours = output * baseline / 60
        mixed_hours = ((output - adopted) * baseline + adopted * assisted) / 60
        released = manual_hours - mixed_hours - number(month, "extra_operating_hours")
        usable = max(0, released) * rate(month, "usable_share")
        redeployed = number(month, "redeployed_hours")
        spending_hours = number(month, "avoidable_spend_hours")
        if redeployed + spending_hours > usable:
            raise ValueError(f"month {index}: allocated hours exceed usable capacity")
        avoided = spending_hours * number(month, "avoidable_cost_per_hour")
        contribution = number(month, "incremental_contribution")
        if contribution and not redeployed:
            raise ValueError(f"month {index}: contribution requires redeployed hours")
        forecast = avoided + contribution
        verified = number(month, "verified_benefit")
        reference = month["verification_reference"]
        if not isinstance(reference, str) or (verified and not reference.strip()):
            raise ValueError(f"month {index}: verified benefit needs a reference")
        cash = number(month, "recurring_cash")
        internal = number(month, "recurring_internal_cost")
        recurring_total += cash
        verified_total += verified
        forecast_total += forecast
        internal_total += internal
        running += forecast - cash
        if payback is None and running >= 0:
            payback = index
        rows.append({
            "month": index, "accepted_output": output, "assisted_accepted": adopted,
            "baseline_hours": manual_hours, "mixed_delivery_hours": mixed_hours,
            "signed_hours_released": released, "usable_hours": usable,
            "redeployed_hours": redeployed, "spend_reduction_hours": spending_hours,
            "unallocated_usable_hours": usable - redeployed - spending_hours,
            "forecast_avoided_spend": avoided, "forecast_contribution": contribution,
            "verified_benefit": verified, "verification_reference": reference,
            "recurring_cash": cash, "recurring_internal_cost": internal,
            "cumulative_forecast_cash": running,
        })

    total_cash = setup_cash + recurring_total
    return {
        "name": case["name"], "manual_minutes_per_accepted": baseline,
        "assisted_minutes_per_accepted": assisted, "months": rows,
        "cash_cost": total_cash, "internal_cost": setup_internal + internal_total,
        "forecast_benefit": forecast_total, "verified_benefit": verified_total,
        "forecast_net_cash": running, "net_of_cash_and_internal_cost": running - setup_internal - internal_total,
        "verified_benefit_less_modelled_cash_cost": verified_total - total_cash,
        "first_forecast_cash_break_even_month": payback,
        "break_even_benefit_multiplier": total_cash / forecast_total if forecast_total else None,
    }


def display(value):
    if isinstance(value, Fraction):
        return float(value)
    raise TypeError(f"cannot serialise {type(value).__name__}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON array of cases")
    args = parser.parse_args()
    try:
        cases = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(cases, list) or not cases:
            raise ValueError("expected a non-empty JSON array")
        results = [calculate(case) for case in cases]
        print(json.dumps(results, default=display, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, OverflowError) as error:
        parser.exit(2, f"Model input error: {error}\n")


if __name__ == "__main__":
    main()
