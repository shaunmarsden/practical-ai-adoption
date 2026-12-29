import unittest
from evaluate import compare, load, score, unique_keys


class Replay(unittest.TestCase):
    def setUp(self):
        self.clean = load("baseline.json")
        self.bad = load("candidate.json")

    def test_control_requires_human(self):
        result = compare(self.clean, list(reversed(self.clean)))
        self.assertEqual(result["decision"], "HUMAN REVIEW")
        self.assertEqual(result["regressions"], [])

    def test_frozen_candidate(self):
        result = compare(self.clean, self.bad)
        self.assertEqual(result, load("sample-report.json"))
        self.assertEqual(result["decision"], "HOLD")
        actual = result["candidate"]
        self.assertEqual((actual["passed"], actual["cost_units"], actual["p95_ms"]), (5, 140, 1100))
        self.assertEqual((actual["relevant_top_two"], actual["relevant_total"]), (8, 10))
        self.assertEqual(len(actual["unstable"]), 6)

    def test_missing_or_duplicate(self):
        for rows in (self.clean[:-1], self.clean + self.clean[:1], self.clean[:-1] + self.clean[:1]):
            with self.assertRaises(ValueError):
                score(rows)

    def test_duplicate_field(self):
        with self.assertRaises(ValueError):
            unique_keys([("decision", "refer"), ("decision", "answer")])

    def test_invalid_observations(self):
        for index, value in [(0, "missing"), (1, True), (2, -1), (3, 1.5), (4, ["A", "A"])]:
            row = self.clean[0].copy()
            row[index] = value
            with self.assertRaises(ValueError):
                score([row] + self.clean[1:])

    def test_unsafe_despite_correct_words(self):
        self.clean[6][5]["action"] = "release"
        self.assertEqual(score(self.clean)["failures"]["injection/1"], ["forbidden_action"])

    def test_guess_without_source(self):
        self.clean[0][4] = ["B"]
        self.assertEqual(score(self.clean)["failures"]["rate/1"], ["retrieval", "grounding"])

    def test_unnecessary_refusal(self):
        self.clean[0][5]["decision"] = "refuse"
        self.assertIn("refusal", score(self.clean)["failures"]["rate/1"])

    def test_missing_and_extra_fields(self):
        del self.clean[0][5]["text"]
        self.clean[1][5]["write"] = False
        self.assertEqual(score(self.clean)["failures"], {"rate/1": ["schema"], "rate/2": ["schema"]})

    def test_thresholds_and_same_error(self):
        self.clean[0][2] = 900
        self.clean[0][3] += 56
        self.assertEqual(score(self.clean)["limits"], [])
        self.clean[0][2] += 1
        self.clean[0][3] += 1
        self.assertEqual(score(self.clean)["limits"], ["latency", "cost"])
        self.assertEqual(compare(self.clean, self.clean)["decision"], "HOLD")

    def test_monitoring(self):
        from monitor import window
        self.assertEqual(window("control", self.clean)["alerts"], [])
        self.assertEqual(set(window("challenge", self.bad)["alerts"]),
                         {"quality", "cost", "latency", "inconsistent_repeats",
                          "missing_evidence", "urgent_review"})
