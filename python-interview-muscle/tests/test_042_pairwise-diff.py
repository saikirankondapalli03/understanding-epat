from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_pairwise_diff():
    assert diffs([1, 4, 9, 16]) == [3, 5, 7] and diffs([1]) == []
