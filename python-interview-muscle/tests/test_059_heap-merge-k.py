from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_heap_merge_k():
    assert merge_sorted([[1, 4], [2, 3], [0, 9]]) == [0, 1, 2, 3, 4, 9]
