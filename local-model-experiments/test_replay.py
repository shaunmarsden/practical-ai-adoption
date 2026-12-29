import unittest
from score import check, grade, HERE


class Replay(unittest.TestCase):
    def test_first(self):
        self.assertEqual(check(HERE / "first.jsonl"),
                         {("model", "wrong"): 7, ("model", "shape"): 1, ("rule", "exact"): 8})

    def test_parser_controls(self):
        for bad in ["{bad", "null", '{"answer":2}', '{"answer":"ok","answer":"no"}',
                    '{"answer":"ok","extra":0}', '"ok"']:
            self.assertEqual(grade(bad, "ok"), "shape")
        self.assertEqual(grade('{"answer":"ok"}', "ok"), "exact")
