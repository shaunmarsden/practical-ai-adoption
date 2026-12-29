"""Offline exercises. Names denote simulated identities, never authenticated users."""
import json
import re
import sqlite3
from pathlib import Path


def fixtures():
    return json.loads(Path(__file__).with_name("fixtures.json").read_text())


def select_excerpt(allowed):
    """Replace with a local test callable of the same signature if needed."""
    return {"index": 0, "quote": allowed[0]}


class MockAPI:
    """A separate durable service with idempotent create and authoritative lookup."""
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS effects (id TEXT PRIMARY KEY, value TEXT, status TEXT)")
        self.calls = 0

    def create(self, key, value, fault):
        self.calls += 1
        if fault == "before":
            raise TimeoutError
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO effects VALUES (?,?,?)",
                            (key, value, "declined" if fault == "decline" else "booked"))
        if fault == "after":
            raise TimeoutError
        return self.lookup(key)

    def lookup(self, key):
        return self.db.execute("SELECT value,status FROM effects WHERE id=?", (key,)).fetchone()

    def cancel(self, key, value):
        with self.db:
            self.db.execute("UPDATE effects SET status='cancelled' WHERE id=? AND value=? AND status='booked'",
                            (key, value))
        return self.lookup(key)


class Lab:
    def __init__(self, folder):
        folder = Path(folder)
        self.db = sqlite3.connect(folder / "local.db")
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS audit(seq INTEGER PRIMARY KEY,actor TEXT,ref TEXT,result TEXT);
            CREATE TABLE IF NOT EXISTS stock(item TEXT PRIMARY KEY,qty INTEGER,rev INTEGER);
            INSERT OR IGNORE INTO stock VALUES ('LENS',12,1);
            CREATE TABLE IF NOT EXISTS requests(id TEXT PRIMARY KEY,kind TEXT,payload TEXT,owner TEXT,state TEXT);
        """)
        self.rooms = MockAPI(folder / "rooms.db")
        self.trips = MockAPI(folder / "trips.db")
        self.docs = fixtures()["clauses"]
        self.roles = {"desk": {"desk"}, "accounts": {"desk", "finance"}}

    def close(self):
        for item in (self.db, self.rooms.db, self.trips.db):
            item.close()

    def log(self, actor, key, state):
        self.db.execute("INSERT INTO audit(actor,ref,result) VALUES (?,?,?)", (actor, key, state))
        return state

    def events(self):
        return self.db.execute("SELECT * FROM audit ORDER BY seq").fetchall()

    def retrieve(self, actor, plan, topic, adapter=select_excerpt):
        def permitted():
            return [d for d in self.docs if d["current"] and d["access"] in self.roles.get(actor, set())
                    and (d["plan"], d["topic"]) == (plan, topic)]
        with self.db:
            docs = permitted()
            if len(docs) != 1:
                return self.log(actor, "lookup", "withhold")
            clause = docs[0].copy()
            try:
                result = adapter((clause["text"],))
            except (ValueError, TimeoutError, TypeError):
                return self.log(actor, "lookup", "adapter_error")
            if (type(result) is not dict or set(result) != {"index", "quote"}
                    or type(result["index"]) is not int or result["index"] != 0
                    or result["quote"] != clause["text"] or permitted() != [clause]):
                return self.log(actor, "lookup", "withhold")
            self.log(actor, "lookup", "excerpt")
            return {k: clause[k] for k in ("plan", "topic", "version", "text")}

    def get(self, key):
        return self.db.execute("SELECT kind,payload,owner,state FROM requests WHERE id=?", (key,)).fetchone()

    def submit(self, actor, key, kind, data):
        with self.db:
            if type(key) is not str or not re.fullmatch("[A-Z][0-9]{1,5}", key):
                return self.log(actor, "invalid", "invalid")
            if (actor, kind) not in {("counter", "count"), ("planner", "visit")}:
                return self.log(actor, key, "denied")
            valid = type(data) is dict and set(data) == set(fixtures()[kind])
            if valid and kind == "count":
                valid = (data["item"] == "LENS" and all(type(data[f]) is int and 0 <= data[f] <= 9999
                         for f in ("revision", "expected", "counted")))
            elif valid:
                valid = data["room"] in ("Green", "Blue") and data["trip"] in ("Shuttle-4", "Shuttle-5")
            if not valid:
                return self.log(actor, key, "invalid")
            payload = json.dumps(data, sort_keys=True)
            self.db.execute("INSERT OR IGNORE INTO requests VALUES (?,?,?,?,?)",
                            (key, kind, payload, actor, "review" if kind == "count" else "new"))
            old = self.get(key)
            return self.log(actor, key, old[3] if old[:3] == (kind, payload, actor) else "conflict")

    def move(self, actor, key, state):
        self.db.execute("UPDATE requests SET state=? WHERE id=?", (state, key))
        return self.log(actor, key, state)

    def decide(self, actor, key, snapshot, choice):
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            row = self.get(key)
            if not row or row[0] != "count" or actor != "supervisor" or actor == row[2]:
                return self.log(actor, key, "denied")
            if row[3] != "review":
                return self.log(actor, key, row[3])
            if choice not in ("approve", "reject") or json.dumps(snapshot, sort_keys=True) != row[1]:
                return self.log(actor, key, "invalid")
            if choice == "reject":
                return self.move(actor, key, "rejected")
            d = json.loads(row[1])
            changed = self.db.execute("UPDATE stock SET qty=?,rev=rev+1 WHERE item=? AND qty=? AND rev=?",
                                      (d["counted"], d["item"], d["expected"], d["revision"]))
            return self.move(actor, key, "applied" if changed.rowcount else "stale")

    def step(self, actor, key, fault=None):
        """Single worker. Persist uncertainty before crossing each service boundary."""
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            row = self.get(key)
            if actor != "dispatcher" or not row or row[0] != "visit":
                return self.log(actor, key, "denied")
            state = row[3]
            d = json.loads(row[1])
            if state in ("complete", "cancelled", "manual"):
                return self.log(actor, key, state)
            if state == "undo":
                receipt = self.rooms.cancel(key, d["room"])
                return self.move(actor, key, "cancelled" if receipt == (d["room"], "cancelled") else "manual")
            first = state in ("new", "room_unknown")
            api, value = (self.rooms, d["room"]) if first else (self.trips, d["trip"])
            uncertain = "room_unknown" if first else "trip_unknown"
            self.move(actor, key, uncertain)
        try:
            if state == uncertain:
                receipt = api.lookup(key)
                if receipt is None:
                    with self.db:
                        return self.move(actor, key, "new" if first else "room_booked")
            else:
                receipt = api.create(key, value, fault)
        except TimeoutError:
            return uncertain
        with self.db:
            if receipt == (value, "booked"):
                result = "room_booked" if first else "complete"
            elif receipt == (value, "declined"):
                result = "cancelled" if first else "undo"
            else:
                result = "manual"
            return self.move(actor, key, result)
