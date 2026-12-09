from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_slice_rotate():
    assert rotate_left([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]
    assert rotate_left([1, 2, 3], -1) == [3, 1, 2]
    assert rotate_left([], 3) == []
    assert rotate_left([1, 2], 5) == [2, 1]
