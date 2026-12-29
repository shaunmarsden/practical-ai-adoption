"""Offline scoring without llama.cpp. No output repair."""
import json
import statistics
import sys
from pathlib import Path
from experiment import HERE, read, prompt, rule, DIGEST


def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("duplicate field")
    return dict(pairs)


def grade(raw, expected):
    try:
        data = json.loads(raw, object_pairs_hook=unique)
    except (ValueError, TypeError):
        return "shape"
    if not isinstance(data, dict) or set(data) != {"answer"} or type(data["answer"]) != str:
        return "shape"
    return "exact" if data["answer"] == expected else "wrong"


def check(path):
    meta, *rows = [json.loads(line) for line in path.read_text().splitlines()]
    cases, key = read("cases.json"), read("key.json")
    if meta["model_sha256"] != DIGEST or [r["case"] for r in rows] != [c[0] for c in cases]:
        raise ValueError("Unexpected model or missing, reordered or additional cases")
    counts = {}
    for (case, field, data), result in zip(cases, rows):
        if result["prompt"] != prompt(field, data) or result["rule"] != rule(field, data):
            raise ValueError("Input or deterministic route changed")
        scores = [grade(result[k], key[case]) for k in ("raw", "rule")]
        print(case, *scores)
        for k, value in zip(("model", "rule"), scores):
            counts[k, value] = counts.get((k, value), 0) + 1
    print("Median seconds", statistics.median(r["seconds"] for r in rows))
    print("Peak RSS (platform units)", max(r["peak_rss"] for r in rows))
    return counts


if __name__ == "__main__":
    print(check(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "first.jsonl"))
