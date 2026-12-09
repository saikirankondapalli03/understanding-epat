from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_accumulate_running():
    assert running_balance([5, -2, 3]) == [5, 3, 6]
