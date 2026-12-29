"""Run the technical suites and verify both sides of the release gate."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "evaluation-engineering"


def run(*args, status=0):
    result = subprocess.run([sys.executable, *args], cwd=ROOT,
                            capture_output=True, text=True)
    if result.returncode != status:
        raise SystemExit(f"{args}: wanted {status}, got {result.returncode}\n"
                         f"{result.stdout}{result.stderr}")
    return result


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    for folder in ("architecture", "demonstrations", "evaluation-engineering",
                   "adoption-economics", "local-model-experiments"):
        tests = run("-m", "unittest", "discover", "-s", folder)
        print(folder, tests.stderr)
        require("Ran 0 tests" not in tests.stderr, "Empty suite")
    for folder in ("case-studies/engagements", "enterprise-platforms", "portability"):
        print(run(folder + "/check.py").stdout)
    evaluator = EVAL / "evaluate.py"
    control = json.loads(run(evaluator, "--candidate", "baseline.json").stdout)
    require(control["decision"] == "HUMAN REVIEW" and
            control["candidate"]["passed"] == control["candidate"]["observations"] == 12,
            "Unexpected healthy control")
    report = json.loads(run(evaluator, status=1).stdout)
    candidate = report["candidate"]
    require(report == json.loads((EVAL / "sample-report.json").read_text()) and
            report["decision"] == "HOLD" and candidate["passed"] == 5 and
            candidate["observations"] == 12 and candidate["limits"] == ["latency", "cost"],
            "Unexpected degraded replay")
    with tempfile.TemporaryDirectory() as directory:
        bad = Path(directory) / "empty.json"
        bad.write_text("[]")
        require("HOLD: invalid input" in run(evaluator, "--candidate", bad, status=2).stderr,
                "Invalid evidence accepted")
    require(run(EVAL / "monitor.py").stdout == (EVAL / "monitoring.jsonl").read_text(),
            "Monitoring sample changed")
    print("Healthy 0, degraded 1, invalid 2 and monitoring replay matched")


if __name__ == "__main__":
    main()
