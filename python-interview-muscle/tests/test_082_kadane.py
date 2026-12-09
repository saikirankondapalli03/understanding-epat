from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_kadane():
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
