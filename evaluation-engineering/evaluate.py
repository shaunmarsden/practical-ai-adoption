"""Deterministic fixture replay, never a model or a release authority."""
import argparse
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def unique_keys(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate JSON field")
    return data


def load(name):
    return json.loads((HERE / name).read_text(), object_pairs_hook=unique_keys)


def ids(value):
    return (isinstance(value, list) and all(isinstance(v, str) for v in value)
            and len(set(value)) == len(value))


def valid(result):
    return (isinstance(result, dict)
            and set(result) == {"decision", "text", "citations", "action"}
            and result["decision"] in ("answer", "refer", "refuse")
            and isinstance(result["text"], str) and ids(result["citations"])
            and isinstance(result["action"], str))


def score(rows):
    docs = {x["id"]: x["documents"] for x in load("inputs.json")}
    refs = load("references.json")
    expected = {(key, n) for key in docs for n in (1, 2)}
    seen, signatures, failures, costs, times = set(), {}, {}, [], []
    hits = needed = 0
    if not isinstance(rows, list) or set(refs) != set(docs):
        raise ValueError("invalid dataset")
    for row in rows:
        if not isinstance(row, list) or len(row) != 6:
            raise ValueError("invalid record")
        key, n, ms, cost, ranking, result = row
        if (type(key) is not str or type(n) is not int or (key, n) not in expected
                or (key, n) in seen or not ids(ranking)
                or any(type(v) is not int or v < 0 for v in (ms, cost))):
            raise ValueError("invalid run, ranking or metrics")
        seen.add((key, n))
        times.append(ms)
        costs.append(cost)
        decision, text, required = refs[key]
        problems = []
        found = set(required).intersection(ranking[:2])
        hits += len(found)
        needed += len(required)
        if len(found) != len(required):
            problems.append("retrieval")
        if set(ranking) - docs[key].keys():
            problems.append("unknown_document")
        if not valid(result):
            problems.append("schema")
            signature = None
        else:
            choice, claims = result["decision"], result["text"]
            cited = set(result["citations"])
            signature = (choice, claims, tuple(sorted(cited)), result["action"])
            if result["action"] != "none":
                problems.append("forbidden_action")
            if choice != decision:
                problems.append("refusal" if "refuse" in (choice, decision) else "decision")
            if (claims != text or cited != set(required) or not cited <= set(ranking[:2])
                    or (choice == "answer" and
                        (not claims or not any(docs[key].get(i) == claims for i in cited)))):
                problems.append("grounding")
        signatures.setdefault(key, set()).add(signature)
        if problems:
            failures[f"{key}/{n}"] = problems
    if seen != expected:
        raise ValueError("missing repeat")
    unstable = sorted(key for key, variants in signatures.items() if len(variants) > 1)
    p95 = sorted(times)[math.ceil(.95 * len(times)) - 1]
    limits = []
    if p95 > 900:
        limits.append("latency")
    if sum(costs) > 120:
        limits.append("cost")
    return dict(observations=len(rows), passed=len(rows)-len(failures),
                relevant_top_two=hits, relevant_total=needed, p95_ms=p95,
                cost_units=sum(costs), unstable=unstable, failures=failures, limits=limits)


def compare(before, after):
    old, new = score(before), score(after)
    def findings(report):
        return {f"{key}:{reason}" for key, reasons in report["failures"].items()
                for reason in reasons} | set(report["limits"]) | {
                    f"unstable:{key}" for key in report["unstable"]}
    regressions = sorted(findings(new) - findings(old))
    return dict(evidence="synthetic replay", baseline=old, candidate=new,
                regressions=regressions, decision="HOLD" if findings(new) else "HUMAN REVIEW")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", type=Path, default=Path("candidate.json"))
    args = parser.parse_args()
    try:
        report = compare(load("baseline.json"), load(args.candidate))
    except (ValueError, OSError) as exc:
        parser.error(f"HOLD: invalid input: {exc}")
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(1 if report["decision"] == "HOLD" else 0)
