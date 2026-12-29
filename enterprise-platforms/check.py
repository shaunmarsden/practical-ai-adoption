"""Local structural checks only. No web requests or platform calls."""
import re
from pathlib import Path

root = Path(__file__).resolve().parent
registry = (root / "sources.md").read_text()
ids = re.findall(r"^\| ([MGOA]\d+) \| \[.+?\]\(https://.+?\) \| (?:-|\d{4}-\d\d-\d\d) \|$", registry, re.M)
assert len(ids) == len(set(ids)) == 29
for path in root.glob("*.md"):
    text = path.read_text("ascii")
    assert set(re.findall(r"\b[MGOA]\d+\b", text)) <= set(ids)
    for link in re.findall(r"\]\((?!https://)([^)]+)\)", text):
        assert (root / link).is_file(), link
assert [180 + n * .04 for n in (2000, 4000)] == [260, 340]
assert 22 * 6 == 132
assert [300 + n * .025 for n in (10000, 16000, 20000)] == [550, 700, 800]
assert 150 + 10000 * .02 == 350
assert 45 * 6 == 270
print("29 source IDs, local links and fictional costs passed")
