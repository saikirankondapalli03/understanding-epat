from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_yield_from_flatten():
    assert list(flatten([[1, 2], [3], [], [4, 5]])) == [1, 2, 3, 4, 5]
