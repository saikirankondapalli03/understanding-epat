from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_prefix_range_sum():
    assert RangeSum([1, 2, 3, 4]).sum(1, 3) == 9
