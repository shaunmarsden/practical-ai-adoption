"""Run with --review for an interactive decision. No external I/O."""
import argparse
from tempfile import TemporaryDirectory
from workflows import Lab, fixtures

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--review", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory() as path:
        lab = Lab(path)
        print("1 Contract", lab.retrieve("desk", "Elm", "notice"))
        print("Restricted request:", lab.retrieve("desk", "Elm", "rebate"))
        item = fixtures()["count"]
        print("2 Stock correction", item, lab.submit("counter", "C1", "count", item))
        choice = input("Supervisor: approve or reject? ") if args.review else "reject"
        print("Interactive" if args.review else "Simulated", lab.decide("supervisor", "C1", item, choice))
        print("Stock:", lab.db.execute("SELECT * FROM stock").fetchall())
        print("3 Visit", lab.submit("planner", "V1", "visit", fixtures()["visit"]))
        print(lab.step("dispatcher", "V1"), lab.step("dispatcher", "V1", "after"))
        lab.close()
        lab = Lab(path)
        print("Reopened databases:", lab.step("dispatcher", "V1"))
        print("Receipts:", lab.rooms.lookup("V1"), lab.trips.lookup("V1"))
        print("Audit:")
        for event in lab.events():
            print(*event)
        lab.close()
