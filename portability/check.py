"""Check pinned public routes and first matches without contacting GitHub."""
from pathlib import Path
import json
import re
from find import here, rows, search


def require(condition, detail):
    if not condition:
        raise SystemExit(f"Catalogue check failed: {detail}")


ids = {row["id"] for row in rows}
require(len(ids) == len(rows), "duplicate ID")
siblings = {"practical-ai-sales-workflows", "ai-for-commercial-teams",
            "sales-proof-bench", "portfolio", "sibling-projects"}
for row in rows:
    match = re.fullmatch(r"https://github.com/shaunmarsden/([a-z-]+)/blob/[a-f0-9]{40}/([\w./-]+)", row["url"])
    require(match, row["id"])
    repo, path = match.groups()
    require(".." not in Path(path).parts and not Path(path).is_absolute(), path)
    if repo == "practical-ai-adoption":
        require((here.parent / path).is_file(), path)
    else:
        require(repo in siblings, repo)
    require(row["limit"].strip(), row["id"])

cases = json.loads((here / "questions.json").read_text())
extra = json.loads((here / "integration.json").read_text())
require(len(cases) == 12 and len(extra) == 5, "unexpected question count")
for question, expected in cases + extra:
    hits = [r["id"] for r in search(question)]
    print(question, hits)
    require((hits[0] if hits else None) == expected, (question, expected, hits))
