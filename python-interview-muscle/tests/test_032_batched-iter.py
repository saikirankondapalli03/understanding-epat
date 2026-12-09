from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_batched_iter():
    assert list(batched(range(5), 2)) == [[0, 1], [2, 3], [4]]
    assert list(batched([], 3)) == []
