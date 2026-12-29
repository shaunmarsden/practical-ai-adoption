import subprocess
import sys
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import Mock

from workflows import Lab, fixtures


class Journeys(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = folder.name
        self.lab = Lab(self.path)
        self.addCleanup(lambda: self.lab.close())
        self.item = fixtures()["count"]
        self.visit = fixtures()["visit"]

    def test_source(self):
        self.assertEqual(self.lab.retrieve("desk", "Elm", "notice"),
                         dict(plan="Elm", topic="notice", version=2, text="Give 14 days notice."))

    def test_missing_denied_and_conflict(self):
        spy = Mock()
        self.lab.docs.append(self.lab.docs[1].copy())
        for topic in ("missing", "rebate", "notice"):
            self.assertEqual(self.lab.retrieve("desk", "Elm", topic, spy), "withhold")
        spy.assert_not_called()

    def test_model_shape_and_grounding(self):
        for output in (None, [], {}, {"index": False, "quote": "Give 14 days notice."},
                       {"index": 0, "quote": "Free"}, {"index": 0, "quote": "Give 14 days notice.", "send": True}):
            self.assertEqual(self.lab.retrieve("desk", "Elm", "notice", lambda _: output), "withhold")
        self.assertEqual(self.lab.retrieve("desk", "Elm", "notice", Mock(side_effect=TimeoutError)), "adapter_error")

    def test_revocation(self):
        def revoke(text):
            self.lab.roles["desk"].clear()
            return {"index": 0, "quote": text[0]}
        self.assertEqual(self.lab.retrieve("desk", "Elm", "notice", revoke), "withhold")
        self.assertNotIn("14 days", str(self.lab.events()))

    def submit(self, ref="C1"):
        return self.lab.submit("counter", ref, "count", self.item)

    def stock(self):
        return self.lab.db.execute("SELECT qty,rev FROM stock").fetchone()

    def test_invalid(self):
        for d in ({}, dict(self.item, counted=True), dict(self.item, counted=-1), dict(self.item, override=True)):
            self.assertEqual(self.lab.submit("counter", "C1", "count", d), "invalid")
        self.assertIsNone(self.lab.get("C1"))

    def test_reject_and_replay(self):
        self.submit()
        for decision in ("reject", "approve"):
            self.assertEqual(self.lab.decide("supervisor", "C1", self.item, decision), "rejected")
        self.assertEqual(self.submit(), "rejected")
        self.assertEqual(self.stock(), (12, 1))

    def test_unauthorised_and_modified(self):
        self.submit()
        self.assertEqual(self.lab.decide("counter", "C1", self.item, "approve"), "denied")
        change = dict(self.item, counted=3)
        self.assertEqual(self.lab.decide("supervisor", "C1", change, "approve"), "invalid")
        self.assertEqual(self.lab.submit("counter", "C1", "count", change), "conflict")
        self.assertEqual(self.stock(), (12, 1))

    def test_apply_once_and_stale(self):
        self.submit()
        self.submit("C2")
        for ref, expected in [("C1", "applied"), ("C1", "applied"), ("C2", "stale")]:
            self.assertEqual(self.lab.decide("supervisor", ref, self.item, "approve"), expected)
        self.assertEqual(self.stock(), (10, 2))

    def book(self):
        self.assertEqual(self.lab.submit("planner", "V1", "visit", self.visit), "new")
        self.assertEqual(self.lab.step("planner", "V1"), "denied")
        self.assertEqual(self.lab.step("dispatcher", "V1"), "room_booked")

    def test_restart_after_commit(self):
        self.book()
        self.assertEqual(self.lab.step("dispatcher", "V1", "after"), "trip_unknown")
        self.assertEqual(self.lab.trips.calls, 1)
        self.lab.close()
        code = """import sys
from workflows import Lab
a = Lab(sys.argv[1])
print(a.step('dispatcher','V1'), a.trips.calls)
a.close()"""
        from pathlib import Path
        self.lab = Lab(self.path)
        output = subprocess.check_output([sys.executable, "-c", code, self.path],
                                         cwd=Path(__file__).parent, text=True)
        self.assertEqual(output.strip(), "complete 0")
        self.assertEqual(self.lab.step("dispatcher", "V1"), "complete")
        self.assertEqual(self.lab.trips.lookup("V1"), ("Shuttle-4", "booked"))
        self.assertEqual(self.lab.trips.calls, 0)

    def test_absent_before_retry(self):
        self.book()
        self.assertEqual(self.lab.step("dispatcher", "V1", "before"), "trip_unknown")
        self.assertEqual(self.lab.step("dispatcher", "V1"), "room_booked")
        self.assertEqual(self.lab.trips.calls, 1)
        self.assertEqual(self.lab.step("dispatcher", "V1"), "complete")

    def test_wrong_receipt(self):
        self.book()
        self.lab.trips.create("V1", "Shuttle-5", None)
        self.assertEqual(self.lab.step("dispatcher", "V1"), "manual")
        self.assertEqual(self.lab.step("dispatcher", "V1"), "manual")

    def test_compensation(self):
        self.book()
        self.assertEqual(self.lab.step("dispatcher", "V1", "decline"), "undo")
        self.assertEqual(self.lab.step("dispatcher", "V1"), "cancelled")
        self.assertEqual(self.lab.rooms.lookup("V1"), ("Green", "cancelled"))
        self.assertEqual(self.lab.trips.lookup("V1")[1], "declined")
