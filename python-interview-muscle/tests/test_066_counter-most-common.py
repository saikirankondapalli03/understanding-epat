from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_counter_most_common():
    assert mode([1, 2, 2, 3, 3]) == 2
