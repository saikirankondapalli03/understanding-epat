from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_rlock_reentrant():
    b = Bank(100)
    b.withdraw(40)
    assert b.balance == 60
