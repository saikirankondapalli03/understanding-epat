from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_heap_topk():
    assert topk([1, 5, 2, 9, 3], 3) == [9, 5, 3]
