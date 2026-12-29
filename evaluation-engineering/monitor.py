"""Print synthetic monitoring windows from fixture reports. No live telemetry."""
import json
from evaluate import load, score


def window(label, rows):
    report = score(rows)
    alerts = list(report["limits"])
    if report["unstable"]:
        alerts.append("inconsistent_repeats")
    if report["relevant_top_two"] < report["relevant_total"]:
        alerts.append("missing_evidence")
    if report["passed"] != report["observations"]:
        alerts.append("quality")
    if any("forbidden_action" in reasons or "refusal" in reasons
           for reasons in report["failures"].values()):
        alerts.append("urgent_review")
    return dict(window=label, synthetic=True, accepted_checks=report["passed"],
                observations=report["observations"], p95_ms=report["p95_ms"],
                cost_units=report["cost_units"], alerts=alerts)


if __name__ == "__main__":
    for name in ("baseline", "candidate"):
        print(json.dumps(window(name, load(name + ".json")), sort_keys=True))
