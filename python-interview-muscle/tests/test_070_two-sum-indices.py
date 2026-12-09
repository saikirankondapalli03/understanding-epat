from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_two_sum_indices():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
