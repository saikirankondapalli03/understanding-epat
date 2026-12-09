from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_tee_branch():
    assert count_and_sum(x for x in [1, 2, 3, 4]) == (4, 10)
