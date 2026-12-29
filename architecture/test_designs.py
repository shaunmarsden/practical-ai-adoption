"""Run with python3 -m unittest discover -s architecture -v."""
import unittest
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from decimal import Decimal

from policy_examples import Message, Queue, ReadBudget, Section, cosine, lookup, release_allowed, token_cost


class Designs(unittest.TestCase):
    def test_nearest_is_wrong_code(self):
        vectors = {"LA-170": (5, 0), "LA-17": (4, 3)}
        scores = {code: cosine((1, 0), vec) for code, vec in vectors.items()}
        self.assertEqual(max(scores, key=scores.get), "LA-170")
        self.assertAlmostEqual(scores["LA-17"], 0.8)

    def test_bad_vectors(self):
        for vec in [(0, 0), (1,), (1, float("nan"))]:
            with self.assertRaises(ValueError):
                cosine((1, 0), vec)

    def test_exact_code_and_revision(self):
        records = [Section("LA-170", 3, "west", "flat"),
                   Section("LA-17", 2, "west", "flat"),
                   Section("LA-17", 3, "west", "cradle")]
        self.assertEqual(lookup(records, "LA-17", 3, {"west"}), "cradle")

    def test_revoked_rights_despite_retained_passage(self):
        records = [Section("LA-17", 3, "west", "cradle")]
        self.assertIsNotNone(lookup(records, "LA-17", 3, {"west"}))
        self.assertIsNone(lookup(records, "LA-17", 3, set()))

    def test_conflict_and_missing(self):
        records = [Section("LA-17", 3, "west", text) for text in ["flat", "cradle"]]
        for candidates in [records, [], [replace(records[0], text=" ")]]:
            self.assertIsNone(lookup(candidates, "LA-17", 3, {"west"}))

    def test_event_id_alone_is_insufficient(self):
        deliveries = [("E8", "Q41"), ("E9", "Q41")]
        self.assertEqual(len(set(event for event, _ in deliveries)), 2)
        queue = Queue()
        self.assertEqual([queue.reserve(q, 6, 6, ["East"]) for _, q in deliveries],
                         [True, False])

    def test_concurrent_reservations(self):
        queue = Queue()
        with ThreadPoolExecutor(10) as pool:
            results = list(pool.map(lambda _: queue.reserve("Q41", 6, 6, ["East"]), range(10)))
        self.assertEqual(sum(results), 1)

    def test_stale_or_ambiguous(self):
        queue = Queue()
        self.assertFalse(queue.reserve("Q41", 5, 6, ["East"]))
        self.assertFalse(queue.reserve("Q41", 6, 6, ["East", "West"]))
        self.assertEqual(queue.states, {})

    def test_unknown_outcome(self):
        queue = Queue()
        self.assertTrue(queue.reserve("Q41", 6, 6, ["East"]))
        self.assertTrue(queue.transition("Q41", "unknown"))
        self.assertFalse(queue.reserve("Q41", 6, 6, ["East"]))
        self.assertFalse(queue.transition("Q41", "pending"))
        self.assertTrue(queue.transition("Q41", "confirmed"))
        self.assertFalse(queue.transition("Q41", "unknown"))

    def test_approval_scope(self):
        msg = Message("C2", "P8", 7, "15:00", 100)
        valid = (90, True, ["F7"], {"F7"})
        self.assertTrue(release_allowed(msg, msg, *valid))
        for field, value in dict(case="C3", recipient="P9", revision=8,
                                 text="16:00", expiry=101).items():
            self.assertFalse(release_allowed(msg, replace(msg, **{field: value}), *valid))
        for args in [(100, True, ["F7"]), (90, False, ["F7"]),
                     (90, True, ["F8"]), (90, True, [])]:
            self.assertFalse(release_allowed(msg, msg, *args, {"F7"}))

    def test_semantic_limit(self):
        # Even a matching approval cannot prove that a statement is true.
        bad = Message("C2", "P8", 7, "Refund guaranteed", 100)
        self.assertTrue(release_allowed(bad, bad, 90, True, ["F7"], {"F7"}))

    def test_untrusted_request(self):
        for action, subject in [("award", "A"), ("status", "B")]:
            budget = ReadBudget("A", 5)
            self.assertFalse(budget.admit(action, "P6", subject, {(action, "P6")}, 1, 1))
            self.assertEqual(budget.remaining, 5)

    def test_limits(self):
        grants = {("alias", str(i)) for i in range(4)}
        budget = ReadBudget("A", 10)
        self.assertEqual([budget.admit("alias", str(i), "A", grants, i, 1)
                          for i in range(4)], [True, True, True, False])
        for ref, access, elapsed, cost in [("0", grants, 2, 1), ("1", set(), 2, 1),
                                          ("1", grants, 10, 1), ("1", grants, 2, 3)]:
            budget = ReadBudget("A", 3)
            self.assertTrue(budget.admit("alias", "0", "A", grants, 1, 1))
            self.assertFalse(budget.admit("alias", ref, "A", access, elapsed, cost))
            self.assertFalse(budget.admit("alias", "2", "A", grants, 3, 1))

    def test_exhausted_budget_even_if_next_read_is_free(self):
        budget = ReadBudget("A", 1)
        grants = {("alias", "P6"), ("status", "P6")}
        self.assertTrue(budget.admit("alias", "P6", "A", grants, 1, 1))
        self.assertFalse(budget.admit("status", "P6", "A", grants, 2, 0))

    def test_cost(self):
        self.assertEqual(token_cost(2000, 1000, 500) * 100 / 85, Decimal("0.01"))
        self.assertEqual(token_cost(3000, 0, 500) * 100, Decimal("1"))
