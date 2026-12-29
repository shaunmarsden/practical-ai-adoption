"""Offline word overlap. No embeddings, network or generative answers."""
import json
from pathlib import Path
import re
import sys

here = Path(__file__).parent
rows = json.loads((here / "index.json").read_text())


def words(s):
    return set(re.findall("[a-z]+", s.lower())) - set(
        "a an the can what is do i who how where which after my to more".split())


def search(question):
    def score(row):
        return len(words(question) & words(row["problem"] + " " + row["capability"]))
    return sorted(filter(score, rows), key=lambda r: (-score(r), r["id"]))[:3]


if __name__ == "__main__":
    if sys.argv[1:]:
        for item in search(" ".join(sys.argv[1:])):
            print(item["id"], item["url"], item["limit"])
    else:
        for question, target in json.loads((here / "questions.json").read_text()):
            ids = [r["id"] for r in search(question)]
            print(question, target or "-", ",".join(ids) or "-", sep=" | ")
