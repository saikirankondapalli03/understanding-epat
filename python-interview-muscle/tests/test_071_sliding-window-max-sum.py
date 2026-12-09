from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_sliding_window_max_sum():
    assert max_sum_k([2, 1, 5, 1, 3, 2], 3) == 9
