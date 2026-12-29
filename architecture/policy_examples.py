"""Synthetic decision examples only. No external services or identity checks."""

from dataclasses import dataclass
from decimal import Decimal
from math import hypot, isfinite
from threading import Lock


def cosine(query, passage):
    """Illustrative small vectors. Inputs must use the same encoder."""
    if len(query) != len(passage):
        raise ValueError("Incompatible dimensions")
    a, b = hypot(*query), hypot(*passage)
    if not (a and b and isfinite(a) and isfinite(b)):
        raise ValueError("Expected finite non-zero vectors")
    return sum((x / a) * (y / b) for x, y in zip(query, passage))


@dataclass(frozen=True)
class Section:
    code: str
    revision: int
    scope: str
    text: str


def lookup(records, code, revision, scopes):
    """Return one permitted current passage or abstain. No language inference."""
    matches = [r for r in records if r.code == code and r.revision == revision
               and r.scope in scopes and r.text.strip()]
    return matches[0].text if len(matches) == 1 else None


class Queue:
    """One-process reservation example. Unknown outcomes stay reserved."""

    def __init__(self):
        self.lock = Lock()
        self.states = {}

    def reserve(self, enquiry, revision, current, owners):
        with self.lock:
            if not enquiry or revision != current or len(owners) != 1 or not owners[0]:
                return False
            if enquiry in self.states:
                return False
            self.states[enquiry] = "pending"
            return True

    def transition(self, enquiry, target):
        allowed = {"pending": {"unknown", "confirmed"}, "unknown": {"confirmed"}}
        with self.lock:
            if target not in allowed.get(self.states.get(enquiry), set()):
                return False
            self.states[enquiry] = target
            return True


@dataclass(frozen=True)
class Message:
    case: str
    recipient: str
    revision: int
    text: str
    expiry: int


def release_allowed(approved, proposed, now, reviewer_on_duty, sources, current_ids):
    return (isinstance(approved, Message) and approved == proposed
            and approved.expiry > now and reviewer_on_duty is True
            and bool(sources) and set(sources) <= set(current_ids))


class ReadBudget:
    """A single sequential investigation with integer cost units."""

    def __init__(self, subject, allowance):
        self.subject = subject
        self.remaining = allowance
        self.used = set()
        self.stopped = False

    def admit(self, action, ref, subject, permitted, elapsed, cost):
        key = (action, ref)
        if (self.stopped or self.remaining <= 0
                or action not in {"status", "alias", "sync"}
                or not subject or subject != self.subject or key not in permitted
                or not 0 <= elapsed < 10 or not 0 <= cost <= self.remaining
                or len(self.used) >= 3 or key in self.used):
            self.stopped = True
            return False
        self.used.add(key)
        self.remaining -= cost
        return True


def token_cost(ordinary, reused, output):
    """GBP at the illustrative rates in operations.md."""
    return (2 * ordinary + Decimal("0.50") * reused + 8 * output) / 1_000_000
