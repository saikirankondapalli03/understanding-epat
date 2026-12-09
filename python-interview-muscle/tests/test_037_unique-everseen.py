from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_unique_everseen():
    assert list(unique_everseen([1, 2, 1, 3, 2])) == [1, 2, 3]
