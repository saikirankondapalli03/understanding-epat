from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_sliding_window():
    assert list(window([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)]
    assert list(window([1, 2], 3)) == []
