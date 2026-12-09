from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_interval_merge():
    assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]
