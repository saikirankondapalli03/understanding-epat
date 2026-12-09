from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_concurrent_futures_map():
    assert parallel_square([1, 2, 3, 4]) == [1, 4, 9, 16]
