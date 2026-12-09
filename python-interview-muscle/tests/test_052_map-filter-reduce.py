from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_map_filter_reduce():
    assert sum_squares_of_odds([1, 2, 3, 4, 5]) == 35
