from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_topo_sort():
    assert topo([1, 2, 3], [(1, 2), (2, 3)]) == [1, 2, 3]
    assert topo([1, 2], [(1, 2), (2, 1)]) is None
